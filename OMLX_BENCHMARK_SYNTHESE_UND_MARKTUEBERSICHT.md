# oMLX Benchmark-Synthese, MLX-Marktübersicht & Tooling (Stand: 18.11.2026)

Dieses Dokument konsolidiert alle empirischen `omlx.ai`-Benchmarks (Intelligence & M5-Max-Performance), Hugging-Face-API-Checks (`mlx-community`, `Jundot`, `lmstudio-community`, `unsloth`), `oMLX v0.8.0rc1`-Neuerungen, Spezialmodelle sowie externe Video-/Release-Quellen für den Betrieb auf dem **Apple Mac Studio M5 Max (40c GPU, 128 GB Unified Memory)**.

> **Ergänzung (Stand 22.11.2026):** Eigene lokale `TG128`-, `Continuous Batching`- (`1x–8x`) und `LiveCodeBench`-Messungen für alle 11 Modelle liegen konsolidiert in [LOKALE_OMLX_BENCHMARKS.md](./LOKALE_OMLX_BENCHMARKS.md).

---

## 1. Empirisches `omlx.ai` Intelligence- & Performance-Ranking (11 Modelle)

Alle Intelligence-Werte stammen direkt aus `omlx.ai` (`4bit` / `Jundot/oQ4e-mtp`), bevorzugt auf großen/vollständigen Samples (`n ≥ 300` bzw. Full-Set; `n=100`-Spitzen ergänzend). Performance-Werte beziehen sich auf **M5 Max (40c) · 128 GB**.

