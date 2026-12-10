#!/usr/bin/env python3
"""
Unified CLI runner for the 40-case LLM Benchmark Suite (DT-01..DT-32 + CS-01..CS-08).

Examples:
  python3 -m benchmark_suite.run_benchmark --list
  python3 -m benchmark_suite.run_benchmark --dry-run --lang de
  python3 -m benchmark_suite.run_benchmark --model qwen3.5-35b-a3b --suite det --lang de
  python3 -m benchmark_suite.run_benchmark --model qwen3.5-35b-a3b --cases DT-26,CS-01 --lang en
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from benchmark_suite.client import DEFAULT_API_KEY, DEFAULT_BASE_URL, call_chat_stream, call_kiro_stream
from benchmark_suite.creative_cases import CREATIVE_CASES, run_chess_match, save_creative_artifacts
from benchmark_suite.deterministic_cases import DETERMINISTIC_CASES

RESULTS_ROOT = Path(__file__).resolve().parent.parent / "results"


def _safe_slug(model_id: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", model_id).strip("_")


def _print_list(lang: str) -> None:
    print(f"\n=== Deterministic Tests ({len(DETERMINISTIC_CASES)}) [{lang.upper()}] ===")
    for cid, case in DETERMINISTIC_CASES.items():
        print(f"  {cid:6s} | {case.category:34s} | {case.get_title(lang)}")
    print(f"\n=== Creative Showcases ({len(CREATIVE_CASES)}) [{lang.upper()}] ===")
    for cid, case in CREATIVE_CASES.items():
        print(f"  {cid:6s} | {case.kind:10s} | {case.get_title(lang)}")


def _run_dry_run(lang: str) -> int:
    """Validate prompt construction (including EU Cellar fetch for DT-26/DT-27) and all evaluators."""
    print(f"[DRY-RUN] Checking {len(DETERMINISTIC_CASES)} deterministic + {len(CREATIVE_CASES)} creative cases ({lang})...")
    for cid, case in DETERMINISTIC_CASES.items():
        if case.multi_turn_builder is not None:
            msgs = case.multi_turn_builder()
            assert len(msgs) >= 2, f"{cid}: invalid multi_turn_builder"
        else:
            prompt = case.get_prompt(lang)
            assert len(prompt) > 20, f"{cid}: prompt too short"
            if cid in ("DT-26", "DT-27"):
                print(f"  {cid}: corpus prompt ready ({len(prompt):,} chars, ~{len(prompt)//4:,} tokens)")
        # Smoke-check evaluator with empty failure input to verify no uncaught exceptions
        res = case.evaluator("", {"finish_reason": "stop"})
        assert isinstance(res.passed, bool)

    for cid, case in CREATIVE_CASES.items():
        prompt = case.get_prompt(lang)
        assert len(prompt) > 10, f"{cid}: prompt too short"
        res = case.gate_evaluator("", {"finish_reason": "stop"})
        assert isinstance(res.passed, bool)

    print("[DRY-RUN] All 40 cases verified successfully.")
    return 0


def _write_summary_md(out_dir: Path, record: dict, lang: str) -> Path:
    lines = [
        f"# Benchmark Summary: `{record['display_model']}` ({lang.upper()})",
        f"- Timestamp: `{record['timestamp_utc']}`",
        f"- Deterministic Pass Rate: **{record['det_passed']}/{record['det_total']}**",
        f"- Creative Gates Passed: **{record['creative_passed']}/{record['creative_total']}**",
        "",
        "## Results",
        "| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |",
        "| :--- | :--- | :---: | :--- | ---: | ---: | ---: |",
    ]
    for r in record["results"]:
        mark = "PASS" if r.get("passed") else ("SKIP" if r.get("skipped") else "FAIL")
        lines.append(
            f"| `{r['case_id']}` | {r['title']} | {mark} | {r.get('score', '-')} | "
            f"{r.get('ttft_s', '-')} | {r.get('e2e_s', '-')} | {r.get('tg_tps_est', '-')} |"
        )
    summary_path = out_dir / f"SUMMARY_{lang}.md"
    summary_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return summary_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Run 40-case LLM Benchmark Suite (DT-01..DT-32 & CS-01..CS-08)")
    parser.add_argument("--model", default="", help="Exact model ID (required unless --list or --dry-run)")
    parser.add_argument("--suite", choices=["det", "creative", "all"], default="all")
    parser.add_argument("--cases", default="", help="Comma-separated IDs (e.g. DT-01,DT-26,CS-01)")
    parser.add_argument("--lang", choices=["de", "en"], default="de")
    parser.add_argument("--backend", choices=["openai", "kiro"], default="openai", help="Inference backend (openai/oMLX or kiro-cli)")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--api-key", default=DEFAULT_API_KEY)
    parser.add_argument("--reasoning-effort", default="")
    parser.add_argument("--no-thinking", action="store_true")
    parser.add_argument("--thinking", action="store_true")
    parser.add_argument("--list", action="store_true", help="List all 40 benchmark cases and exit")
    parser.add_argument("--dry-run", action="store_true", help="Validate all prompts, EU corpus cache, and evaluators without API calls")
    parser.add_argument("--merge", action="store_true", help="Merge updated --cases into existing results_<lang>.json")
    args = parser.parse_args()

    if args.list:
        _print_list(args.lang)
        return 0
    if args.dry_run:
        return _run_dry_run(args.lang)
    if not args.model:
        parser.error("--model is required when not using --list or --dry-run")

    explicit = [c.strip().upper() for c in args.cases.split(",") if c.strip()]
    selected_ids: list[str] = []
    if explicit:
        selected_ids = explicit
    else:
        if args.suite in ("det", "all"):
            selected_ids.extend(DETERMINISTIC_CASES.keys())
        if args.suite in ("creative", "all"):
            selected_ids.extend(CREATIVE_CASES.keys())

    suffix = "__no-think" if args.no_thinking else (f"__effort-{_safe_slug(args.reasoning_effort)}" if args.reasoning_effort else "")
    out_dir = RESULTS_ROOT / f"{_safe_slug(args.model)}{suffix}"
    showcase_dir = out_dir / "showcases"
    out_dir.mkdir(parents=True, exist_ok=True)
    display_model = f"{args.model} (no-think)" if args.no_thinking else (f"{args.model} (effort={args.reasoning_effort})" if args.reasoning_effort else args.model)

    def _call(messages: list[dict], max_tokens: int) -> dict:
        if args.backend == "kiro":
            return call_kiro_stream(
                model=args.model,
                messages=messages,
                max_tokens=max_tokens,
                reasoning_effort=args.reasoning_effort,
            )
        return call_chat_stream(
            base_url=args.base_url,
            api_key=args.api_key,
            model=args.model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=0.0,
            reasoning_effort=args.reasoning_effort,
            no_thinking=args.no_thinking,
            enable_thinking=args.thinking,
        )

    json_path = out_dir / f"results_{args.lang}.json"
    by_id: dict[str, dict] = {}
    if args.merge and json_path.exists():
        old_data = json.loads(json_path.read_text(encoding="utf-8"))
        by_id = {r["case_id"]: r for r in old_data.get("results", [])}

    def _flush_results() -> Path:
        order = list(DETERMINISTIC_CASES.keys()) + list(CREATIVE_CASES.keys())
        merged = [by_id[k] for k in order if k in by_id] + [v for k, v in by_id.items() if k not in order]
        det_rows = [r for r in merged if r.get("suite") == "deterministic"]
        cre_rows = [r for r in merged if r.get("suite") == "creative"]
        record = {
            "model": args.model,
            "display_model": display_model,
            "lang": args.lang,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "det_passed": sum(1 for r in det_rows if r.get("passed")),
            "det_total": len(det_rows),
            "creative_passed": sum(1 for r in cre_rows if r.get("passed")),
            "creative_total": len(cre_rows),
            "results": merged,
        }
        json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
        return _write_summary_md(out_dir, record, args.lang)

    for cid in selected_ids:
        if cid in DETERMINISTIC_CASES:
            case = DETERMINISTIC_CASES[cid]
            print(f"[{cid}] {case.get_title(args.lang)} ...", flush=True)
            msgs = case.multi_turn_builder() if case.multi_turn_builder else [{"role": "user", "content": case.get_prompt(args.lang)}]
            resp = _call(msgs, case.max_tokens)
            ev = case.evaluator(resp["content"], resp)
            print(f"  -> {'PASS' if ev.passed else 'FAIL'} ({ev.score}) | {resp['e2e_s']}s | {ev.details[:120]}")
            by_id[cid] = {
                "case_id": cid,
                "suite": "deterministic",
                "title": case.get_title(args.lang),
                "passed": ev.passed,
                "score": ev.score,
                "details": ev.details,
                "ttft_s": resp["ttft_s"],
                "e2e_s": resp["e2e_s"],
                "tg_tps_est": resp["tg_tps_est"],
                "finish_reason": resp["finish_reason"],
                "usage": resp["usage"],
            }
            _flush_results()
        elif cid in CREATIVE_CASES:
            case = CREATIVE_CASES[cid]
            print(f"[{cid}] {case.get_title(args.lang)} ...", flush=True)
            if case.kind == "chess":
                chess_res = run_chess_match(
                    _call,
                    elo=case.extra.get("elo", 1350),
                    max_plies=case.extra.get("max_plies", 120),
                )
                if chess_res.get("skipped"):
                    print(f"  -> SKIPPED ({chess_res['reason']})")
                    by_id[cid] = {
                        "case_id": cid,
                        "suite": "creative",
                        "title": case.get_title(args.lang),
                        "passed": False,
                        "skipped": True,
                        "score": "SKIP",
                        "details": chess_res["reason"],
                    }
                else:
                    showcase_dir.mkdir(parents=True, exist_ok=True)
                    pgn_path = showcase_dir / f"{cid}.pgn"
                    pgn_path.write_text(chess_res.get("pgn", ""), encoding="utf-8")
                    print(f"  -> {'PASS' if chess_res['passed'] else 'FAIL'} ({chess_res['score']})")
                    by_id[cid] = {
                        "case_id": cid,
                        "suite": "creative",
                        "title": case.get_title(args.lang),
                        "passed": chess_res["passed"],
                        "score": chess_res["score"],
                        "details": chess_res["details"],
                        "usage": chess_res.get("usage") or {},
                        "artifacts": [str(pgn_path)],
                    }
            else:
                resp = _call([{"role": "user", "content": case.get_prompt(args.lang)}], case.max_tokens)
                ev = case.gate_evaluator(resp["content"], resp)
                artifacts = save_creative_artifacts(case, resp["content"], showcase_dir)
                print(f"  -> {'PASS' if ev.passed else 'FAIL'} ({ev.score}) | {resp['e2e_s']}s | artifacts={len(artifacts)}")
                by_id[cid] = {
                    "case_id": cid,
                    "suite": "creative",
                    "title": case.get_title(args.lang),
                    "passed": ev.passed,
                    "score": ev.score,
                    "details": ev.details,
                    "ttft_s": resp["ttft_s"],
                    "e2e_s": resp["e2e_s"],
                    "tg_tps_est": resp["tg_tps_est"],
                    "usage": resp["usage"],
                    "artifacts": artifacts,
                }
            _flush_results()
        else:
            print(f"[WARN] Unknown case ID: {cid}", file=sys.stderr)

    md_path = _flush_results()
    print(f"\nSaved JSON: {json_path}\nSaved Summary: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
