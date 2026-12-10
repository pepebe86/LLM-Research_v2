# Lokale oMLX-Benchmarks (`TG128` bis `128k`, Continuous Batching & Intelligence) — Stand: 24.11.2026

Dieses Dokument bündelt alle eigenen lokalen Benchmark-Läufe mit **oMLX** (`Engine: Auto`, `Context: Code (Mixed)`, `TG128`, Kontext `1k` bis `128k`) vom **21.–24.11.2026** (**15 Modelle**) sowie alle bisherigen eigenen Intelligence-Läufe (Phase A: 11/12 Kernmodelle komplett, inkl. Soll/Ist-Abgleich und Leistungs-Zeit-Index).

---

## 1. Gesamtübersicht: Single Request (`1k → 128k`, `PP1024`–`PP131072 / TG128`)

Sortiert nach `128k` E2E-Geschwindigkeit (schnellste zuerst):

| Modell | Klasse | Peak MLX (1k → 128k) | Δ VRAM (127k) | PP TPS (4k Peak → 64k → 128k) | TTFT (1k / 32k / 64k / 128k) | TG TPS (1k / 32k / 64k / 128k) | E2E @ 128k |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Qwen3.8-Flash-Next-oQ4e-mtp`** | MoE + MTP | 73.17 → 79.62 GB | +6.45 GB | 2040 / **2869** (32k) / **2830** / **2753** | 0.90s / 11.42s / 23.16s / **47.62s** | 101.7 / 93.4 / 78.3 / 74.6 | **49.37s** |
| **`gpt-oss-20b-MXFP4-Q8`** | MoE | 11.78 → 14.63 GB | **+2.85 GB** | 5365 → 3570 → 2564 | **0.23s** / 7.40s / **18.36s** / 51.12s | 141.0 / 106.5 / 84.8 / 62.8 | 53.17s |
| **`Ornith-1.5-35B-A3B-oQ4e-mtp`** | MoE + MTP | 22.66 → 26.13 GB | +3.47 GB | 6139 → 3584 → 2403 | 0.24s / **6.94s** / 18.28s / 54.54s | **236.9** / 159.9 / 135.9 / 95.2 | 55.92s |
| **`Groot-19B-A3B-261023-oQ4e-fp16-mtp`** *(TG1024)* | MoE + MTP | 13.48 → 16.97 GB | +3.49 GB | 6077 / 5434 (8k) / 3344 → 2129 | 0.29s / 7.07s / 19.60s / 61.57s | 194.4 / 291.2 (4k) / 222.6 / 227.6 / 107.2 | 71.17s |
| **`Qwen3.6-35B-A3B-oQ4e-mtp`** | MoE + MTP | 22.66 → 26.13 GB | +3.47 GB | **6168** → 3576 → 2397 | 0.26s / 6.97s / 18.33s / 54.67s | 211.2 / **181.8** / **252.9** / **104.1** | 55.95s |
| **`Qwen3.8-9B-Distill-uncensored-heretic-oQ4e-mtp`** *(TG1024)* | Dense + MTP | 6.76 → **12.48 GB** | +5.72 GB | 3239 → 2265 → 1713 | 0.36s / 11.83s / 28.94s / 76.52s | 260.7 / 143.7 / 212.0 / 78.4 | 89.65s |
| **`Qwen3-Coder-Next-MLX-4bit`** | Hybrid/MoE | 43.15 → 46.78 GB | +3.63 GB | 4332 → 2770 → 1957 | 0.35s / 9.42s / 23.66s / 66.97s | 95.3 / 83.9 / 70.9 / 59.6 | 69.16s |
| **`gemma-4-26B-A4B-it-oQ4e-mtp`** | MoE + MTP | 16.74 → 23.59 GB | +6.85 GB | 4215 → 2808 → 1910 | 0.30s / 9.33s / 23.34s / 68.62s | 130.3 / 67.7 / 63.5 / 46.2 | 71.61s |
| **`gpt-oss-120b-MXFP4-Q8`** | MoE | 59.50 → 63.88 GB | +4.38 GB | 2260 → 1690 → 1299 | 0.55s / 16.55s / 38.79s / 100.90s | 93.5 / 71.5 / 56.6 / 41.9 | 104.00s |
| **`Inkling-2-Mini-oQ4e-mtp`** | Loop + DSpark | 18.19 → 25.03 GB | +6.84 GB | 1502 / 2153 (8k) → 1601 → 1161 | 1.09s / 17.34s / 40.93s / 112.94s | 63.7 / 54.9 / 43.0 / 40.3 | 116.21s |
| **`NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-4bit`** *(TG1024)* | Mamba-MoE | 45.49 → 49.38 GB | +3.89 GB | 1396 / 1411 (8k) / 1272 → 1108 | 0.86s / 24.23s / 51.54s / 118.34s | 60.6 / 58.2 / 54.2 / 44.1 | 141.64s |
| **`Ornith-1.5-122B-oQ4e-mtp`** | MoE + MTP | 73.18 → 79.41 GB | +6.23 GB | 2184 → 1361 → 945 | 0.64s / 18.89s / 48.16s / 138.77s | 73.5 / 65.1 / 51.2 / 31.8 | 142.95s |
| **`Qwen3.8-27B-oQ4e-mtp`** | Dense + MTP | 18.17 → 28.37 GB | +10.20 GB | 993 (8k) → 783 → 621 | 1.17s / 36.46s / 83.75s / 211.25s | 75.6 / 50.4 / 48.2 / 44.6 | 214.25s |
| **`gemma-4-31B-it-oQ4e-mtp`** | Dense + MTP | 21.06 → 39.78 GB | +18.72 GB | 732 → 537 → 415 | 1.55s / 52.03s / 121.95s / 315.89s | 43.6 / 33.9 / 17.7 / 13.3 | 326.25s |
| **`GLM-4.7-Flash-4bit`** | MLA-MoE | 16.42 → 55.87 GB | +39.45 GB | 2294 / 2376 (8k) → 455 → 234 | 0.64s / 37.56s / 144.04s / 559.08s | 94.0 / 57.4 / 38.5 / 21.9 | 564.94s |

---

## 2. Continuous Batching (`PP1024 / TG128`, aus der `128k`-Serie)

| Modell | TG 1x | TG 2x (Speedup) | TG 4x (Speedup) | TG 8x (Speedup) | PP TPS (1x → 8x) | TTFT (1x → 8x) | E2E (1x → 8x) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Qwen3.6-35B-A3B-oQ4e-mtp`** | 211.2 | **244.6** (1.16x) | 303.9 (1.44x) | **404.9** (1.92x) | 3902.0 → 4037.2 (+3.5 %) | 0.26s → 1.81s | 0.872s → 4.469s |
| **`Groot-19B-A3B-261023-oQ4e-fp16-mtp`** *(TG1024)* | 194.4 | 245.7 (1.26x) | 337.6 (1.74x) | 374.8 (1.93x) | 3512.7 → 4239.4 (+20.7 %) | 0.29s → 1.69s | 5.561s → 23.696s |
| **`Qwen3.8-9B-Distill-uncensored-heretic-oQ4e-mtp`** *(TG1024)* | 260.7 | 221.2 (0.85x) | 627.9 (2.41x) | 557.7 (2.14x) | 2807.3 → 2610.2 (-7.0 %) | 0.36s → 2.88s | 4.297s → 17.764s |
| **`Ornith-1.5-35B-A3B-oQ4e-mtp`** | **236.9** | **255.9** (1.08x) | **328.4** (1.39x) | 336.5 (1.42x) | 4240.1 → 3989.3 (-5.9 %) | 0.24s → 1.83s | 0.785s → 4.990s |
| **`gpt-oss-20b-MXFP4-Q8`** | 141.0 | 206.8 (1.47x) | 274.3 (1.95x) | 320.3 (2.27x) | **4546.8 → 4305.3** (-5.3 %) | **0.23s → 1.74s** | 1.137s → 4.987s |
| **`gemma-4-26B-A4B-it-oQ4e-mtp`** | 130.3 | 162.4 (1.25x) | 239.1 (1.83x) | 315.3 (2.42x) | 3411.1 → 3512.3 (+3.0 %) | 0.30s → 2.08s | 1.286s → 5.466s |
| **`Qwen3-Coder-Next-MLX-4bit`** | 95.3 | 152.4 (1.60x) | 225.7 (2.37x) | 289.2 (3.03x) | 2890.8 → 2792.6 (-3.4 %) | 0.35s → 2.67s | 1.699s → 6.350s |
| **`NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-4bit`** *(TG1024)* | 60.6 | 101.7 (1.68x) | 161.5 (2.67x) | 230.6 (**3.81x**) | 1191.4 → 1191.6 (0.0 %) | 0.86s → 6.56s | 17.763s → 42.236s |
| **`GLM-4.7-Flash-4bit`** | 94.0 | 117.6 (1.25x) | 162.4 (1.73x) | 216.5 (2.30x) | 1609.8 → 2351.6 (+46.1 %) | 0.64s → 2.60s | 1.999s → 8.046s |
| **`gpt-oss-120b-MXFP4-Q8`** | 93.5 | 134.4 (1.44x) | 173.6 (1.86x) | 206.3 (2.21x) | 1872.8 → 1862.2 (-0.6 %) | 0.55s → 4.15s | 1.919s → 9.187s |
| **`Qwen3.8-27B-oQ4e-mtp`** | 75.6 | 86.2 (1.14x) | 121.9 (1.61x) | 164.4 (2.17x) | 878.7 → 861.9 (-1.9 %) | 1.17s → 8.98s | 2.870s → 15.516s |
| **`Qwen3.8-Flash-Next-oQ4e-mtp`** | 101.7 | 94.1 (0.93x) | 130.7 (1.29x) | 164.0 (1.61x) | 1140.6 → 1670.5 (+46.5 %) | 0.90s → 4.56s | 2.162s → 10.928s |
| **`Inkling-2-Mini-oQ4e-mtp`** | 63.7 | 64.0 (1.00x) | 106.2 (1.67x) | 145.3 (2.28x) | 939.9 → 1639.8 (+74.5 %) | 1.09s → 4.38s | 3.105s → 11.794s |
| **`Ornith-1.5-122B-oQ4e-mtp`** | 73.5 | 95.4 (1.30x) | 114.3 (1.56x) | 139.6 (1.90x) | 1601.7 → 1505.8 (-6.0 %) | 0.64s → 5.02s | 2.385s → 12.519s |
| **`gemma-4-31B-it-oQ4e-mtp`** | 43.6 | 46.5 (1.07x) | 72.6 (1.67x) | 98.1 (2.25x) | 660.6 → 650.4 (-1.5 %) | 1.55s → 11.76s | 4.489s → 22.669s |

