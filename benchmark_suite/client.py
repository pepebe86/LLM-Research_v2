"""Streaming OpenAI-compatible LLM client (oMLX, Ollama, vLLM, OpenAI)."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

DEFAULT_BASE_URL = os.getenv("OMLX_BASE", "http://localhost:8000")
DEFAULT_API_KEY = os.getenv("OMLX_KEY", "5201")


def _split_think(raw: str) -> tuple[str, str]:
    m = re.search(r"<think>(.*?)</think>(.*)", raw, flags=re.DOTALL)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return "", raw.strip()


def call_chat_stream(
    base_url: str,
    api_key: str,
    model: str,
    messages: list[dict],
    max_tokens: int,
    temperature: float = 0.0,
    reasoning_effort: str = "",
    no_thinking: bool = False,
    enable_thinking: bool = False,
    timeout_s: int = 600,
) -> dict:
    """Execute a streaming chat completion request and return content, reasoning, and latency stats."""
    url = f"{base_url.rstrip('/')}/v1/chat/completions"
    payload: dict = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    if no_thinking:
        payload["chat_template_kwargs"] = {"enable_thinking": False}
        payload["reasoning_effort"] = "none"
    elif enable_thinking:
        payload["chat_template_kwargs"] = {"enable_thinking": True}
    elif reasoning_effort:
        payload["reasoning_effort"] = reasoning_effort

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    t0 = time.perf_counter()
    first_tok_t = None
    chunks: list[str] = []
    reasoning_chunks: list[str] = []
    finish_reason = ""
    usage: dict = {}

    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        for raw_line in resp:
            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line.startswith("data:"):
                continue
            data_str = line[5:].strip()
            if data_str == "[DONE]":
                break
            obj = json.loads(data_str)
            if obj.get("usage"):
                usage = obj["usage"]
            choices = obj.get("choices") or []
            if not choices:
                continue
            ch = choices[0]
            if ch.get("finish_reason"):
                finish_reason = ch["finish_reason"]
            delta = ch.get("delta") or {}
            rc = delta.get("reasoning_content") or delta.get("reasoning") or ""
            cc = delta.get("content") or ""
            if (rc or cc) and first_tok_t is None:
                first_tok_t = time.perf_counter()
            if rc:
                reasoning_chunks.append(rc)
            if cc:
                chunks.append(cc)

    t_end = time.perf_counter()
    ttft_s = (first_tok_t - t0) if first_tok_t else (t_end - t0)
    e2e_s = t_end - t0
    gen_s = max(0.001, t_end - (first_tok_t or t0))

    raw_content = "".join(chunks)
    inline_think, clean_content = _split_think(raw_content)
    reasoning_text = "".join(reasoning_chunks) or inline_think

    comp_tokens = usage.get("completion_tokens") or max(1, len((reasoning_text + clean_content).split()))
    tg_tps = comp_tokens / gen_s

    return {
        "content": clean_content,
        "reasoning": reasoning_text,
        "finish_reason": finish_reason,
        "usage": usage,
        "ttft_s": round(ttft_s, 3),
        "e2e_s": round(e2e_s, 3),
        "tg_tps_est": round(tg_tps, 1),
    }


def _resolve_kiro_bin() -> str:
    found = shutil.which("kiro-cli")
    if found:
        return found
    fallback = Path.home() / ".local" / "bin" / "kiro-cli"
    if fallback.exists():
        return str(fallback)
    raise FileNotFoundError("kiro-cli binary not found in PATH or ~/.local/bin/kiro-cli")


def _format_messages_for_kiro(messages: list[dict], max_tokens: int) -> str:
    if len(messages) == 1:
        prompt = messages[0]["content"]
    else:
        parts = ["[CONVERSATION HISTORY]"]
        for m in messages[:-1]:
            role = "User" if m["role"] == "user" else "Assistant"
            parts.append(f"<{role}>\n{m['content']}\n</{role}>")
        parts.append("[CURRENT USER TURN]")
        parts.append(messages[-1]["content"])
        prompt = "\n\n".join(parts)

    if max_tokens <= 2048:
        prompt += f"\n\n[STRICT OUTPUT CONSTRAINT: Keep your complete response well under {max_tokens} tokens.]"
    return prompt


def call_kiro_stream(
    model: str,
    messages: list[dict],
    max_tokens: int,
    reasoning_effort: str = "",
    timeout_s: int = 600,
) -> dict:
    """Execute a non-interactive kiro-cli chat turn and return content and latency stats."""
    kiro_bin = _resolve_kiro_bin()
    prompt = _format_messages_for_kiro(messages, max_tokens)

    with tempfile.TemporaryDirectory(prefix="kiro_bench_") as tmpdir:
        cmd = [
            kiro_bin,
            "chat",
            "--no-interactive",
            "--trust-tools=",
            "--model",
            model,
            "--output-format",
            "stream-json",
        ]
        if reasoning_effort:
            cmd.extend(["--effort", reasoning_effort])

        t0 = time.perf_counter()
        first_tok_t = None
        proc = subprocess.Popen(
            cmd,
            cwd=tmpdir,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        assert proc.stdin is not None and proc.stdout is not None
        proc.stdin.write(prompt)
        proc.stdin.close()

        chunks: list[str] = []
        final_text = ""
        stop_reason = ""
        credits_used = 0.0
        turn_duration_ms = None

        for raw_line in proc.stdout:
            line = raw_line.strip()
            if not line.startswith("{"):
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue

            etype = obj.get("type")
            data = obj.get("data") or {}
            if etype == "sessionUpdate":
                upd = data.get("update") or {}
                if upd.get("sessionUpdate") == "agent_message_chunk":
                    txt = (upd.get("content") or {}).get("text") or ""
                    if txt:
                        if first_tok_t is None:
                            first_tok_t = time.perf_counter()
                        chunks.append(txt)
            elif etype == "metadata":
                if data.get("turnDurationMs") is not None:
                    turn_duration_ms = data["turnDurationMs"]
                for mu in data.get("meteringUsage") or []:
                    if mu.get("unit") == "credit":
                        credits_used = float(mu.get("value") or 0.0)
            elif etype == "runFinished":
                if data.get("finalText"):
                    final_text = data["finalText"]
                stop_reason = data.get("stopReason") or "stop"

        stderr_txt = proc.stderr.read() if proc.stderr else ""
        rc = proc.wait(timeout=timeout_s)
        t_end = time.perf_counter()

        if rc != 0 and not final_text and not chunks:
            raise RuntimeError(f"kiro-cli exit={rc}: {stderr_txt.strip()[:400]}")

        content = (final_text or "".join(chunks)).strip()
        ttft_s = (first_tok_t - t0) if first_tok_t else (t_end - t0)
        e2e_s = (turn_duration_ms / 1000.0) if turn_duration_ms else (t_end - t0)
        gen_s = max(0.001, t_end - (first_tok_t or t0))
        est_comp_tokens = max(1, round(len(content) / 3.8))
        finish_reason = (
            "length"
            if (max_tokens <= 2048 and est_comp_tokens > max_tokens)
            else ("stop" if stop_reason == "end_turn" else stop_reason)
        )
        tg_tps = est_comp_tokens / gen_s

        return {
            "content": content,
            "reasoning": "",
            "finish_reason": finish_reason,
            "usage": {"completion_tokens_est": est_comp_tokens, "credits": round(credits_used, 4)},
            "ttft_s": round(ttft_s, 3),
            "e2e_s": round(e2e_s, 3),
            "tg_tps_est": round(tg_tps, 1),
        }