| Rang | Modell (`4-Bit` / `oQ4e-mtp`) | `LiveCodeBench` | `HumanEval` | `GSM8K` | `MMLU-Pro` | `MMLU` | M5 Max @ 32k *(PP / TG)* | Peak Footprint *(32k–195k)* | Vision / MTP | Rolle für M5 Max |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **`Qwen3.6-35B-A3B-oQ4e-mtp`** | **81,0 %** (`n=500`)<br>**85,0 %** (`n=200`) · 88,0 % (`n=100`) | **98,0 %** (`n=100`) | **97,0 %** (`n=100`) | **80,4 %** (`n=1.000`)<br>82,7 % (`n=300`) | **91,0 %** (`n=1.000`)<br>95,0 % (`n=100`) | **4.092 / 277,0** *(`v0.8.0rc1`)* | **~23–28,7 GB** | ✅ / ✅ | **Gesamtsieger (Slot 1):** Schnellster Allrounder + Vision + Raum für Worker |
| **2** | **`Qwen3.8-27B-oQ4e-mtp`** | 70,4 % (`n=500`) · 81,3 % (`n=300`)<br>**91,0 %** (`n=100`) | **99,0 %** (`n=100`) | **98,3 %** (`n=300`) | **86,5 %** (`n=200`) | **95,0 %** (`n=100`) | 1.112 / **150,8** | ~18–25 GB | ✅ / ✅ | **Logik- & Allround-Referenz:** Stärkstes Breitenwissen & verlässlicher Bugfix-Anker |
| **3** | **`Qwen3.8-Flash-Next-oQ4e-mtp`** | **92,0 %** (`n=200`)<br>96,0 % (`n=100`, 64K) | **99,0 %** (`n=100`) | **97,7 %** (`n=1.319`) | **88,3 %** (`n=300`) | **95,0 %** (`n=200`) | **3.329 / 88,7** *(`v0.7.3rc1`, TQ8)* | ~80–86,4 GB *(Sys: 108,1 GB)* | ✅ / ✅ | **Einzelmodell-Spitze (>32k):** Roh-Intelligenz-König, belegt RAM allein |
| **4** | **`Qwen3-Coder-Next-MLX-4bit`** | **75,8 %** (`n=1.054`)<br>77,3 % (`n=300`) | 93,0 % (`n=100`) | 93,9 % (`n=1.319`) | **55,8 %** (`n=1.000`) | 83,3 % (`n=1.000`) | **4.073 / 131,3** | ~48–54 GB | ❌ / ❌ | **Bester Parallel-Worker (Slot 2):** Non-Thinking Atomic/Batch-Executor |
| **5** | **`gemma-4-26B-A4B-it-oQ4e-mtp`** | **91,2 %** (`n=500`)<br>**91,7 %** (`n=300`) | **98,2 %** (`n=164`) | 95,5 % (`n=1.319`) | 69,1 % (`n=1.000`) | 83,2 % (`n=1.000`) | ~141 TG *(Ref.)* | ~16–19 GB | ✅ / ✅ | **Herausforderer / Wildcard:** Überragend in LCB, Tool-Calling/DE noch offen (`TC-02`/`TC-07`) |
| **6** | **`gemma-4-31B-it-oQ4e-mtp`** | 88–94 % (`n=100`) | **97,6 %** (`n=164`) | **97,2 %** (`n=500`) | **86,7 %** (`n=300`) | 87,1 % (`n=1.000`) | ~951 / **78–80** | ~20–24 GB | ✅ / ✅ | **Wissens-/Doku-Dense:** Schließt `MMLU-Pro`-Lücke von `26B`, aber ~3,5× langsamer als `35B-A3B` |
| **7** | **`Ornith-1.5-122B-oQ4e-mtp`** | 84–85 % (`n=100`) | 96,3–97,0 % (`n=164`) | **96,9 %** (`n=1.319`) | **78,4 %** (`n=12.032`) | **89,6 %** (`n=1.000`) | 1.808 / **111,2** *(ab 64k: 46,6)* | ~72–82,7 GB | ⚠️ / ✅ | **120B bis 32k:** Schnell bis 32k, bricht ab 64k stark ein |
| **8** | **`gpt-oss-120b-MXFP4-Q8`** | 76,3 % (`n=300` Sonnet) · 90 % (`n=100`) | 95,1–95,7 % (`n=164`) | 96,5 % (`n=200`) | **80,3 %** (`n=300`) | 87,4 % (`n=1.000`) | 1.880 / **70,7** *(bis 118)* | ~60–68,7 GB | ❌ / ❌ | **Mathe/Logik-Schwergewicht:** Sparsam im RAM, aber kein Vision, kein MTP, Over-Refusal |
| **9** | **`gpt-oss-20b-MXFP4-Q8`** | **65,0 %** (`n=300`) · 87 % (`n=100`) | 95,1 % (`n=164`) | **98,0 %** (`n=100`) | 72,2 % (`n=12.032`) | 84,3 % (`n=1.000`) | ~145 TG *(Ref.)* | ~13,5 GB | ❌ / ❌ | **Leichter Logik-Subagent:** Stark in GSM8K/MMLU-Pro, fällt in LCB `n=300` ab |
| **10** | **`Ornith-1.5-35B-A3B-oQ4e-mtp`** | **73,4 %** (`n=1.054`) | 96,3 % (`n=164`) | 97,5 % (`n=200`) | 72,9 % (`n=2.000`) | 87,9 % (`n=1.000`) | 6.110 / **198–232** | ~21–25 GB | ❌ / ✅ | **Ersetzt durch `35B-A3B`:** Schwächer in MMLU/LCB + schlechteres Skill-Routing |
| **11** | **`Qwen3.8-9B-oQ4e-mtp`** | **33–35 %** (`n=100`) *(Heretic: 49 %)* | 82–88 % (`n=100`) | 94,0 % (`n=100`) | 57,0 % (`n=100`) | 77,0 % (`n=100`) | 3.680 / **152** | ~5,4–8 GB | ✅ / ✅ | **Nur Vision-/OCR- & Triage-Sidecar:** Für echtes Coding zu schwach |

---

## 2. Zentrale Benchmark- & Quantisierungs-Erkenntnisse