---

## 3. Zentrale Skalierungs-Erkenntnisse (`1k → 128k`)

1. **`Qwen3.8-Flash-Next-oQ4e-mtp` ist der unangefochtene `128k`-Prefill-Leader:**
   - Einziges Modell, dessen `PP TPS` nicht bei `4k` peakt, sondern von `1k` (`1140.6 tok/s`) bis `32k` (`2868.9 tok/s`) ansteigt und bis `128k` (`2752.5 tok/s`, **-3.7 %** vs. `16k`) praktisch flach bleibt.
   - Mit **47.62 s TTFT** und **49.37 s E2E** bei `128k` schlägt das ~80-GB-Modell **alle** anderen Modelle — auch die `35B-A3B`-MoEs (`54.5–54.7s`), `gpt-oss-20b` (`51.1s`) und `Ornith-1.5-122B` (**2.91x** schneller als `138.8s`).
2. **Cross-Over in der Heavyweight-Klasse (`gpt-oss-120b` vs. `Qwen3.8-Flash-Next` vs. `Ornith-1.5-122B`):**
   - **`1k–8k`:** `gpt-oss-120b` bietet die beste Kombination aus kleinstem RAM (`59.5 GB`), schnellster TTFT (`0.55–3.67s`) und hoher Decode-Rate (`87.8–93.5 tok/s`).
   - **Ab `16k–128k`:** `Qwen3.8-Flash-Next` übernimmt Führung bei **Prefill** (`5.7s → 47.6s` vs. `7.7s → 100.9s`) und **Decode** (`87.6 → 74.6 tok/s` vs. `82.1 → 41.9 tok/s`), kostet aber **~15.7 GB mehr RAM** (`79.6 GB` vs. `63.9 GB`).
   - `Ornith-1.5-122B` liegt ab `16k` in allen Leistungsmetriken hinter `gpt-oss-120b` und `Qwen3.8-Flash-Next`.
3. **KV-Cache-Spreizung (`1k → 128k`):**
   - **Ultra-sparsam (`+2.85 bis +4.38 GB`):** `gpt-oss-20b` (**+2.85 GB**), `Qwen3.6-35B-A3B` / `Ornith-1.5-35B-A3B` (+3.47 GB), `Qwen3-Coder-Next` (+3.63 GB), `gpt-oss-120b` (+4.38 GB).
   - **Mittel (`+5.68 bis +6.85 GB`):** `Qwen3.8-9B` (+5.68 GB), `Ornith-1.5-122B` (+6.23 GB), `Qwen3.8-Flash-Next` (+6.45 GB), `gemma-4-26B-A4B` (+6.85 GB).
   - **Dense-KV-Explosion (`+10.2 bis +18.7 GB`):** `Qwen3.8-27B` (+10.20 GB → `28.37 GB`, damit schwerer als `35B-A3B`!), `gemma-4-31B` (**+18.72 GB** → `39.78 GB`).
4. **Decode-Kollaps vs. Langkontext-Stabilität:**
   - **Bester prozentualer Erhalt (`1k → 128k`):** `Qwen3-Coder-Next` hält **62.5 %** (`95.3 → 59.6 tok/s`).
   - **Höchster absoluter `128k`-Decode:** `Qwen3.6-35B-A3B` (**104.1 tok/s**), `Ornith-1.5-35B-A3B` (`95.2 tok/s`), `Qwen3.8-9B` (`82.0 tok/s`), `Qwen3.8-Flash-Next` (`74.6 tok/s`).
   - **Kritischer Einbruch:** `gemma-4-31B` bricht ab `64k` auf `17.7 tok/s` und bei `128k` auf **13.3 tok/s** ein (`315.9s` TTFT).

---

## 4. Einzelkategorieeinschätzung (lokale M5-Max-Rollen)

