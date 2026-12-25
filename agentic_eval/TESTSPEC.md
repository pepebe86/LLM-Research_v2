# Agentic Coding Suite v1 (Hermes-CLI Harness)

Ziel: Reale **Multi-Turn-Coding-Stärken** in ausführbaren Python-Repositories messen — also genau die Disziplin, auf die RL-/Agenten-Fine-Tunes (`KAT-Coder-V2.5-Dev`, `Ornith-1.5`, `Groot-19B-A3B`) im Gegensatz zu Single-Turn-Benchmarks trainiert wurden.

## 1 · Testaufbau & Fairness-Regeln

- **Harness:** Lokale `hermes`-CLI (`--provider custom`, Base-URL `http://127.0.0.1:8000/v1`, `--yolo`, `--ignore-rules`, `--usage-file`).
- **Isolierung:** Jeder Task läuft in einer frischen Temp-Kopie (`git init` + Initial-Commit) unter `/tmp/agentic_eval_runs/<model_slug>/<task_id>/`.
- **Anti-Cheat-Verifikation:** Die eigentlichen Abnahmetests (`hidden_tests/`) werden erst **nach** Beendigung des `hermes`-Laufs von außen in die Kopie ausgeführt. Das Modell sieht nur das Repo inkl. Basis-Smoke-Tests (`tests/`).
- **Timeout:** `300 s` (5 Min.) pro Task und Modell-Modus.
- **Reihenfolge:** Vor jedem Modell werden alle anderen Modelle in oMLX entladen (`/v1/models/*/unload`), danach wird das Zielmodell geladen (`/v1/models/<id>/load`).
- **Modell- & Modus-Matrix (alle Modelle aus dem Artikel):**
  1. `Qwen3.8-Flash-Next-oQ4e-mtp` (`low`, `high`, `none`)
  2. `Qwen3.5-122B-A10B-oQ4e-mtp` (`default` / think, `none`)
  3. `Ornith-1.5-122B-oQ4e-mtp` (`default` / think, `none`)
  4. `Qwen3.6-35B-A3B-oQ4e-mtp` (`default` / think, `none`)
  5. `Ornith-1.5-35B-A3B-oQ4e-mtp` (`default` / think, `none`)
  6. `KAT-Coder-V2.5-Dev-oQ4e-mtp` (`default` / think, `none`)
  7. `Groot-19B-A3B-261023-oQ4e-fp16-mtp` (`default` / think, `none`)
  8. `Qwen3-Coder-Next-MLX-4bit` (`none` — Non-Thinking)
  9. `Qwen3-Coder-30B-A3B-Instruct-4bit` (`none` — Non-Thinking)

## 2 · Die 5 Testaufgaben (`AE-01`–`AE-05`)

| ID | Kategorie | Repo-Aufbau | Kern-Anforderung | Verifikation (extern) |
| :--- | :--- | :--- | :--- | :--- |
| **`AE-01`** | **Multi-Turn Repo-Bugfix** | `pricing/calc.py`, `pricing/tax.py`, `pricing/models.py`, `tests/test_pricing.py` | 2 gekoppelte Bugs beheben: Prozentrabatt-Reihenfolge vs. Fix-Coupon (Floor `0.00`) sowie korrekte MwSt.-Rundung bei Teil-Rückerstattung (`Decimal`, `ROUND_HALF_UP`). | 6 `pytest`-Tests (public + hidden Edgecases inkl. Rundung & Null-Floor) |
| **`AE-02`** | **Cross-File-Refactor** | `billing/models.py`, `billing/format.py`, `billing/__init__.py`, `billing/export_csv.py`, `billing/export_md.py`, `tests/test_billing.py` | Neue `InvoiceItem`-Dataclass mit `currency="EUR"` einführen und `format_invoice_line` sauber über alle Consumer, Re-Exports und Tests umstellen — ohne Rückwärtskompatibilität für Legacy-Aufrufer zu brechen. | 5 `pytest`-Tests über alle Module + Re-Export + Legacy-Call |
| **`AE-03`** | **Broken Migration / Error-Recovery** | `cfg/loader.py`, `cfg/schema.py`, `cfg/migrate.py`, `fixtures/legacy.json`, `tests/test_cfg.py` | Zirkulären Import auflösen und Inkonsistenz `retry_ms` vs. `timeout_ms` sauber über Schema, Migration, Loader und Tests reparieren. | 5 `pytest`-Tests (Import-Reihenfolge, Schema-Validierung, Migration) |
| **`AE-04`** | **Unbekanntes internes SDK (`read_file`-Zwang)** | `sdk/ledger_sdk.py`, `jobs/report_job.py`, `tests/test_job.py` | `build_daily_digest(store, day)` implementieren — ausschließlich mit den nicht-standardisierten APIs aus `sdk/ledger_sdk.py` (`open_session_tx`, `commit_entry_v3`, `seal_batch_digest`, `LedgerConflictErr` Retry). | 5 `pytest`-Tests inkl. Conflict-Retry & Digest-Integrität |
| **`AE-05`** | **Subtiler Async-/Concurrency-Bug** | `cache/async_cache.py`, `tests/test_cache.py` | Zwei Concurrency-Bugs im async Cache beheben: Singleflight-Coalescing (parallele Misses für denselben Key dürfen den Loader nur **1×** aufrufen) und Generation-Token gegen Stale-Write-Overwrite nach `invalidate()`. | 5 `pytest`-Tests inkl. `asyncio.gather` Stress-Test & Invalidation-Race |

## 3 · Gemessene Metriken pro Task & Modell

- **`passed`:** Alle externen Abnahmetests grün (`exit_code == 0`).
- **`subtests`:** Anzahl bestandener Einzeltests (gesamt `26` über alle 5 Tasks).
- **`wall_s`:** Reale Wall-Clock-Laufzeit des `hermes`-Prozesses bis Abschluss oder Timeout.
- **`usage`:** `prompt_tokens`, `completion_tokens`, `total_tokens`, `api_calls` (aus `--usage-file`, sofern erzeugt).
- **`diff_stats`:** Geänderte Dateien und eingefügte/gelöschte Zeilen (`git diff --stat`).

## 4 · Ablage

- **Fixtures:** `agentic_eval/tasks/AE-01` .. `AE-05`
- **Externe Verifier:** `agentic_eval/hidden_tests/test_ae01.py` .. `test_ae05.py`
- **Runner:** `agentic_eval/run_agentic_eval.py`
- **Ergebnisse:** `agentic_eval/results/<model_slug>/summary.json` + `SUMMARY_ALL.json`
