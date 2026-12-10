# Qwen4-35B-A3B-oQ4e-mtp — Speed-Retest oMLX 0.8.6rc1 + DFlash

**Datum:** 2026-12-07 · **Profil:** code_mixed · **Engine:** Auto · **TG:** 1024
**Baseline:** `../Qwen4-35B-A3B-oQ4e-mtp.json` (einzelner Lauf, oMLX vor 0.8.6, ohne DFlash)
**Runs:** run1–run4 = vier Läufe mit DFlash (Block-Diffusion-Speculative-Decoding, `dflash-mlx`)

## Ergebnis (Mittelwerte run1–run4 vs. Baseline)

| PP | TG1024 alt → Mittel (Δ) | schneller in | TPOT alt → Mittel |
|---|---|---|---|
| 1k | 167.1 → 187.0 (+11.9 %, Median +5.4 %) | 2/4 | 5.99 → 5.5 |
| 4k | 226.2 → 234.2 (+3.5 %) | 4/4 | 4.43 → 4.3 |
| 8k | 159.6 → 130.9 (−18.0 %) | 1/4 | 6.27 → 7.9 |
| 16k | 142.7 → 123.1 (−13.8 %) | 0/4 | 7.01 → 8.2 |
| 32k | 172.1 → 145.4 (−15.5 %) | 1/4 | 5.82 → 7.3 |
| 64k | 219.4 → 183.1 (−16.6 %) | 0/4 | 4.56 → 5.5 |
| 128k | 117.7 → 133.6 (+13.5 %) | 4/4 | 8.51 → 7.5 |

**Batch (TG1024, PP1024):** 2x 240.6 → 256.6 (+6.6 %, 3/4) · 4x 310.4 → 340.1 (+9.6 %, 4/4) · 8x 326.5 → 405.5 (+24.2 %, 4/4)
**Prefill:** −5 % … +6 %, keine systematische Richtung (run1 war überall der Bestlauf).
**TTFT:** ~flat (1k leicht schlechter, 128k leicht besser).

## Bewertung

- **Robuste Gewinner:** Batch-Decode (8x +24 %, in allen 4 Läufen), 128k-Decode (+13.5 %, 4/4), 4k leicht (+3.5 %, 4/4).
- **Konsistente Verluste:** Single-Decode 8k–64k (−14 % … −18 %; 14 von 16 Punkt-Läufen unter Baseline).
  Caveat: Baseline ist nur ein Lauf und war in diesem Band selbst verrauscht (8k lag unter 4k).
- **run1 (+40 % @1k) replizierte nicht** — Median dort nur +5 %. Erster Eindruck war zu optimistisch.
- **Nicht abschließbar ohne A/B:** Kein DFlash-Disable-Toggle gefunden (`~/.omlx/settings.json` hat keinen
  entsprechenden Key); ein sauberes A/B bräuchte entweder eine Disable-Option oder mehrere Baseline-Läufe
  der alten oMLX-Version.

## Status

Archiv-only: Der Unterordner wird vom Importer nicht gescannt (`SP.glob("*.json")` ist nicht rekursiv),
die Läufe sind also **nicht** in bench.db/data.js importiert. Entscheidung Site-Darstellung
(alter Qwen4-Speed-Punkt ersetzen vs. DFlash-Variante zeigen) steht aus.

## Ergänzung 2026-12-07: DFlash Draft-Window 4096 (`run5_dflash_w4096.json`)

Einzelner Lauf mit `dflash_window: 4096` (Feld im JSON) statt Standard 2048.
TG1024 vs. w2048-Median: 1k 199.8 vs. 176.1 (+13.5 %), 4k 186.3 vs. 231.6 (−19.6 %),
8k 119.9 vs. 120.5 (~0), 16k 108.7 vs. 122.2 (−11.0 %), 32k 109.9 vs. 141.6 (−22.4 %),
64k 106.9 vs. 185.1 (−42.3 %), 128k 112.9 vs. 132.7 (−14.9 %).
Batch TG: 234.4 / 322.6 / 390.0 vs. 262.9 / 339.0 / 402.9. TTFT 1k: 305 vs. 275 ms.

**Bewertung:** Kein Vorteil gegenüber w2048 — schlechter bei 4k/16k/32k/64k single und 2x-Batch,
gleich bei 8k; nur 1k single besser (Ausreißer-neblig, n=1). w2048 bleibt Referenz.

## Revision 2026-12-07 (No-Spec-Control)

Der Control-Lauf (`../qwen4_nospec_0.8.6rc1/run1.json`, dflash+mtp deaktiviert) ist auf **jedem**
Single-Punkt langsamer als DFlash w2048 (−11…−53 % vs. DFlash-Median; TG 119.5…90.8).
Der oben beschriebene „Single-Decode-Verlust 8k–64k" ggü. alter Baseline ist damit **kein
DFlash-Effekt, sondern eine Engine-Regression von oMLX 0.8.6** (No-Spec vs. alt: −23…−55 %).
Innerhalb von 0.8.6 ist DFlash der klare Gewinner: TG +12.8…+111.8 % über No-Spec,
TPOT/E2E schneller in jeder Zeile, Batch 2x/4x +39/+22 %.