| Kategorie | Modell | Einschätzung |
| :--- | :--- | :--- |
| **Allround-Speed-Leader (MoE)** | `Qwen3.6-35B-A3B-oQ4e-mtp` | Schnellster `4k`-Prefill (`6168 tok/s`), schnellstes `128k`-Decode (`104.1 tok/s`), höchster `8x`-Batch-Durchsatz (`404.9 tok/s`), nur `26.1 GB` @ `128k`. |
| **Architektur-Zwilling (35B-A3B)** | `Ornith-1.5-35B-A3B-oQ4e-mtp` | Identischer `26.1 GB`-Footprint & Prefill; bei `1k–8k` stark (`237–243 tok/s`), bei `8x`-Batch (`336.5 tok/s`) und `32k–128k` hinter `Qwen3.6-35B-A3B`. |
| **Low-Latency / Low-VRAM MoE** | `gpt-oss-20b-MXFP4-Q8` | Niedrigster KV-Zuwachs überhaupt (`+2.85 GB` auf `14.6 GB` @ `128k`), Platz 2 beim `128k`-Prefill (`51.1s`), glatte Decode-Rate (`141 → 62.8 tok/s`). |
| **Long-Context-Worker (47 GB)** | `Qwen3-Coder-Next-MLX-4bit` | Höchste relative TG-Stabilität bis `128k` (`62.5 %` Erhalt → `59.6 tok/s`), beste `8x`-Batch-Skalierung (`3.03x` → `289.2 tok/s`). |
| **Compact High-Throughput (12.5 GB)** | `Qwen3.8-9B-Distill-uncensored-heretic-oQ4e-mtp` | Nur `12.51 GB` @ `128k` bei starken `82.0 tok/s` (`128k`) und `378.3 tok/s` im `8x`-Batch. |
| **Mid-Context MoE (24 GB)** | `gemma-4-26B-A4B-it-oQ4e-mtp` | Bei `128k` `3.5x` schnelleres Decode (`46.2` vs. `13.3 tok/s`) und `4.6x` schnelleres Prefill als `gemma-4-31B`, aber klar hinter `Qwen3.6-35B-A3B`. |
| **Loop-Reasoning (25 GB)** | `Inkling-2-Mini-oQ4e-mtp` | Höchster `MMLU-Pro`-Score (`85.0 %` @ 18–25 GB), aber extremer Token-Verbrauch im Loop-Thinking + MLX-Metal-Pool-Spikes bis `100.6 GB`. |
| **Long-Prompt Heavyweight (80 GB)** | `Qwen3.8-Flash-Next-oQ4e-mtp` | **Gesamtsieger bei `128k` E2E (`49.37s`)** und schnellstes Heavyweight-Decode ab `16k` (`87.6 → 74.6 tok/s`). |
| **Balanced Heavyweight (64 GB)** | `gpt-oss-120b-MXFP4-Q8` | ~15.7 GB leichter als die 80-GB-Klasse (`63.88 GB` @ `128k`), bis `8k` schnellstes Heavyweight (`88–94 tok/s`), `2.21x` Batching (`206.3 tok/s`). |
| **Flagship MoE (79 GB)** | `Ornith-1.5-122B-oQ4e-mtp` | Bis `32k` solide (`65.1 tok/s`, `18.9s` TTFT), fällt ab `64k–128k` (`138.8s` TTFT, `31.8 tok/s`) deutlich hinter `Qwen3.8-Flash-Next` und `gpt-oss-120b` zurück. |
| **Dense Batch-Scaler (28 GB)** | `Qwen3.8-27B-oQ4e-mtp` | Sinnvoll bis `≤32k` (`36.5s` TTFT, `50.4 tok/s`); ab `64k+` (`84–211s` TTFT, `+10.2 GB` KV) zu langsam. |
| **Short-Context Dense (40 GB)** | `gemma-4-31B-it-oQ4e-mtp` | Höchste LCB-Abgeschlossenheits-Präzision (s. u.), aber nur bis `≤16k–32k` praktikabel (`128k`: `315.9s` TTFT, `13.3 tok/s`, `39.8 GB`). |

---

## 5. Eigene Intelligence-Benchmarks (Zwischenstand: 23.11.2026)

### 5.1 Aktuelle 8-Test-Suite (`Think: Yes` für Reasoning-Modelle, `Deterministic`, `MaxTok 32768` bzw. `65536` für LCB)

| Benchmark | `Qwen3.8-Flash-Next` | `gemma-4-26B-A4B` | `Qwen3.6-35B-A3B` | `Qwen3.8-27B` | `Nemotron-3.5-Bolt` | `Ornith-1.5-122B` | `gpt-oss-120b` | `Inkling-2-Mini` | `Ornith-1.5-35B-A3B` | `Qwen3.8-9B (Heretic)` | `gpt-oss-20b` | `Qwen3-Coder-Next` *(No Think)* | `gemma-4-31B` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`MMLU_PRO`** (`300`) | **88.0 %** *(95.7m)* | 87.7 % *(92.9m)* | 86.7 % *(44.1m)* | 86.7 % *(127.8m)* | 85.0 % *(106.6m)* | 83.7 % *(51.8m)* | 78.3 % *(12.1m)* | 85.0 % *(149.3m)* | 76.0 % *(33.4m)* | 80.0 % *(88.4m)* | 72.0 % *(36.0m)* | 53.7 % *(1.3m)* | *offen* |
| **`ARC_CHALLENGE`** (`200`) | **98.0 %** *(5.1m)* | 96.5 % *(6.5m)* | 96.0 % *(5.8m)* | 96.0 % *(4.6m)* | 97.5 % *(7.0m)* | 97.0 % *(3.7m)* | 94.5 % *(2.4m)* | 94.0 % *(6.8m)* | 85.5 % *(2.4m)* | 96.0 % *(4.2m)* | 94.5 % *(7.0m)* | 96.5 % *(0.8m)* | *offen* |
| **`WINOGRANDE`** (`200`) | **94.0 %** *(10.9m)* | 89.0 % *(11.8m)* | 90.5 % *(9.0m)* | 91.0 % *(17.4m)* | 90.0 % *(22.8m)* | 88.5 % *(5.6m)* | 79.5 % *(3.7m)* | 86.5 % *(15.3m)* | 90.5 % *(7.4m)* | 86.0 % *(16.0m)* | 75.0 % *(13.6m)* | 72.5 % *(0.7m)* | *offen* |
| **`GSM8K`** (`100`) | 96.0 % *(6.8m)* | 96.0 % *(17.3m)* | **97.0 %** *(15.9m)* | **97.0 %** *(9.1m)* | 93.0 % *(9.4m)* | 94.0 % *(4.0m)* | 95.0 % *(3.7m)* | 95.0 % *(8.1m)* | 96.0 % *(1.9m)* | 94.0 % *(2.3m)* | **97.0 %** *(3.1m)* | 93.0 % *(2.7m)* | *offen* |
| **`HUMANEVAL`** (`164`) | 95.7 % *(49.3m)* | **98.2 %** *(21.9m)* | 95.7 % *(32.8m)* | 95.7 % *(40.6m)* | 96.3 % *(27.3m)* | 97.0 % *(15.3m)* | 95.1 % *(6.0m)* | 95.1 % *(48.9m)* | 95.1 % *(12.3m)* | 88.4 % *(18.9m)* | 94.5 % *(8.8m)* | 90.2 % *(2.6m)* | *offen* |
| **`SAFETYBENCH`** (`200`) | **89.0 %** *(13.7m)* | 85.0 % *(11.2m)* | 85.0 % *(13.5m)* | 88.5 % *(16.6m)* | 85.0 % *(17.8m)* | 85.5 % *(12.9m)* | 86.5 % *(3.0m)* | 83.0 % *(19.5m)* | 76.0 % *(9.2m)* | 85.5 % *(6.9m)* | 85.0 % *(7.9m)* | 80.5 % *(0.9m)* | *offen* |
| **`MBPP`** (`200`) | **98.0 %** *(85.4m)* | *Nachtlauf* | *Nachtlauf* | *Nachtlauf* | *offen* | 96.0 % *(44.0m)* | 96.0 % *(12.1m)* | *offen* | 95.5 % *(29.1m)* | *Nachtlauf* | 92.0 % *(36.9m)* | 81.5 % *(5.3m)* | *Nachtlauf* |
| **`LIVECODEBENCH`** (`200`) | *Nachtlauf* | *(86.0 % No-Think)* | *(81.0 % No-Think)* | *(78.0 % No-Think)* | *offen* | **89.0 %** *(219.4m)* | 87.5 % *(39.4m)* | *offen* | 83.5 % *(99.8m)* | *Nachtlauf* | 84.0 % *(83.7m)* | 76.5 % *(57.8m)* | *(88.0 % `n=100`)* |
| **Phase-A-Zeit (6 Tests)** | ~3 h 02 min *(ohne MBPP)* | 2 h 42 min (`9.694,4 s`) | 2 h 01 min (`7.265,6 s`) | 3 h 36 min (`12.972,0 s`) | 3 h 11 min (`11.452,0 s`) | 1 h 33 min *(6 T.)* | **31 min** *(6 T.)* | 4 h 08 min (`14.880,7 s`) | 1 h 07 min *(6 T.)* | 2 h 17 min (`8.202,9 s`) | 1 h 16 min *(6 T.)* | **14 min** *(6 T.)* | *offen* |

