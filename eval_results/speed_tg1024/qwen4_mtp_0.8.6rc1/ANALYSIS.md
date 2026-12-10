# Qwen4-35B-A3B-oQ4e-mtp — MTP-Speculative-Decoding Runs (oMLX 0.8.6rc1)

**Datum:** 2026-12-07 · **Profil:** code_mixed · **Engine:** Auto · **TG:** 1024
**Modus:** MTP (Modell-eigener Multi-Token-Prediction-Head) statt DFlash — run1–run3.
**Vergleichsgruppen:** `../Qwen4-35B-A3B-oQ4e-mtp.json` (Baseline, ohne Spec-Decode) und
`../qwen4_dflash_0.8.6rc1/` (DFlash w2048, run1–4 Mediane).

## TG1024 Decode (Median run1–run3 vs. Baseline)

| PP | Baseline | MTP med | Δ | DFlash w2048 med | Δ |
|---|---|---|---|---|---|
| 1k | 167.1 | 153.0 | −8.4 % | 176.1 | +5.4 % |
| 4k | 226.2 | 221.7 | −2.0 % | 231.6 | +2.4 % |
| 8k | 159.6 | 120.2 | −24.7 % | 120.5 | −24.5 % |
| 16k | 142.7 | 126.1 | −11.6 % | 122.2 | −14.4 % |
| 32k | 172.1 | 141.4 | −17.8 % | 141.6 | −17.7 % |
| 64k | 219.4 | 130.8 | **−40.4 %** | 185.1 | −15.7 % |
| 128k | 117.7 | 112.1 | −4.8 % | 132.7 | +12.7 % |

TPOT-Median: 6.50 / 4.50 / 8.30 / 7.90 / 7.10 / 7.70 / 8.90 ms (vs. Baseline +8.5 / +1.6 / +32.4 / +12.7 / +22.0 / **+68.9** / +4.6 %).
E2E-Median vs. Baseline: +9.4 / +5.1 / **+28.4** / +12.4 / +14.5 / **+22.1** / +3.5 %.

**Prefill:** TTFT-Median vs. Baseline +7.6 / +18.3 / +10.3 / +10.4 / +6.7 / +4.3 / +2.7 % (durchgängig schlechter);
PP TPS −7.0 / −15.4 / −9.3 / −9.5 / −6.3 / −4.1 / −2.6 %.

**Batch TG (Median):** 2x 224.4 (−6.7 %), 4x 276.7 (−10.9 %), 8x 366.0 (+12.1 %) vs. Baseline;
DFlash w2048: 262.9 / 339.0 / 402.9. Batch E2E vs. Baseline: +7.7 / +11.9 / −9.4 %.

## Bewertung

- MTP ist auf nahezu allen Punkten schlechter als DFlash w2048 — besonders Single-Decode 64k
  (130.8 vs. 185.1 TG; TPOT +68.9 % vs. Baseline) und Batch 2x/4x (negativ vs. Baseline, DFlash positiv).
- 8k/32k: MTP ≈ DFlash (120.2 vs. 120.5; 141.4 vs. 141.6) — beide Spec-Modi gleich schlecht vs. Baseline.
- Auch Prefill/TTFT leiden unter MTP (+3…+18 %) — Draft-Overheadffects nicht nur im Decode.
- Einzelne Ausreißer: run2 2x-Batch (289.0) und run3 1k (192.4) — Median ist robust dagegen.

## Status

Archiv-only (eigener Unterordner, nicht rekursiv vom Importer gescannt): **nicht** in bench.db/data.js importiert.