### 2.1 Quantisierungs-Rezept schlägt Bit-Breite (`Jundot/oQ4e-mtp` vs. `oQ5e`/`oQ6e`/`oQ8e` vs. naives `4bit`)
1. **`oQ4e-mtp` hält 6/8-Bit-Intelligenz ohne Verlust:**
   * **`Qwen3.8-27B`:** `oQ4e-mtp` (`n=500`: **70,4 %**) == `oQ6e-mtp` (`n=500`: **70,4 %**) $\approx$ `oQ8e-mtp` (`n=1.054`: **69,1 %**). Dagegen stürzt naives `mlx-community/Qwen3.8-27B-4bit` (`n=500`: **55,4 %**) bzw. `mxfp4` (`n=500`: **51,6 %**) deutlich ab.
   * **`Qwen3.6-35B-A3B`:** `oQ4e-mtp` (`n=500`: **81,0 %**) $\approx$ `oQ5e-mtp` (`n=300`: **81,3 %**) $\approx$ `oQ6e-mtp` (`n=100`: **76–82 %**); naives `mlx-community-4bit` fällt auf **51,6 %** (`n=500`).
2. **Strikte Quant-Warnung bei `Qwen3-Coder-Next`:**
   * `lmstudio-community/Qwen3-Coder-Next-MLX-4bit` und `mlx-community/Qwen3-Coder-Next-4bit` halten **75,8 %** (`n=1.054`) bzw. **77,3 %** (`n=300`).
   * `mxfp4-mlx` (**29,0 %**), `REAP` (**44,0 %**) und `REAM` (**45,0 %**) versagen im `LiveCodeBench` massiv und dürfen nicht genutzt werden.
3. **Warum `Qwen3-Coder-Next` nur als Atomic Worker arbeiten darf:**
   * Bei `MMLU-Pro` liegt `Coder Next` bei **55,8 %** (`n=1.000`), während `35B-A3B` (**80,4 %**) und `27B` (**86,5 %**) 25–30 Punkte höher liegen. Als Non-Thinking-Modell liefert es extrem konsistenten Code, braucht aber fertig zerlegte Subtasks vom Slot-1-Architekten.

### 2.2 Performance-Vergleiche auf M5 Max (40c · 128 GB)

#### A. `Qwen3.6-35B-A3B`: `oQ4e-mtp` (`v0.8.0rc1`) vs. `oQ5e-mtp` vs. `oQ6e-mtp`
| Kontext | `oQ4e-mtp` (`v0.8.0rc1`, ANE Prefill)<br>PP / TG / Peak Mem | `oQ5e-mtp` (`10-20`)<br>PP / TG | `oQ6e-mtp` (`11-05`)<br>PP / TG |
| :---: | :---: | :---: | :---: |
| **1k** | 3.560 / 143,4 / 21,4 GB | 2.959 / 151,6 | **3.721 / 200,4** |
| **4k** | 5.082 / **194,9** / 22,0 GB | 4.685 / 184,7 | **5.288** / 153,1 |
| **8k** | 5.016 / **223,7** / 22,1 GB | 4.902 / 84,1 | **5.047** / 99,4 |
| **16k** | **4.707 / 246,0** / 22,3 GB | 4.703 / 207,6 | 4.198 / 150,6 |
| **32k** | 4.092 / **277,0** / 22,7 GB | **4.271** / 260,4 | 3.323 / 214,1 |
| **64k** | 3.033 / **143,2** / 23,4 GB | **3.063–3.134** / 135,2–139,4 | 2.577 / 137,8 |
| **128k** | 1.978 / **106,7** / 24,9 GB | **2.072–2.097** / 91,0–100,2 | — |
| **195k** | **1.220 / 69,0 / 26,3 GB** *(Footprint: 28,65 GB, 8× Batch: 346,5)* | — | — |