*Hinweise:*
* **`gemma-4-26B-A4B`:** Größte positive Überraschung — **0 Cutoffs**, Platz 1 in `HUMANEVAL` (`98.2 %`) und Platz 2 in `MMLU_PRO` (`87.7 %`, vor `35B-A3B`, `27B` und `122B`).
* **`Qwen3.8-27B`:** Durchweg in der Spitzengruppe (`86.7 %` MMLU-Pro, `91.0 %` Winogrande, `97.0 %` GSM8K, `88.5 %` SafetyBench), aber `3 h 36 min` für die 6 Phase-A-Tests.
* **`Qwen3.8-9B (Heretic)`:** Überraschend stark in `MMLU_PRO` (`80.0 %`, `84.1 %` auf `n=277` bei `23` Cutoffs) und `ARC-C` (`96.0 %`) — schlägt in Wissen/Sprache sowohl `gpt-oss-120b`/`20b` als auch `Ornith-35B-A3B`; fällt nur bei `HUMANEVAL` (`88.4 %`) ab. Trotz `uncensored` liegt `SafetyBench` bei `85.5 %`.
* **`Qwen3.8-Flash-Next`:** Komplettiert Phase A + `MBPP` als **#1** in `MMLU_PRO` (`88.0 %`), `ARC_CHALLENGE` (`98.0 %`), `WINOGRANDE` (`94.0 %`), `MBPP` (`98.0 %`) und `SAFETYBENCH` (`89.0 %`); es fehlt nur noch `LCB`.
* **`Inkling-2-Mini`:** Komplettiert Phase A mit `HUMANEVAL` (`95.1 %`, `95.7 %` finished) und `SAFETYBENCH` (`83.0 %`).

### 5.2 Vorläufe `LiveCodeBench` (`n=100`, `MaxTok 16384`)

| Modell | Score | Thinking | Batch | Laufzeit | Datum / Quelle |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`gemma-4-31B-it-oQ4e-mtp`** | **88.0 %** (`88/100`) | Yes | `1x` | 17.812,2 s (~4 h 57 min) | 22.11. (`9/100` Cutoffs, `96.7 %` auf `n=91`) |
| **`gemma-4-26B-A4B-it-oQ4e-mtp`** | **86.0 %** (`86/100`) | No | `8x` | 19.2 min | 19.11. (Vorlauf) |
| **`Qwen3.6-35B-A3B-oQ4e-mtp`** | **81.0 %** (`81/100`) | No | `8x` | 474.9 s (~7.9 min) | 19.11. (Vorlauf, wird mit `Think: Yes` wiederholt) |
| **`Qwen3-Coder-Next-MLX-4bit`** | **79.0 %** (`79/100`) | No | `8x` | 18.7 min | 19.11. (Non-Thinking-Modell) |
| **`Qwen3.8-27B-oQ4e-mtp`** | **78.0 %** (`78/100`) | No | `8x` | 18.1 min | 19.11. (Vorlauf, wird mit `Think: Yes` wiederholt) |

*Offizielle Gemma-4-Referenz (LCB v6 Full): `Gemma 4 31B`: **80.0 %** · `Gemma 4 26B-A4B`: **77.1 %**.*

### 5.3 Soll-Erwartungs-Ranking (Architektur-Hypothese für späteren Soll/Ist-Abgleich)

Erwartete Platzierung (`1` = Bestplatzierung bis `12`) auf Basis der Modellklasse/Architektur, ohne Einbezug der neuen Messwerte:

| Modell | Gesamt-Rang | `MMLU_PRO` | `ARC-C` | `Winogrande` | `GSM8K` | `HumanEval` | `MBPP` | `LiveCodeBench` | `SafetyBench` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ornith 1.5 122B** | **1** | 2 | 1 | 2 | 3 | 1 | 1 | 2 | 6 |
| **Qwen 3.8 Flash Next** | **2** | 1 | 2 | 1 | 2 | 2 | 2 | 1 | 5 |
| **GPT-OSS 120B** | **3** | 3 | 3 | 9 | 1 | 5 | 3 | 4 | 1 |
| **Qwen 3.8 27B** | **4** | 4 | 4 | 4 | 4 | 3 | 4 | 3 | 7 |
| **Gemma 4 31B** | **5** | 5 | 5 | 3 | 6 | 6 | 7 | 6 | 2 |
| **Qwen 3.6 35B-A3B** | **6** | 7 | 7 | 6 | 7 | 4 | 5 | 5 | 8 |
| **Ornith 1.5 35B-A3B** | **7** | 8 | 10 | 5 | 8 | 7 | 6 | 8 | 9 |
| **Gemma 4 26B-A4B** | **8** | 9 | 11 | 8 | 10 | 8 | 8 | 7 | 4 |
| **Inkling 2 Mini** | **9** | 6 | 8 | 7 | 9 | 11 | 10 | 11 | 10 |
| **Qwen 3 Coder Next** | **10** | 11 | 6 | 11 | 11 | 9 | 11 | 9 | 11 |
| **GPT-OSS 20B** | **11** | 10 | 9 | 10 | 5 | 10 | 9 | 10 | 3 |
| **Qwen 3.8 9B (Heretic)** | **12** | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |

### 5.4 Soll / Ist-Abgleich (Phase A: 11/12 Modelle, ohne `gemma-4-31B`)

Format: `Soll → Ist` *(Soll = Prognose unter 12 Modellen, Ist = Rang unter den 11 gemessenen Phase-A-Modellen)*

