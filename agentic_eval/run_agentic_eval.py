#!/usr/bin/env python3
"""Multi-turn Agentic Coding Suite runner using local hermes-CLI against oMLX."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/Users/peter-paulbinnewerg/Coding/LLM-Research/agentic_eval")
TASKS_DIR = ROOT / "tasks"
HIDDEN_DIR = ROOT / "hidden_tests"
RESULTS_DIR = ROOT / "results"
RUNS_TMP = Path("/tmp/agentic_eval_runs")
BASE_URL = "http://localhost:8000"
API_KEY = "5201"
TASK_TIMEOUT_S = 300

# Full article matrix: (model_id, reasoning_flag_or_None, slug, display_name)
ARTICLE_MATRIX = [
    ("Qwen3.8-Flash-Next-oQ4e-mtp", "low", "Qwen3.8-Flash-Next__low", "Qwen3.8-Flash-Next (low)"),
    ("Qwen3.8-Flash-Next-oQ4e-mtp", "none", "Qwen3.8-Flash-Next__no-think", "Qwen3.8-Flash-Next (no-think)"),
    ("Qwen3.8-Flash-Next-oQ4e-mtp", "high", "Qwen3.8-Flash-Next__high", "Qwen3.8-Flash-Next (high)"),
    ("Qwen3.5-122B-A10B-oQ4e-mtp", None, "Qwen3.5-122B-A10B__think", "Qwen3.5-122B-A10B (think)"),
    ("Qwen3.5-122B-A10B-oQ4e-mtp", "none", "Qwen3.5-122B-A10B__no-think", "Qwen3.5-122B-A10B (no-think)"),
    ("Ornith-1.5-122B-oQ4e-mtp", None, "Ornith-1.5-122B__think", "Ornith-1.5-122B (think)"),
    ("Ornith-1.5-122B-oQ4e-mtp", "none", "Ornith-1.5-122B__no-think", "Ornith-1.5-122B (no-think)"),
    ("Qwen3.6-35B-A3B-oQ4e-mtp", None, "Qwen3.6-35B-A3B__think", "Qwen3.6-35B-A3B (think)"),
    ("Qwen3.6-35B-A3B-oQ4e-mtp", "none", "Qwen3.6-35B-A3B__no-think", "Qwen3.6-35B-A3B (no-think)"),
    ("Ornith-1.5-35B-A3B-oQ4e-mtp", None, "Ornith-1.5-35B-A3B__think", "Ornith-1.5-35B-A3B (think)"),
    ("Ornith-1.5-35B-A3B-oQ4e-mtp", "none", "Ornith-1.5-35B-A3B__no-think", "Ornith-1.5-35B-A3B (no-think)"),
    ("KAT-Coder-V2.5-Dev-oQ4e-mtp", None, "KAT-Coder-V2.5-Dev__think", "KAT-Coder-V2.5-Dev (think)"),
    ("KAT-Coder-V2.5-Dev-oQ4e-mtp", "none", "KAT-Coder-V2.5-Dev__no-think", "KAT-Coder-V2.5-Dev (no-think)"),
    ("Groot-19B-A3B-261023-oQ4e-fp16-mtp", None, "Groot-19B-A3B__think", "Groot-19B-A3B (think)"),
    ("Groot-19B-A3B-261023-oQ4e-fp16-mtp", "none", "Groot-19B-A3B__no-think", "Groot-19B-A3B (no-think)"),
    ("Qwen3-Coder-Next-MLX-4bit", "none", "Qwen3-Coder-Next__no-think", "Qwen3-Coder-Next (no-think)"),
    ("Qwen3-Coder-30B-A3B-Instruct-4bit", "none", "Qwen3-Coder-30B-A3B__no-think", "Qwen3-Coder-30B-A3B (no-think)"),
]

TASKS = ["AE-01", "AE-02", "AE-03", "AE-04", "AE-05"]


def _api(method: str, path: str, timeout: int = 300) -> dict:
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        headers={"Authorization": f"Bearer {API_KEY}"},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
        return json.loads(raw) if raw.strip() else {}


def _ensure_loaded(mid: str) -> None:
    try:
        st = _api("GET", "/v1/models/status", timeout=30)
        already = False
        for m in st.get("models", []):
            if m.get("loaded"):
                if m["id"] == mid:
                    already = True
                else:
                    print(f"[UNLOAD] {m['id']}", flush=True)
                    try:
                        _api("POST", f"/v1/models/{urllib.parse.quote(m['id'], safe='')}/unload", timeout=120)
                    except Exception as exc:
                        print(f"[WARN] unload {m['id']}: {exc}", flush=True)
        if not already:
            print(f"[LOAD] {mid} ...", flush=True)
            t0 = time.perf_counter()
            _api("POST", f"/v1/models/{urllib.parse.quote(mid, safe='')}/load", timeout=600)
            print(f"[LOAD] {mid} done in {time.perf_counter() - t0:.1f}s", flush=True)
        else:
            print(f"[LOAD] {mid} already loaded", flush=True)
    except Exception as exc:
        print(f"[WARN] model switch failed for {mid}: {exc}", flush=True)


def _prepare_workdir(slug: str, task_id: str) -> Path:
    dest = RUNS_TMP / slug / task_id
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TASKS_DIR / task_id, dest)
    subprocess.run(["git", "init", "-q"], cwd=str(dest), check=True)
    subprocess.run(["git", "config", "user.email", "eval@local"], cwd=str(dest), check=True)
    subprocess.run(["git", "config", "user.name", "Eval"], cwd=str(dest), check=True)
    subprocess.run(["git", "add", "."], cwd=str(dest), check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(dest), check=True)
    return dest


def _parse_pytest_counts(output: str) -> tuple[int, int]:
    m_pass = re.search(r"(\d+)\s+passed", output)
    m_fail = re.search(r"(\d+)\s+failed", output)
    m_err = re.search(r"(\d+)\s+error", output)
    p = int(m_pass.group(1)) if m_pass else 0
    f = int(m_fail.group(1)) if m_fail else 0
    e = int(m_err.group(1)) if m_err else 0
    return p, p + f + e


VENV_BIN = ROOT / ".venv" / "bin"
VENV_PY = VENV_BIN / "python"


def _subproc_env(workdir: Path | None = None) -> dict:
    env = dict(os.environ)
    env["PATH"] = f"{VENV_BIN}:{env.get('PATH', '')}"
    if workdir is not None:
        env["PYTHONPATH"] = str(workdir)
    return env


def _run_hidden_tests(workdir: Path, task_id: str) -> tuple[bool, int, int, str]:
    hf = HIDDEN_DIR / f"test_{task_id.lower().replace('-', '')}.py"
    target = workdir / f"_hidden_verify_{task_id.lower().replace('-', '')}.py"
    shutil.copy2(hf, target)
    proc = subprocess.run(
        [str(VENV_PY), "-m", "pytest", "-q", "--tb=short", str(target)],
        cwd=str(workdir),
        env=_subproc_env(workdir),
        capture_output=True,
        text=True,
        timeout=60,
    )
    out = (proc.stdout + "\n" + proc.stderr).strip()
    passed_n, total_n = _parse_pytest_counts(out)
    ok = proc.returncode == 0 and total_n > 0 and passed_n == total_n
    return ok, passed_n, total_n, out[-600:]


def _run_one_task(model_id: str, reasoning: str | None, slug: str, task_id: str) -> dict:
    workdir = _prepare_workdir(slug, task_id)
    prompt_base = (TASKS_DIR / task_id / "PROMPT.txt").read_text(encoding="utf-8").strip()
    prompt = (
        f"Working directory: {workdir}\n\n"
        f"{prompt_base}\n\n"
        f"All created or modified files must stay inside {workdir}."
    )
    usage_file = RESULTS_DIR / slug / f"{task_id}_usage.json"
    usage_file.parent.mkdir(parents=True, exist_ok=True)
    if usage_file.exists():
        usage_file.unlink()

    cmd = [
        "hermes",
        "--in", str(workdir),
        "--yolo",
        "--ignore-rules",
        "--provider", "custom",
        "-m", model_id,
        "--usage-file", str(usage_file),
    ]
    if reasoning:
        cmd.extend(["--reasoning", reasoning])
    cmd.extend(["-z", prompt])

    t0 = time.perf_counter()
    timed_out = False
    hermes_rc = -1
    hermes_tail = ""
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(workdir),
            env=_subproc_env(workdir),
            capture_output=True,
            text=True,
            timeout=TASK_TIMEOUT_S,
        )
        hermes_rc = proc.returncode
        hermes_tail = (proc.stdout + "\n" + proc.stderr).strip()[-600:]
    except subprocess.TimeoutExpired:
        timed_out = True
    wall_s = round(time.perf_counter() - t0, 1)

    diff_stat = subprocess.run(
        ["git", "diff", "--shortstat"], cwd=str(workdir), capture_output=True, text=True
    ).stdout.strip()

    try:
        ok, sub_ok, sub_tot, test_out = _run_hidden_tests(workdir, task_id)
    except Exception as exc:
        ok, sub_ok, sub_tot, test_out = False, 0, 0, f"verifier error: {exc}"

    usage = {}
    if usage_file.exists():
        try:
            usage = json.loads(usage_file.read_text(encoding="utf-8"))
        except Exception:
            usage = {}

    return {
        "task_id": task_id,
        "passed": ok,
        "subtests_passed": sub_ok,
        "subtests_total": sub_tot,
        "wall_s": wall_s,
        "timed_out": timed_out,
        "hermes_rc": hermes_rc,
        "diff_stat": diff_stat,
        "usage": usage,
        "verifier_tail": test_out,
        "hermes_tail": hermes_tail,
    }


def _update_all_summary() -> None:
    rows = []
    for _, _, slug, disp in ARTICLE_MATRIX:
        p = RESULTS_DIR / slug / "summary.json"
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            rows.append({
                "slug": slug,
                "display_name": disp,
                "passed": d["passed"],
                "total": d["total"],
                "subtests_passed": d["subtests_passed"],
                "subtests_total": d["subtests_total"],
                "wall_s_total": d["wall_s_total"],
                "timeouts": d["timeouts"],
                "total_tokens": d.get("total_tokens"),
                "api_calls": d.get("api_calls"),
            })
    (RESULTS_DIR / "SUMMARY_ALL.json").write_text(
        json.dumps({"updated_at": datetime.now(timezone.utc).isoformat(), "models": rows}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default="", help="Comma-separated slugs to run (empty = all)")
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--baseline-check", action="store_true", help="Verify all 5 tasks fail before agent edits")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    if args.baseline_check:
        for tid in TASKS:
            wd = _prepare_workdir("_baseline", tid)
            ok, sp, st, _ = _run_hidden_tests(wd, tid)
            print(f"[BASELINE] {tid}: passed={ok} ({sp}/{st})")
        return 0

    only = {s.strip() for s in args.only.split(",") if s.strip()}
    for model_id, reasoning, slug, disp in ARTICLE_MATRIX:
        if only and slug not in only:
            continue
        out_path = RESULTS_DIR / slug / "summary.json"
        if args.skip_existing and out_path.exists():
            print(f"[SKIP] {slug}", flush=True)
            continue
        print(f"\n=== [{disp}] (model={model_id}, reasoning={reasoning}) ===", flush=True)
        _ensure_loaded(model_id)
        task_results = []
        for tid in TASKS:
            print(f"  [TASK] {slug} / {tid} ...", flush=True)
            res = _run_one_task(model_id, reasoning, slug, tid)
            task_results.append(res)
            print(
                f"  [DONE] {slug} / {tid} -> {'PASS' if res['passed'] else 'FAIL'} "
                f"({res['subtests_passed']}/{res['subtests_total']}) | {res['wall_s']}s "
                f"| timeout={res['timed_out']} | rc={res['hermes_rc']} | diff={res['diff_stat'] or 'none'}",
                flush=True,
            )

        # Aggregate usage if present
        tot_tok = 0
        tot_calls = 0
        has_usage = False
        for r in task_results:
            u = r.get("usage") or {}
            if u:
                has_usage = True
                tot_tok += int(u.get("total_tokens") or (u.get("prompt_tokens", 0) + u.get("completion_tokens", 0)) or 0)
                tot_calls += int(u.get("api_calls") or u.get("calls") or u.get("turns") or 0)

        summary = {
            "slug": slug,
            "display_name": disp,
            "model_id": model_id,
            "reasoning": reasoning,
            "finished_at": datetime.now(timezone.utc).isoformat(),
            "passed": sum(1 for r in task_results if r["passed"]),
            "total": len(task_results),
            "subtests_passed": sum(r["subtests_passed"] for r in task_results),
            "subtests_total": sum(r["subtests_total"] for r in task_results),
            "wall_s_total": round(sum(r["wall_s"] for r in task_results), 1),
            "timeouts": sum(1 for r in task_results if r["timed_out"]),
            "total_tokens": tot_tok if has_usage else None,
            "api_calls": tot_calls if has_usage else None,
            "tasks": task_results,
        }
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        _update_all_summary()
        print(
            f"=== SUMMARY {disp}: {summary['passed']}/{summary['total']} "
            f"({summary['subtests_passed']}/{summary['subtests_total']} subtests) "
            f"| {summary['wall_s_total']}s | timeouts={summary['timeouts']} ===",
            flush=True,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
