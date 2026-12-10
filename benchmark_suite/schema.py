"""Shared data structures, extraction helpers, and legacy testcase adapters."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Callable, Literal, Optional


@dataclass(frozen=True)
class EvalResult:
    passed: bool
    score: str
    details: str


@dataclass(frozen=True)
class DeterministicCase:
    case_id: str
    category: str
    title_de: str
    title_en: str
    max_tokens: int
    prompt_de: str
    prompt_en: str
    evaluator: Callable[[str, dict], EvalResult]
    multi_turn_builder: Optional[Callable[[], list[dict]]] = None
    corpus_builder: Optional[Callable[[str], str]] = None

    def get_title(self, lang: str) -> str:
        return self.title_en if lang == "en" else self.title_de

    def get_prompt(self, lang: str) -> str:
        if self.corpus_builder is not None:
            return self.corpus_builder(lang)
        return self.prompt_en if lang == "en" else self.prompt_de


@dataclass(frozen=True)
class CreativeCase:
    case_id: str
    title_de: str
    title_en: str
    max_tokens: int
    prompt_de: str
    prompt_en: str
    kind: Literal["html", "svg_pixel", "chess", "text"]
    gate_evaluator: Callable[[str, dict], EvalResult]
    extra: dict = field(default_factory=dict)

    def get_title(self, lang: str) -> str:
        return self.title_en if lang == "en" else self.title_de

    def get_prompt(self, lang: str) -> str:
        return self.prompt_en if lang == "en" else self.prompt_de


def extract_code_block(content: str, lang: str = "") -> str:
    """Extract the first fenced code block matching lang (or any block if lang is empty)."""
    if lang:
        m = re.search(rf"```{re.escape(lang)}\s*\n(.*?)```", content, flags=re.DOTALL | re.IGNORECASE)
        if m:
            return m.group(1).strip()
    m = re.search(r"```[a-zA-Z0-9_-]*\s*\n(.*?)```", content, flags=re.DOTALL)
    return m.group(1).strip() if m else ""


def extract_all_code_blocks(content: str) -> list[tuple[str, str]]:
    """Return list of (lang, code) for all fenced code blocks."""
    return [
        (m.group(1).lower(), m.group(2).strip())
        for m in re.finditer(r"```([a-zA-Z0-9_-]*)\s*\n(.*?)```", content, flags=re.DOTALL)
    ]


def extract_json_object(content: str) -> Optional[dict]:
    """Parse strict or fenced JSON object from model output, preferring the final JSON block."""
    text = content.strip()
    try:
        obj = json.loads(text)
        return obj if isinstance(obj, dict) else None
    except json.JSONDecodeError:
        pass

    # Prefer the last ```json ... ``` (or generic ```) block when reasoning/derivations precede it
    blocks = extract_all_code_blocks(text)
    for lang, code in reversed(blocks):
        if lang in ("json", ""):
            try:
                obj = json.loads(code)
                if isinstance(obj, dict):
                    return obj
            except json.JSONDecodeError:
                continue

    # Fallback: try JSON objects from the end of the text backwards
    matches = list(re.finditer(r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", text, flags=re.DOTALL))
    for m in reversed(matches):
        try:
            obj = json.loads(m.group(0))
            if isinstance(obj, dict):
                return obj
        except json.JSONDecodeError:
            continue
    return None


def check_cutoff(content: str, meta: dict) -> Optional[EvalResult]:
    """Return failing EvalResult if output was cut off with empty content."""
    if meta.get("finish_reason") == "length" and not content.strip():
        return EvalResult(passed=False, score="0/1 (cutoff)", details="Token limit reached during reasoning")
    return None