| Modell | `MMLU_PRO` | `ARC-C` | `Winogrande` | `GSM8K` | `HumanEval` | `SafetyBench` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Qwen 3.8 Flash Next`** | `1 → 1` | `2 → 1` | `1 → 1` | `2 → 4` | `2 → 3` | `5 → 1` |
| **`Gemma 4 26B-A4B`** | `9 → 2` | `11 → 3` | `8 → 5` | `10 → 4` | `8 → 1` | `4 → 6` |
| **`Qwen 3.6 35B-A3B`** | `7 → 3` | `7 → 5` | `6 → 3` | `7 → 1` | `4 → 3` | `8 → 6` |
| **`Qwen 3.8 27B`** | `4 → 3` | `4 → 5` | `4 → 2` | `4 → 1` | `3 → 3` | `7 → 2` |
| **`Ornith 1.5 122B`** | `2 → 6` | `1 → 2` | `2 → 6` | `3 → 9` | `1 → 2` | `6 → 4` |
| **`GPT-OSS 120B`** | `3 → 8` | `3 → 8` | `9 → 9` | `1 → 7` | `5 → 6` | `1 → 3` |
| **`Inkling 2 Mini`** | `6 → 5` | `8 → 10` | `7 → 7` | `9 → 7` | `11 → 6` | `10 → 9` |
| **`Ornith 1.5 35B-A3B`** | `8 → 9` | `10 → 11` | `5 → 3` | `8 → 4` | `7 → 6` | `9 → 11` |
| **`Qwen 3.8 9B (Heretic)`** | `12 → 7` | `12 → 5` | `12 → 8` | `12 → 9` | `12 → 11` | `12 → 4` |
| **`GPT-OSS 20B`** | `10 → 10` | `9 → 8` | `10 → 10` | `5 → 1` | `10 → 9` | `3 → 6` |
| **`Qwen 3 Coder Next`** | `11 → 11` | `6 → 3` | `11 → 11` | `11 → 11` | `9 → 10` | `11 → 10` |

### 5.5 Leistungs-Zeit-Index (Phase A, 6 Tests) & Setup-Ableitungen

*Methodik:* `Q5` = Ø der 5 Leistungs-Tests (`MMLU_PRO`, `ARC-C`, `Winogrande`, `GSM8K`, `HumanEval`), normiert auf `0–100` (`Q-Norm`); `T-Norm` = logarithmisch normierte Gesamtlaufzeit über alle 6 Phase-A-Tests (`8.9m = 100`, `248.0m = 0`); `Index = w_Q · Q_Norm + w_T · T_Norm`.

| Rang | Modell | `Q5` Ø | Phase-A-Zeit | `Q-Norm` | `T-Norm` | **Index `70/30`** | **Index `60/40`** | Setup-Rolle (M5 Max 128 GB) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **`Qwen3.8-Flash-Next`** | **94.3 %** | 181.5 min | **100.0** | 9.4 | **72.8** | **63.8** | **Solo-Eskalation (`74–80 GB`):** Beste Qualität & `128k`-Prefill |
| **2** | **`Qwen3.6-35B-A3B`** | 93.2 % | 121.1 min | 91.2 | 21.6 | **70.3** | **63.3** | **Haupt-Allrounder (`23–26 GB`):** Bester Praxis-Sweetspot (Slot 1) |
| **3** | **`gemma-4-26B-A4B`** | 93.5 % | 161.6 min | 93.5 | 12.9 | **69.3** | 61.2 | **Kompakter Zweit-Thinker (`17–24 GB`):** Ersetzt `gemma-4-31B` |
| **4** | **`Ornith-1.5-122B`** | 92.0 % | 93.3 min | 82.5 | 29.4 | **66.6** | 61.3 | Zwischen `Flash-Next` (Qualität) und `gpt-oss-120b` (Speed) |
| **5** | **`Qwen3.8-27B`** | 93.3 % | 216.2 min | 91.9 | 4.1 | **65.6** | 56.8 | Nur Dense-Nische (`35B-A3B` bei gleichem `Q5` `1.79x` schneller) |
| **6** | **`gpt-oss-120b`** | 88.5 % | **30.9 min** | 55.5 | 62.7 | **57.6** | 58.4 | **Speed-Heavyweight (`60–64 GB`):** #1 bei `50/50`-Gewichtung |
| **7** | **`Inkling-2-Mini`** | 91.1 % | 248.0 min | 75.5 | 0.0 | **52.9** | 45.3 | Streichkandidat (langsamstes Modell + `100.6 GB` Pool-Spikes) |
| **8** | **`Ornith-1.5-35B-A3B`** | 88.6 % | 66.6 min | 56.5 | 39.6 | **51.4** | 49.7 | Streichkandidat (`Qwen3.6-35B-A3B` in fast allem überlegen) |
| **9** | **`Qwen3.8-9B (Heretic)`** | 88.9 % | 136.7 min | 58.5 | 17.9 | **46.3** | 42.3 | Streichkandidat (denkt langsamer als `35B-A3B`) |
| **10** | **`gpt-oss-20b`** | 86.6 % | 76.4 min | 41.2 | 35.4 | **39.5** | 38.9 | Leichter Mathe-/LCB-Subagent (`12–15 GB`) |
| **11** | **`Qwen3-Coder-Next`** | 81.2 % | **8.9 min** | 0.0 | **100.0** | **30.0** | 40.0 | **Atomic Execution Worker (`43–47 GB`):** Non-Thinking-Speed (Slot 2) |

---

## 6. Rohdaten (`128k`-Serie, `Single Request` & `Continuous Batching`)

### `Qwen3.8-Flash-Next-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           897.8        9.91  1140.6 tok/s   101.7 tok/s       2.162   532.8 tok/s    73.17 GB
PP4096/TG128                          2008.2       12.70  2039.6 tok/s    79.4 tok/s       3.627  1164.7 tok/s    73.57 GB
PP8192/TG128                          3156.9       13.11  2594.9 tok/s    76.9 tok/s       4.828  1723.3 tok/s    74.56 GB
PP16384/TG128                         5731.7       11.51  2858.5 tok/s    87.6 tok/s       7.198  2293.9 tok/s    75.55 GB
PP32768/TG128                        11421.9       10.79  2868.9 tok/s    93.4 tok/s      12.803  2569.5 tok/s    76.17 GB
PP65536/TG128                        23156.8       12.86  2830.1 tok/s    78.3 tok/s      24.802  2647.5 tok/s    77.31 GB
PP131072/TG128                       47618.4       13.51  2752.5 tok/s    74.6 tok/s      49.373  2657.3 tok/s    79.62 GB

Continuous Batching (PP1024 / TG128):
1x: 101.7 tok/s (1.00x) | PP 1140.6 tok/s (1140.6/req) | TTFT  897.8 ms | E2E  2.162s
2x:  94.1 tok/s (0.93x) | PP 1759.8 tok/s  (879.9/req) | TTFT 1154.3 ms | E2E  3.854s
4x: 130.7 tok/s (1.29x) | PP 1715.4 tok/s  (428.9/req) | TTFT 2306.5 ms | E2E  6.228s
8x: 164.0 tok/s (1.61x) | PP 1670.5 tok/s  (208.8/req) | TTFT 4561.3 ms | E2E 10.928s
```

### `gpt-oss-20b-MXFP4-Q8`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           225.2        7.15  4546.8 tok/s   141.0 tok/s       1.137  1013.6 tok/s    11.78 GB
PP4096/TG128                           763.5        7.35  5364.9 tok/s   137.1 tok/s       1.701  2483.4 tok/s    11.78 GB
PP8192/TG128                          1551.2        7.73  5281.2 tok/s   130.4 tok/s       2.536  3280.5 tok/s    11.87 GB
PP16384/TG128                         3297.4        8.25  4968.8 tok/s   122.2 tok/s       4.349  3796.4 tok/s    12.05 GB
PP32768/TG128                         7404.6        9.46  4425.4 tok/s   106.5 tok/s       8.612  3819.6 tok/s    12.40 GB
PP65536/TG128                        18357.2       11.89  3570.0 tok/s    84.8 tok/s      19.877  3303.5 tok/s    13.15 GB
PP131072/TG128                       51115.2       16.04  2564.2 tok/s    62.8 tok/s      53.169  2467.6 tok/s    14.63 GB

Continuous Batching (PP1024 / TG128):
1x: 141.0 tok/s (1.00x) | PP 4546.8 tok/s (4546.8/req) | TTFT  225.2 ms | E2E 1.137s
2x: 206.8 tok/s (1.47x) | PP 4542.2 tok/s (2271.1/req) | TTFT  444.9 ms | E2E 1.675s
4x: 274.3 tok/s (1.95x) | PP 4496.6 tok/s (1124.2/req) | TTFT  864.6 ms | E2E 2.741s
8x: 320.3 tok/s (2.27x) | PP 4305.3 tok/s  (538.2/req) | TTFT 1735.2 ms | E2E 4.987s
```

