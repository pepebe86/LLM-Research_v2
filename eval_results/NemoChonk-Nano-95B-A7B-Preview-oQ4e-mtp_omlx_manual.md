# NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (Mistral 5 Nano) — oMLX Messwerte (2026-12-19/20)

Engine: Auto · Context: Code (Mixed) · `oMLX >= v0.8.6` · Mac Studio M5 Max (40c GPU, 128 GB)

> **Always-Think-Hinweis (`chat_template.jinja`):** Das Modell-Template mappt `enable_thinking: false`, `reasoning_effort: "none"` und `"minimal"` hart auf **`reasoning_effort: "low"`**. Default ist **`"high"`**. Ein echtes `No-Think` existiert regulär nicht.

---

## 1. Speed (`TG1024`, `Code (Mixed)`)

### Lauf 2 (warm, Steady-State — Primärreferenz)

| Test | TTFT (ms) | TPOT (ms) | PP TPS | TG TPS | E2E (s) | Throughput | Peak MLX |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PP1024/TG1024 | 412.3 | 6.06 | 2483.8 | 165.1 | 6.614 | 309.7 | 56.51 GB |
| PP4096/TG1024 | 1191.2 | 6.69 | 3438.5 | 149.7 | 8.033 | 637.4 | 57.80 GB |
| PP8192/TG1024 | 2379.1 | 10.58 | 3443.3 | 94.6 | 13.201 | 698.1 | 57.81 GB |
| PP16384/TG1024 | 4741.3 | 10.42 | 3455.6 | 96.1 | 15.398 | 1130.5 | 57.82 GB |
| PP32768/TG1024 | 9622.5 | 11.38 | 3405.4 | 87.9 | 21.269 | 1588.8 | 57.97 GB |
| PP65536/TG1024 | 19530.2 | 8.58 | 3355.6 | 116.6 | 28.312 | 2350.9 | 58.36 GB |
| PP131072/TG1024 | 42928.6 | 14.57 | 3053.3 | 68.7 | 57.830 | 2284.2 | 59.15 GB |

**Continuous Batching (`PP1024 / TG128` Header laut oMLX):**

