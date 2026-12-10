# Qwen4-35B-A3B-oQ4e-mtp — No-Spec-Control (oMLX 0.8.6rc1)

**Datum:** 2026-12-07 · **Profil:** code_mixed · **TG:** 1024 · **n=1**
**Konfiguration:** `dflash_enabled=false`, `mtp_enabled=false` (per-Model-Flags in
`~/.omlx/model_settings.json`) — isoliert die 0.8.6-Engine von jeder Speculation.

## TG1024 Single (vs. alte Baseline / vs. DFlash-w2048-Median)

| PP | No-Spec | vs. alt | vs. DFlash med | DFlash med | MTP med |
|---|---|---|---|---|---|
| 1k | 119.5 | −28.5 % | −32.1 % | 176.1 | 153.0 |
| 4k | 109.3 | −51.7 % | −52.8 % | 231.6 | 221.7 |
| 8k | 106.9 | −33.0 % | −11.3 % | 120.5 | 120.2 |
| 16k | 106.1 | −25.6 % | −13.2 % | 122.2 | 126.1 |
| 32k | 103.2 | −40.0 % | −27.1 % | 141.6 | 141.4 |
| 64k | 98.3 | −55.2 % | −46.9 % | 185.1 | 130.8 |
| 128k | 90.8 | −22.9 % | −31.6 % | 132.7 | 112.1 |

TPOT: 8.40–11.00 ms (slowest in jeder Zeile; alt 4.4–8.5, DFlash 4.35–8.36).
E2E: 8.8–37.1 s (slowest überall). PP TPS: 3665–5077 (−4…−15 % vs. alt).
Batch TG: 188.9 / 278.0 / 391.2 (Speedups 1.58/2.33/3.27x — Artefakt des schlechten 1x);
absolut: DFlash +39.2 % (2x), +22.0 % (4x), +3.0 % (8x) über No-Spec.
PeakMem: 33.4–38.0 GB — niedrigste aller Konfigurationen (Speculation kostet ~0.3–0.7 GB).

## Bewertung

- No-Spec ist die **langsamste Konfiguration auf allen Single-Punkten** —Effect-Size 2–5× der
  bisher gesehenen Rauschbandbreite, trotz n=1 Richtung robust.
- Damit ist der „8k–64k-Verlust" ggü. alter Baseline **kein DFlash-Effekt, sondern
  Engine-Regression von oMLX 0.8.6** beim Single-Decode (−23…−55 % vs. alte Version).
- Innerhalb von 0.8.6 ist DFlash der klare Gewinner: +12.8…+111.8 % TG über No-Spec,
  TPOT/E2E in jeder Zeile schneller, Batch 2x/4x deutlich schneller.
- Reihenfolge auf 0.8.6: **DFlash > MTP > No-Spec** (MTP nur portionsweise besser als No-Spec).

## Status

Archiv-only (eigener Subdir, nicht importiert). Vergleichsgrafik/Entscheidung Site: offen wie zuvor.