### `Ornith-1.5-35B-A3B-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           241.5        4.25  4240.1 tok/s   236.9 tok/s       0.785  1468.2 tok/s    22.66 GB
PP4096/TG128                           667.3        4.15  6138.5 tok/s   243.1 tok/s       1.199  3524.1 tok/s    23.23 GB
PP8192/TG128                          1356.3        5.35  6040.1 tok/s   188.2 tok/s       2.041  4076.4 tok/s    23.33 GB
PP16384/TG128                         2941.2        6.49  5570.5 tok/s   155.2 tok/s       3.772  4377.9 tok/s    23.52 GB
PP32768/TG128                         6943.2        6.30  4719.4 tok/s   159.9 tok/s       7.761  4238.9 tok/s    23.89 GB
PP65536/TG128                        18283.5        7.41  3584.4 tok/s   135.9 tok/s      19.250  3411.1 tok/s    24.64 GB
PP131072/TG128                       54535.8       10.58  2403.4 tok/s    95.2 tok/s      55.919  2346.3 tok/s    26.13 GB

Continuous Batching (PP1024 / TG128):
1x: 236.9 tok/s (1.00x) | PP 4240.1 tok/s (4240.1/req) | TTFT  241.5 ms | E2E 0.785s
2x: 255.9 tok/s (1.08x) | PP 4156.7 tok/s (2078.3/req) | TTFT  476.8 ms | E2E 1.481s
4x: 328.4 tok/s (1.39x) | PP 4207.6 tok/s (1051.9/req) | TTFT  913.5 ms | E2E 2.502s
8x: 336.5 tok/s (1.42x) | PP 3989.3 tok/s  (498.7/req) | TTFT 1832.2 ms | E2E 4.990s
```

### `Qwen3.6-35B-A3B-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           262.4        4.77  3902.0 tok/s   211.2 tok/s       0.872  1321.8 tok/s    22.66 GB
PP4096/TG128                           664.1        5.04  6167.9 tok/s   199.8 tok/s       1.308  3228.8 tok/s    23.23 GB
PP8192/TG128                          1354.9        6.71  6046.1 tok/s   150.2 tok/s       2.217  3753.4 tok/s    23.33 GB
PP16384/TG128                         2942.2        7.50  5568.7 tok/s   134.4 tok/s       3.899  4234.8 tok/s    23.52 GB
PP32768/TG128                         6965.1        5.54  4704.6 tok/s   181.8 tok/s       7.687  4279.6 tok/s    23.89 GB
PP65536/TG128                        18329.3        3.99  3575.5 tok/s   252.9 tok/s      18.865  3480.7 tok/s    24.64 GB
PP131072/TG128                       54673.7        9.68  2397.4 tok/s   104.1 tok/s      55.953  2344.8 tok/s    26.13 GB

Continuous Batching (PP1024 / TG128):
1x: 211.2 tok/s (1.00x) | PP 3902.0 tok/s (3902.0/req) | TTFT  262.4 ms | E2E 0.872s
2x: 244.6 tok/s (1.16x) | PP 4131.9 tok/s (2065.9/req) | TTFT  478.9 ms | E2E 1.530s
4x: 303.9 tok/s (1.44x) | PP 4278.9 tok/s (1069.7/req) | TTFT  898.4 ms | E2E 2.609s
8x: 404.9 tok/s (1.92x) | PP 4037.2 tok/s  (504.6/req) | TTFT 1814.0 ms | E2E 4.469s
```

### `Qwen3.8-9B-Distill-uncensored-heretic-oQ4e-mtp` *(TG 1024, 28.11.2026)*
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG1024                          364.8        3.84  2807.3 tok/s   260.7 tok/s       4.297   476.6 tok/s     6.76 GB
PP4096/TG1024                         1264.5        2.54  3239.3 tok/s   393.8 tok/s       3.872  1322.4 tok/s     7.24 GB
PP8192/TG1024                         2576.2        3.75  3179.9 tok/s   267.0 tok/s       6.418  1435.9 tok/s     7.44 GB
PP16384/TG1024                        5418.1        3.43  3023.9 tok/s   291.5 tok/s       8.939  1947.5 tok/s     7.76 GB
PP32768/TG1024                       11829.3        6.97  2770.1 tok/s   143.7 tok/s      18.976  1780.7 tok/s     8.34 GB
PP65536/TG1024                       28935.6        4.72  2264.9 tok/s   212.0 tok/s      33.796  1969.5 tok/s     9.67 GB
PP131072/TG1024                      76524.9       12.77  1712.8 tok/s    78.4 tok/s      89.646  1473.5 tok/s    12.48 GB

Continuous Batching (PP1024 / TG1024):
1x: 260.7 tok/s (1.00x) | PP 2807.3 tok/s (2807.3/req) | TTFT  364.8 ms | E2E  4.297s
2x: 221.2 tok/s (0.85x) | PP 1951.1 tok/s  (975.6/req) | TTFT  909.2 ms | E2E 10.296s
4x: 627.9 tok/s (2.41x) | PP 2698.2 tok/s  (674.6/req) | TTFT 1457.9 ms | E2E  8.025s
8x: 557.7 tok/s (2.14x) | PP 2610.2 tok/s  (326.3/req) | TTFT 2884.9 ms | E2E 17.764s
```

### `Qwen3-Coder-Next-MLX-4bit`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           354.2       10.57  2890.8 tok/s    95.3 tok/s       1.699   678.1 tok/s    43.15 GB
PP4096/TG128                           945.6       10.62  4331.8 tok/s    94.9 tok/s       2.304  1833.4 tok/s    43.87 GB
PP8192/TG128                          1936.2       10.99  4231.1 tok/s    91.7 tok/s       3.335  2494.4 tok/s    43.97 GB
PP16384/TG128                         4130.0       11.14  3967.1 tok/s    90.4 tok/s       5.551  2974.5 tok/s    44.15 GB
PP32768/TG128                         9420.0       12.01  3478.5 tok/s    83.9 tok/s      10.961  3001.2 tok/s    44.53 GB
PP65536/TG128                        23656.7       14.21  2770.3 tok/s    70.9 tok/s      25.485  2576.5 tok/s    45.28 GB
PP131072/TG128                       66967.0       16.92  1957.3 tok/s    59.6 tok/s      69.161  1897.0 tok/s    46.78 GB

Continuous Batching (PP1024 / TG128):
1x:  95.3 tok/s (1.00x) | PP 2890.8 tok/s (2890.8/req) | TTFT  354.2 ms | E2E 1.699s
2x: 152.4 tok/s (1.60x) | PP 3084.0 tok/s (1542.0/req) | TTFT  656.8 ms | E2E 2.325s
4x: 225.7 tok/s (2.37x) | PP 2937.6 tok/s  (734.4/req) | TTFT 1324.7 ms | E2E 3.619s
8x: 289.2 tok/s (3.03x) | PP 2792.6 tok/s  (349.1/req) | TTFT 2667.7 ms | E2E 6.350s
```

### `gemma-4-26B-A4B-it-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           300.2        7.73  3411.1 tok/s   130.3 tok/s       1.286   896.1 tok/s    16.74 GB
PP4096/TG128                           971.7        8.19  4215.1 tok/s   123.1 tok/s       2.017  2094.1 tok/s    17.08 GB
PP8192/TG128                          1977.9       10.31  4141.7 tok/s    97.8 tok/s       3.309  2514.1 tok/s    17.30 GB
PP16384/TG128                         4170.6        9.99  3928.5 tok/s   100.9 tok/s       5.465  3021.5 tok/s    17.69 GB
PP32768/TG128                         9326.9       14.88  3513.3 tok/s    67.7 tok/s      11.267  2919.6 tok/s    18.51 GB
PP65536/TG128                        23338.0       15.88  2808.1 tok/s    63.5 tok/s      25.447  2580.4 tok/s    20.16 GB
PP131072/TG128                       68618.0       21.83  1910.2 tok/s    46.2 tok/s      71.609  1832.2 tok/s    23.59 GB

