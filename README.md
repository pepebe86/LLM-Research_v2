# Praxis-Suite v2 (40-Test-Benchmark: `DT-01`–`DT-32` & `CS-01`–`CS-08`)

Eigenständiges, direkt ausführbares Paket für die 40-Test-Praxissuite (vorbereitet als Basis für das v2-Repository).

## Struktur
- `benchmark_suite/` — Runner (`run_benchmark.py`), OpenAI/oMLX- & `kiro-cli`-Client (`client.py`), EU-Cellar-Korpus-Downloader (`corpus.py`), alle 32 deterministischen Tests (`deterministic_cases.py`) und 8 Creative Showcases (`creative_cases.py`)
- `docs/` — Vollständige zweisprachige Spezifikationen ([DETERMINISTIC_TESTS.md](docs/DETERMINISTIC_TESTS.md), [CREATIVE_SHOWCASES.md](docs/CREATIVE_SHOWCASES.md))
- `results/` — Referenz-Ergebnisse (`Qwen_4_35B`, `Gemma_4_26B`, `claude-haiku-5.5`)

## Schnellstart
```bash
cd praxis_suite_v2

# Alle 40 Tests auflisten
python3 -m benchmark_suite.run_benchmark --list

# Lokales Modell gegen oMLX/OpenAI-API testen
python3 -m benchmark_suite.run_benchmark --model "Qwen 4 35B" --suite all --lang de

# Cloud-Referenz via kiro-cli (inkl. Credit-Tracking)
python3 -m benchmark_suite.run_benchmark --model claude-haiku-5.5 --backend kiro --suite all --lang de
```

## Abhängigkeiten
- Basis (`DT-01`–`DT-32`): Python 3.9+ (keine externen Pakete nötig)
- Schach (`CS-03`): `pip install python-chess` + `brew install stockfish`
- JS-Syntax-Gate (`CS-01`, `CS-04`–`CS-07`): `node` (`node --check`)