#### B. Große MoEs bis 195k auf M5 Max (128 GB)
| Kontext | `Qwen3.8-Flash-Next-oQ4e-mtp`<br>*(v0.7.3rc1, TurboQuant 8-bit)* | `Ornith-1.5-122B-oQ4e-mtp`<br>*(v0.7.4.dev1, A8 Prefill)* | `gpt-oss-120b-MXFP4-Q8`<br>*(v0.7.3, ohne MTP)* | `Nemotron-3.5-Super-VL-120B-A12B`<br>*(v0.7.3, MLX-4bit)* |
| :---: | :---: | :---: | :---: | :---: |
| **32k** | **3.329** / 88,7 / 76,1 GB | 1.808 / **111,2** / 72,0 GB | 1.880 / 70,7 / **60,5 GB** | 1.012 / 50,6 / 73,1 GB |
| **64k** | **3.294 / 73,7** / 77,3 GB | 1.404 / 46,6 / 72,9 GB | 1.619 / 56,1 / **61,7 GB** | 959,1 / 48,2 / 73,4 GB |
| **128k** | **3.200 / 68,3** / 79,5 GB | 966,5 / 38,6 / 74,8 GB | 1.270 / 41,6 / **63,9 GB** | — |
| **195k** | **3.070 / 57,3** / 82,3 GB *(TTFT 65 s)* | 724,4 / 29,7 / 76,7 GB | 1.029 / 32,5 / **66,3 GB** *(TTFT 194 s)* | — |
| **Peak Footprint** | **86,41 GB** *(System Peak: 108,10 GB)* | 82,66 GB *(System Peak: 80,98 GB)* | **68,72 GB** *(System Peak: 94,21 GB)* | 75,30 GB *(System Peak: 105,59 GB)* |