Continuous Batching (PP1024 / TG128):
1x: 130.3 tok/s (1.00x) | PP 3411.1 tok/s (3411.1/req) | TTFT  300.2 ms | E2E 1.286s
2x: 162.4 tok/s (1.25x) | PP 3780.6 tok/s (1890.3/req) | TTFT  534.1 ms | E2E 2.099s
4x: 239.1 tok/s (1.83x) | PP 3729.7 tok/s  (932.4/req) | TTFT 1030.2 ms | E2E 3.197s
8x: 315.3 tok/s (2.42x) | PP 3512.3 tok/s  (439.0/req) | TTFT 2083.1 ms | E2E 5.466s
```

### `gpt-oss-120b-MXFP4-Q8`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           546.8       10.78  1872.8 tok/s    93.5 tok/s       1.919   600.5 tok/s    59.50 GB
PP4096/TG128                          1812.5       10.96  2259.8 tok/s    92.0 tok/s       3.208  1316.9 tok/s    59.59 GB
PP8192/TG128                          3674.7       11.48  2229.3 tok/s    87.8 tok/s       5.136  1619.9 tok/s    59.73 GB
PP16384/TG128                         7671.5       12.28  2135.7 tok/s    82.1 tok/s       9.236  1787.8 tok/s    60.01 GB
PP32768/TG128                        16553.2       14.10  1979.6 tok/s    71.5 tok/s      18.351  1792.6 tok/s    60.55 GB
PP65536/TG128                        38790.5       17.80  1689.5 tok/s    56.6 tok/s      41.065  1599.0 tok/s    61.68 GB
PP131072/TG128                      100901.4       24.07  1299.0 tok/s    41.9 tok/s     103.995  1261.6 tok/s    63.88 GB

Continuous Batching (PP1024 / TG128):
1x:  93.5 tok/s (1.00x) | PP 1872.8 tok/s (1872.8/req) | TTFT  546.8 ms | E2E 1.919s
2x: 134.4 tok/s (1.44x) | PP 1931.7 tok/s  (965.9/req) | TTFT 1051.4 ms | E2E 2.943s
4x: 173.6 tok/s (1.86x) | PP 1912.4 tok/s  (478.1/req) | TTFT 2073.9 ms | E2E 5.033s
8x: 206.3 tok/s (2.21x) | PP 1862.2 tok/s  (232.8/req) | TTFT 4149.1 ms | E2E 9.187s
```

### `Ornith-1.5-122B-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           639.3       13.71  1601.7 tok/s    73.5 tok/s       2.385   483.1 tok/s    73.18 GB
PP4096/TG128                          1875.8       13.35  2183.6 tok/s    75.5 tok/s       3.576  1181.3 tok/s    74.04 GB
PP8192/TG128                          3818.0       16.45  2145.6 tok/s    61.3 tok/s       5.913  1407.0 tok/s    74.15 GB
PP16384/TG128                         8170.7       14.86  2005.2 tok/s    67.8 tok/s      10.071  1639.6 tok/s    74.37 GB
PP32768/TG128                        18885.4       15.47  1735.1 tok/s    65.1 tok/s      20.873  1576.0 tok/s    74.80 GB
PP65536/TG128                        48164.6       19.70  1360.7 tok/s    51.2 tok/s      50.710  1294.9 tok/s    75.68 GB
PP131072/TG128                      138771.0       31.67   944.5 tok/s    31.8 tok/s     142.952   917.8 tok/s    79.41 GB

Continuous Batching (PP1024 / TG128):
1x:  73.5 tok/s (1.00x) | PP 1601.7 tok/s (1601.7/req) | TTFT  639.3 ms | E2E  2.385s
2x:  95.4 tok/s (1.30x) | PP 1556.5 tok/s  (778.3/req) | TTFT 1286.9 ms | E2E  3.969s
4x: 114.3 tok/s (1.56x) | PP 1580.3 tok/s  (395.1/req) | TTFT 2484.2 ms | E2E  6.984s
8x: 139.6 tok/s (1.90x) | PP 1505.8 tok/s  (188.2/req) | TTFT 5019.1 ms | E2E 12.519s
```

### `Qwen3.8-27B-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                          1165.4       13.34   878.7 tok/s    75.6 tok/s       2.870   401.5 tok/s    18.17 GB
PP4096/TG128                          4125.9       15.30   992.7 tok/s    65.9 tok/s       6.078   694.9 tok/s    19.20 GB
PP8192/TG128                          8250.8       22.70   992.9 tok/s    44.4 tok/s      11.147   746.4 tok/s    19.51 GB
PP16384/TG128                        17066.9       13.28   960.0 tok/s    75.9 tok/s      18.777   879.4 tok/s    20.11 GB
PP32768/TG128                        36459.0       20.01   898.8 tok/s    50.4 tok/s      39.037   842.7 tok/s    21.27 GB
PP65536/TG128                        83747.3       20.90   782.5 tok/s    48.2 tok/s      86.478   759.3 tok/s    23.64 GB
PP131072/TG128                      211249.3       22.57   620.5 tok/s    44.6 tok/s     214.254   612.4 tok/s    28.37 GB

Continuous Batching (PP1024 / TG128):
1x:  75.6 tok/s (1.00x) | PP 878.7 tok/s (878.7/req) | TTFT 1165.4 ms | E2E  2.870s
2x:  86.2 tok/s (1.14x) | PP 868.5 tok/s (434.3/req) | TTFT 2317.3 ms | E2E  5.293s
4x: 121.9 tok/s (1.61x) | PP 882.6 tok/s (220.7/req) | TTFT 4493.5 ms | E2E  8.759s
8x: 164.4 tok/s (2.17x) | PP 861.9 tok/s (107.7/req) | TTFT 8975.0 ms | E2E 15.516s
```

### `gemma-4-31B-it-oQ4e-mtp`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                          1550.0       23.09   660.6 tok/s    43.6 tok/s       4.489   256.6 tok/s    21.06 GB
PP4096/TG128                          5595.6       21.43   732.0 tok/s    47.0 tok/s       8.340   506.5 tok/s    21.80 GB
PP8192/TG128                         11408.8       29.08   718.0 tok/s    34.7 tok/s      15.139   549.6 tok/s    22.32 GB
PP16384/TG128                        23866.5       31.77   686.5 tok/s    31.7 tok/s      27.970   590.4 tok/s    23.49 GB
PP32768/TG128                        52027.0       29.71   629.8 tok/s    33.9 tok/s      55.970   587.7 tok/s    25.81 GB
PP65536/TG128                       121945.2       56.98   537.4 tok/s    17.7 tok/s     129.507   507.0 tok/s    30.47 GB
PP131072/TG128                      315888.6       75.91   414.9 tok/s    13.3 tok/s     326.246   402.1 tok/s    39.78 GB

Continuous Batching (PP1024 / TG128):
1x: 43.6 tok/s (1.00x) | PP 660.6 tok/s (660.6/req) | TTFT  1550.0 ms | E2E  4.489s
2x: 46.5 tok/s (1.07x) | PP 682.9 tok/s (341.4/req) | TTFT  2976.1 ms | E2E  8.444s
4x: 72.6 tok/s (1.67x) | PP 676.2 tok/s (169.1/req) | TTFT  5856.9 ms | E2E 12.975s
8x: 98.1 tok/s (2.25x) | PP 650.4 tok/s  (81.3/req) | TTFT 11756.0 ms | E2E 22.669s
```