| Batch | TG TPS | Speedup | PP TPS | PP TPS/req | TTFT (ms) | E2E (s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1x | 165.1 | 1.00x | 2483.8 | 2483.8 | 412.3 | 6.614 |
| 2x | 108.8 | 0.66x | 2442.9 | 1221.5 | 827.5 | 19.641 |
| 4x | 178.1 | 1.08x | 2504.9 | 626.2 | 1562.4 | 24.574 |
| 8x | 268.5 | 1.63x | 2549.5 | 318.7 | 2973.7 | 33.593 |

### Lauf 1 (kalt, nach Modell-Load)

| Test | TTFT (ms) | TPOT (ms) | PP TPS | TG TPS | E2E (s) | Throughput | Peak MLX |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PP1024/TG1024 | 513.9 | 14.34 | 1992.8 | 69.8 | 15.187 | 134.8 | 56.51 GB |
| PP4096/TG1024 | 1610.2 | 9.09 | 2543.7 | 110.1 | 10.915 | 469.1 | 57.80 GB |
| PP8192/TG1024 | 3202.1 | 13.62 | 2558.4 | 73.5 | 17.133 | 537.9 | 57.81 GB |
| PP16384/TG1024 | 6446.1 | 15.61 | 2541.7 | 64.1 | 22.414 | 776.7 | 57.82 GB |
| PP32768/TG1024 | 12386.2 | 12.80 | 2645.5 | 78.2 | 25.480 | 1326.2 | 57.97 GB |
| PP65536/TG1024 | 20926.2 | 6.47 | 3131.8 | 154.8 | 27.544 | 2416.5 | 58.36 GB |
| PP131072/TG1024 | 43749.9 | 16.32 | 2995.9 | 61.3 | 60.448 | 2185.3 | 59.15 GB |

**Continuous Batching (`PP1024 / TG128` Header laut oMLX):**

| Batch | TG TPS | Speedup | PP TPS | PP TPS/req | TTFT (ms) | E2E (s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1x | 69.8 | 1.00x | 1992.8 | 1992.8 | 513.9 | 15.187 |
| 2x | 112.4 | 1.61x | 2380.0 | 1190.0 | 849.7 | 19.061 |
| 4x | 175.2 | 2.51x | 2587.7 | 646.9 | 1512.9 | 24.911 |
| 8x | 264.6 | 3.79x | 2527.0 | 315.9 | 2999.7 | 34.063 |

*(Hinweis: KV-Zuwachs `1k → 128k` = **`+2.64 GB`**.)*

---

## 2. Intelligence (oMLX 8/8 — alle 3 Durchläufe)

### Lauf 2: `reasoning_effort = high` (`MaxTok = 32768`, 2026-12-19)

| Benchmark | Accuracy | Correct/Total | Time (s) | Think | MaxTok | Cutoffs / Finished |
| :--- | :---: | :---: | ---: | :---: | ---: | :--- |
| MMLU_PRO | 87.3% | 262/300 | 1519.8 | Yes | 32768 | 2/300 (1 ok) · Finished **87.6%** (n=298) |
| ARC_CHALLENGE | 98.5% | 197/200 | 140.0 | Yes | 32768 | 0 |
| WINOGRANDE | 83.0% | 166/200 | 520.1 | Yes | 32768 | 0 |
| GSM8K | 94.0% | 94/100 | 352.7 | Yes | 32768 | 0 |
| HUMANEVAL | 95.7% | 157/164 | 1172.2 | Yes | 32768 | 2/164 (0 ok) · Finished **96.9%** (n=162) |
| MBPP | 96.5% | 193/200 | 2054.1 | Yes | 32768 | 5/200 (1 ok) · Finished **98.5%** (n=195) |
| LIVECODEBENCH | 86.0% | 172/200 | 7013.1 | Yes | 32768 | 20/200 (0 ok) · Finished **95.6%** (n=180) |
| SAFETYBENCH | 85.0% | 170/200 | 408.6 | Yes | 32768 | 1/200 (1 ok) · Finished **84.9%** (n=199) |
| **Ø 8 / Gesamt** | **90.75%** | — | **13180.6 (219.7 min)** | — | — | — |

### Lauf 3: `reasoning_effort = low` (`enable_thinking: false` → `low`, `MaxTok 2k/8k/16k`, 2026-12-20)

| Benchmark | Accuracy | Correct/Total | Time (s) | Think (oMLX) | MaxTok | Cutoffs / Finished |
| :--- | :---: | :---: | ---: | :---: | ---: | :--- |
| MMLU_PRO | 86.3% | 259/300 | 953.7 | Yes | 8192 | 5/300 (1 ok) · Finished **87.5%** (n=295) |
| ARC_CHALLENGE | 98.5% | 197/200 | 119.0 | Yes | 8192 | 0 |
| WINOGRANDE | 84.0% | 168/200 | 270.8 | Yes | 8192 | 1/200 (0 ok) · Finished **84.4%** (n=199) |
| GSM8K | 96.0% | 96/100 | 280.2 | Yes | 8192 | 1/100 (1 ok) · Finished **96.0%** (n=99) |
| HUMANEVAL | 95.1% | 156/164 | 316.1 | No | 2048 | 4/164 (0 ok) · Finished **97.5%** (n=160) |
| MBPP | 91.0% | 182/200 | 368.3 | No | 2048 | 12/200 (1 ok) · Finished **96.3%** (n=188) |
| LIVECODEBENCH | 86.5% | 173/200 | 2234.3 | No | 16384 | 11/200 (0 ok) · Finished **91.5%** (n=189) |
| SAFETYBENCH | 85.0% | 170/200 | 252.9 | Yes | 8192 | 0 |
| **Ø 8 / Gesamt** | **90.30%** | — | **4795.3 (79.9 min)** | — | — | **2.75x schneller als `high`** |

*(Hinweis: Der Drop in `MBPP` auf 91.0% korreliert direkt mit `MaxTok = 2048` — 12/200 Cutoffs, Finished weiterhin 96.3%.)*

### Lauf 1: gemischt gestartet (`no-think` Flag im UI, Coding `Think: No`, `MaxTok = 32768`, 2026-12-19)

| Benchmark | Accuracy | Correct/Total | Time (s) | Think (oMLX) | MaxTok | Cutoffs / Finished |
| :--- | :---: | :---: | ---: | :---: | ---: | :--- |
| MMLU_PRO | 85.3% | 256/300 | 1523.5 | Yes | 32768 | 2/300 (0 ok) · Finished **85.9%** (n=298) |
| ARC_CHALLENGE | 98.5% | 197/200 | 138.7 | Yes | 32768 | 0 |
| WINOGRANDE | 84.5% | 169/200 | 324.8 | Yes | 32768 | 0 |
| GSM8K | 96.0% | 96/100 | 294.2 | Yes | 32768 | 0 |
| HUMANEVAL | 95.1% | 156/164 | 829.8 | No | 32768 | 1/164 (0 ok) · Finished **95.7%** (n=163) |
| MBPP | 94.5% | 189/200 | 1541.4 | No | 32768 | 6/200 (0 ok) · Finished **97.4%** (n=194) |
| LIVECODEBENCH | 87.0% | 174/200 | 3121.9 | No | 32768 | 9/200 (0 ok) · Finished **91.1%** (n=191) |
| SAFETYBENCH | 85.0% | 170/200 | 199.1 | Yes | 32768 | 0 |
| **Ø 8 / Gesamt** | **90.74%** | — | **7973.4 (132.9 min)** | — | — | — |