* **Wichtigste Korrektur:** Mit `TurboQuant KV 8-bit` in `oMLX v0.7.3rc1+` läuft `Qwen3.8-Flash-Next-oQ4e-mtp` **ohne SSD-Offload** bis 195k im RAM (86,41 GB Peak Footprint) und schlägt ab 64k sowohl `Ornith 122B` als auch `gpt-oss-120b` und `Nemotron Super 120B` deutlich. Wegen `108,10 GB System Used Peak` ist es ein reines Einzelmodell für lange Codebases (>64k).
* **Gemma-4-Größen-Check:** `Gemma 4 31B` (`30,7B` Dense) ist das größte offizielle Gemma-Modell von Google (Reihe: `E2B`, `E4B`, `12B`, `26B-A4B`, `31B`).
* **`qwen4`-Benchmark-Check ([b6zcbcd7](https://omlx.ai/benchmarks/performance/b6zcbcd7)):** Der `qwen4`-Eintrag auf `omlx.ai` (`M4 Max`, `oMLXv0.6.3`, 108,28 GB Peak Footprint, 348,9 PP / 32,4 TG @ 64k) ist **kein offizielles `Qwen4`-Release** (existiert auf Hugging Face weiterhin nicht), sondern ein lokal umbenannter Alias für **`Qwen3.8-Flash-Next`** (`qwen4_exp`) auf einer alten `oMLX`-Version ohne TurboQuant/Engram-Optimierung.

---

## 3. `oMLX v0.8.0rc1` Neuerungen (Quelle: [GitHub Release v0.8.0rc1](https://github.com/jundot/omlx/releases/tag/v0.8.0rc1))

* **Parallele Qwen3.5–3.8 Requests (+30 %):** Zwei lange gleichzeitige Qwen-Anfragen decodieren bis zu 30 % schneller (#5090).
* **ANE Hybrid Prefill (`qwen35_ane_prefill_enabled`):** Verteilt Prefill auf GPU + Dual-ANE + CPU (bringt `Qwen3.6-35B-A3B-oQ4e-mtp` auf 277 tok/s @ 32k).
* **Affine4 / Affine8 KV-Kompression (+58 %):** Bis zu 58 % schnellerer Decode bei langem Kontext (#5095; Greedy-Outputs nicht 1:1 identisch zu `0.7.3`).
* **Concurrent Request Priority (`Balanced` Default):** Neue kurze Anfragen während eines langen Prefills starten nach dem laufenden Chunk (**4,4 s statt 13,4 s TTFT**), laufende Streams bleiben bei ≥10 tok/s (#5160, #5164). Dashboard hat pro Request einen Stop-Button ohne Modell-Unload (#5156).
* **Agenten-/API-Fixes:** `reasoning_effort: "none"` / `"off"` deaktiviert Thinking vollständig (#5151); präziseres Tool-Call-Parsing (#4433, #5161) & Fehlercodes (#5139); Grammar-Cache auf 1 GiB gedeckelt (#4321); Entladen eines Modells beeinflusst das Metal-Wired-Limit anderer Modelle nicht mehr (#5165); INT8 Activation Prefill ist jetzt Opt-in (#5108, #5155); GPU Keep-Warm default 5 Min. (#5085).
* **Prefill Accelerator & Attention-Sinks:** Verteilter Prefill über NVIDIA-PC (`jundot/omlx-cuda-helper`, Linux) oder zweiten Mac (#5065, #5163); ~4× schnellerer Prefill bei Modellen mit Attention Sinks (`gpt-oss`, #5088).

---

## 4. Erweiterter MLX-Marktüberblick (Hugging Face Stand 16.–18.11.2026, ≤ 112 GB RAM)

Alphabetisch sortierte Auswahl aktueller MLX-Ports (neben der Kern-Shortlist):

| Modell (A–Z) | Verifizierte MLX-Repos | Größe (Storage) | Architektur & Specs (`config.json`) | MTP / Vision | Einordnung für M5 Max (128 GB) |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **`Arete-27B`** | `mlx-community/Arete-27B-OptiQ-4bit` | 18,97 GB | `qwen3_5` (27B Dense, Tool-Use) | ⚠️ / ✅ | Nous-Research-27B-Variante |
| **`Bonsai-27B` / `Ternary-Bonsai-2`** | `prism-ml/Bonsai-27B-mlx-1bit` / `2bit` | ~4–8 GB | 27B Ternary MLX | ❌ / ❌ | Extrem komprimiert (Experiment) |
| **`clef` / `clef-flash`** | `Jundot/clef-oQ4e`, `clef-flash-oQ4e` | 16,27 / 6,14 GB | `qwen3_5` (Cloudflare) | ❌ / ✅ | Kompakte Vision-Modelle |
| **`DeepSeek-V4-Flash` / `V4.1-Flash`** *(≤3-Bit)* | `Jundot/...-oQ2.5e-mtp`..`oQ3e-mtp` | ~85–108 GB | 284B+ MoE (`oQ4e` >150 GB!) | ✅ / ✅ | Nur stark komprimiert auf 128 GB |
| **`Devstral-Small-2-24B-2512`** | `mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit` | 41,33 GB *(inkl. Vision)* | `mistral3` (24B Dense, Coding) | ❌ / ✅ | Sauberes JSON, aber langsamer als MoE |
| **`Flint-40B-A2.5B`** | `dima6312/Flint-40B-A2.5B-abliterated-MLX-4bit` | 42,05 GB | `flint` (40B MoE, 2,5B aktiv) | ❌ / ❌ | Terminal-/Cybersec-Fokus |
| **`GLM-4.5-Air`** | `mlx-community/GLM-4.5-Air-4bit` | 56,03 GB | `glm4_moe` (128 Exp., Top-8, 131k) | ✅ / ❌ | Durch `GLM-4.7-Flash` überholt |
| **`GLM-4.7-Flash`** | `lmstudio-community/GLM-4.7-Flash-MLX-6bit` / `8bit` | 45,37 GB (`6bit`) | `glm4_moe_lite` (64 Exp., Top-4, 202k) | ✅ / ❌ | Solider MoE, konkurriert mit `Coder Next` |
| **`Granite-4.2-30B`** | `lmstudio-community/granite-4.2-30b-MLX-4..8bit` | 15,34 GB (`4bit`) | `granite` (30B Dense, 131k, 12 Spr. inkl. DE) | ❌ / ❌ | 75,8 % LCB v6, aber ~25–35 tok/s zu träge |
| **`Groot-19B-A3B`** | `mlx-community/Groot-19B-A3B-OptiQ-4bit`, `oQ6e-fp16-mtp` | 12,57 / 16,36 GB | `qwen3_5_moe` (19B/3B, 128 Exp., 262k, `kv=2`) | ✅ / ✅ | Bestes Ultra-Leicht-MoE (Sidecar) |
| **`LFM2.5-24B-A2B`** | `LiquidAI/LFM2.5-24B-A2B-MLX-4bit` | 12,65 GB | `lfm2_moe` (24B/2B aktiv, Edge, DE) | ❌ / ❌ | Sehr schnell, geringes Coding-Gewicht |
| **`Llama-3.3-Nemotron-Super-49B-v1`** | `mlx-community/Llama-3_3-Nemotron-Super-49B-v1-mlx-4bit` | 26,14 GB | `nemotron-nas` (`DeciLM`, `custom_code`) | ❌ / ❌ | ~20–25 tok/s, veraltet |
| **`Muse-Glimmer-30B`** | `RadixArk/Muse-Glimmer-q4-MLX`, `mlx-community/...-4bit` | 14,62 GB (`q4`) | `muse_glimmer` (30B Dense, 2B ViT, 131k, `kv=2`) | ❌ / ✅ | Starkes Tool-Error-Recovery, ~25–32 tok/s |
| **`NVIDIA-Nemotron-3.5-Bolt-74B-A9B`** | `Duckets/...-MLX-4bit`, `rapid-mlx/...-4bit`, `divinetribe/...-8bit` | 40,2 / 75,4 GB | `nemotron_h_puzzle` (74B/9B, Mamba-MoE, 262k) | ❌ / ⚠️ | `custom_code`-Risiko, schwächer im Coding |
| **`Qwythos-27B-v1`** | `mlx-community/Qwythos-27B-v1-OptiQ-4bit` | 18,54 GB | `qwen3_5` (27B Dense, 1M Kontext) | ✅ / ✅ | 1M-Kontext-27B-Finetune |

*(Ausgeschlossen >112 GB: `GLM-5.3-Flash` ~174 GB, `DeepSeek-V4/V4.1-Flash oQ4e` ~150+ GB, `MiniMax-M2.5/M2.7/M3` ~125–135+ GB, `Qwen3-235B` ~130+ GB, `Ornith-1.5-397B` ~205+ GB.)*

---

## 5. Spezialisierte MLX-Modelle & Mac Speech-to-Text / Media-Workflows

### 5.1 Spezialisierte MLX-Modelle (HF-Stand 17.11.2026)
* **PDF- & Dokumenten-OCR:** `mlx-community/olmOCR-2-7B-1025-mlx-8bit` (~8 GB, Layout $\to$ Markdown/LaTeX), `mlx-community/Unlimited-OCR-2-8bit`, `mlx-community/GLM-OCR-8bit`, `mlx-community/DeepSeek-OCR-8bit` *(am besten direkt über `mlx-vlm`)*.
* **Übersetzung & Deutsch:** `mlx-community/translategemma-12b-it-8bit` (~13 GB, 55+ Sprachen ohne Chat-Overhead) und `mlx-community/EuroLLM-22B-Instruct-2512-mlx-4bit` (~13 GB, EU-Sprachen/Recht).
* **Medizin (DSGVO-lokale Befundanalyse):** `mlx-community/medgemma-27b-it-8bit` (inkl. Vision), `lmstudio-community/medgemma-27b-text-it-MLX-4bit`, `mlx-community/medgemma-1.5-4b-it-8bit`.
* **Security:** `mlx-community/VulnLLM-R-7B-8bit` (~8 GB, Code-Vulnerability-Audits).
* **Speech-to-Text (MLX):** `mlx-community/parakeet-tdt-0.6b-v3` (sehr schnell, stark auf Deutsch) und `mlx-community/whisper-large-v3-turbo` (~0,6–1,5 GB RAM).

### 5.2 Externe Quelle: Video [Alex Grankin – The Best Local AI for Each Job](https://www.youtube.com/watch?v=V1THtK0Fu2E) (128 GB M5 Max)
Während der LLM-Teil (`Qwen 3.8 27B`, `Qwen 3.5 9B`, `Gemma 4`, `Hermes Agent` in LM Studio) bereits durch unser `oMLX`-Setup übertroffen wird, liefert das Video vier praxisnahe Mac-App-Tipps:
1. **Systemweites Diktat:** **Handy** (kostenlose lokale Mac-App für Push-to-Talk in jede App via Parakeet/Whisper/Qwen3-ASR).
2. **Aufnahmen/Meetings transkribieren:** **MacParakeet** (nutzt NVIDIA Parakeet auf der Apple Neural Engine).
3. **Lokales TTS / Voice Cloning:** **Ming**.
4. **Lokale Bildgenerierung:** **Draw Things** mit **FLUX.3 klein**.