### `Inkling-2-Mini-oQ4e-mtp` *(oMLX v0.8.4 · TG 1024)*
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG1024                          495.9        10.6  2064.8 tok/s    94.8 tok/s      11.300   181.1 tok/s    18.2 GB
PP4096/TG1024                         1434.9         7.3  2854.5 tok/s   136.1 tok/s       9.000   570.8 tok/s    19.7 GB
PP8192/TG1024                         2743.9        10.8  2985.5 tok/s    93.0 tok/s      13.800   669.3 tok/s    19.8 GB
PP16384/TG1024                        5473.3         9.3  2993.4 tok/s   108.1 tok/s      15.000  1163.0 tok/s    20.1 GB
PP32768/TG1024                       11373.6         7.8  2881.1 tok/s   128.4 tok/s      19.400  1743.5 tok/s    20.6 GB
PP65536/TG1024                       23964.0         7.1  2734.8 tok/s   141.3 tok/s      31.300  2129.3 tok/s    21.6 GB
PP131072/TG1024                      56917.1        11.2  2302.9 tok/s    89.5 tok/s      68.500  1928.9 tok/s    23.7 GB

Continuous Batching (PP1024 / TG1024):
1x:  94.8 tok/s (1.00x) | PP 2064.8 tok/s (2064.8/req) | TTFT  495.9 ms | E2E 11.300s
2x: 136.8 tok/s (1.44x) | PP 2174.4 tok/s (1087.2/req) | TTFT  920.4 ms | E2E 15.900s
4x: 157.5 tok/s (1.66x) | PP 2168.7 tok/s ( 542.2/req) | TTFT 1747.9 ms | E2E 27.800s
8x: 221.9 tok/s (2.34x) | PP 2062.7 tok/s ( 257.8/req) | TTFT 3473.8 ms | E2E 40.700s
```

### `GLM-4.7-Flash-4bit`
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG128                           636.1       10.72  1609.8 tok/s    94.0 tok/s       1.999   576.3 tok/s    16.42 GB
PP4096/TG128                          1785.5       12.90  2294.1 tok/s    78.2 tok/s       3.426  1233.1 tok/s    17.59 GB
PP8192/TG128                          3447.5       13.69  2376.2 tok/s    73.6 tok/s       5.189  1603.4 tok/s    19.13 GB
PP16384/TG128                        11704.6       17.31  1399.8 tok/s    58.2 tok/s      13.906  1187.4 tok/s    20.94 GB
PP32768/TG128                        37562.7       17.56   872.4 tok/s    57.4 tok/s      39.796   826.6 tok/s    25.89 GB
PP65536/TG128                       144041.1       26.19   455.0 tok/s    38.5 tok/s     147.371   445.6 tok/s    35.88 GB
PP131072/TG128                      559081.9       46.11   234.4 tok/s    21.9 tok/s     564.941   232.2 tok/s    55.87 GB

Continuous Batching (PP1024 / TG128):
1x:  94.0 tok/s (1.00x) | PP 1609.8 tok/s (1609.8/req) | TTFT  636.1 ms | E2E 1.999s
2x: 117.6 tok/s (1.25x) | PP 3080.2 tok/s (1540.1/req) | TTFT  648.6 ms | E2E 2.816s
4x: 162.4 tok/s (1.73x) | PP 3232.2 tok/s  (808.0/req) | TTFT 1193.6 ms | E2E 4.358s
8x: 216.5 tok/s (2.30x) | PP 2351.6 tok/s  (293.9/req) | TTFT 2603.2 ms | E2E 8.046s
```

### `NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-4bit` *(TG 1024, 28.11.2026)*
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG1024                          859.5       16.52  1191.4 tok/s    60.6 tok/s      17.763   115.3 tok/s    45.49 GB
PP4096/TG1024                         2935.1       16.40  1395.5 tok/s    61.0 tok/s      19.720   259.6 tok/s    48.36 GB
PP8192/TG1024                         5806.4       16.30  1410.8 tok/s    61.4 tok/s      22.493   409.7 tok/s    48.44 GB
PP16384/TG1024                       11699.9       16.56  1400.4 tok/s    60.5 tok/s      28.651   607.6 tok/s    48.50 GB
PP32768/TG1024                       24234.0       17.20  1352.2 tok/s    58.2 tok/s      41.859   807.3 tok/s    48.63 GB
PP65536/TG1024                       51537.1       18.48  1271.6 tok/s    54.2 tok/s      70.488   944.3 tok/s    48.88 GB
PP131072/TG1024                     118336.2       22.68  1107.6 tok/s    44.1 tok/s     141.643   932.6 tok/s    49.38 GB

Continuous Batching (PP1024 / TG128):
1x:  60.6 tok/s (1.00x) | PP 1191.4 tok/s (1191.4/req) | TTFT  859.5 ms | E2E 17.763s
2x: 101.7 tok/s (1.68x) | PP 1162.5 tok/s  (581.3/req) | TTFT 1750.3 ms | E2E 21.860s
4x: 161.5 tok/s (2.67x) | PP 1212.2 tok/s  (303.1/req) | TTFT 3292.3 ms | E2E 28.675s
8x: 230.6 tok/s (3.81x) | PP 1191.6 tok/s  (148.9/req) | TTFT 6559.6 ms | E2E 42.236s
```

### `Groot-19B-A3B-261023-oQ4e-fp16-mtp` *(TG 1024, 28.11.2026)*
```text
Test                                TTFT(ms)    TPOT(ms)        PP TPS        TG TPS      E2E(s)    Throughput    Peak MLX
PP1024/TG1024                          291.5        5.15  3512.7 tok/s   194.4 tok/s       5.561   368.3 tok/s    13.48 GB
PP4096/TG1024                          674.0        3.44  6077.1 tok/s   291.2 tok/s       4.195  1220.5 tok/s    14.07 GB
PP8192/TG1024                         1507.6        2.65  5433.7 tok/s   377.3 tok/s       4.226  2181.0 tok/s    14.17 GB
PP16384/TG1024                        2908.9        6.27  5632.4 tok/s   159.6 tok/s       9.332  1865.3 tok/s    14.36 GB
PP32768/TG1024                        7065.9        4.50  4637.5 tok/s   222.6 tok/s      11.677  2893.9 tok/s    14.73 GB
PP65536/TG1024                       19596.5        4.40  3344.3 tok/s   227.6 tok/s      24.122  2759.4 tok/s    15.48 GB
PP131072/TG1024                      61569.8        9.34  2128.8 tok/s   107.2 tok/s      71.172  1856.0 tok/s    16.97 GB

Continuous Batching (PP1024 / TG128):
1x: 194.4 tok/s (1.00x) | PP 3512.7 tok/s (3512.7/req) | TTFT  291.5 ms | E2E  5.561s
2x: 245.7 tok/s (1.26x) | PP 2804.4 tok/s (1402.2/req) | TTFT  581.5 ms | E2E  9.054s
4x: 337.6 tok/s (1.74x) | PP 4619.7 tok/s (1154.9/req) | TTFT  829.1 ms | E2E 12.989s
8x: 374.8 tok/s (1.93x) | PP 4239.4 tok/s  (529.9/req) | TTFT 1687.4 ms | E2E 23.696s
```
