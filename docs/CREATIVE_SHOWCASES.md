# Kreative & Interaktive LLM-Showcases (`CS-01` – `CS-08`) / Creative & Interactive LLM Showcases

> **Zweck / Purpose:** Visuelle, spielbare und stilistische Aushängeschilder für die Website (DE + EN).  
> **Prinzip:** Subjektive Qualitätsbewertung durch den Leser/Redakteur im direkten Side-by-Side-Vergleich, abgesichert durch **technische Mindest-Gates** (valides HTML/SVG/WebGL, 0 JS-Errors, legale Schachzüge).

---

## Übersicht / Overview

| ID | Titel (DE) | Title (EN) | Technisches Gate | Website-Präsentation |
| :--- | :--- | :--- | :--- | :--- |
| **CS-01** | UI-Design & Product-Landingpage | UI Design & Product Landing Page | `<!DOCTYPE html>`, 0 Console Errors | Side-by-Side `<iframe>`-Vergleich |
| **CS-02** | Hochauflösende SVG-Illustration | High-Detail SVG Illustration | Valides `<svg>` (`viewBox`), ≥ 25 Primitives, ≥ 2 `<defs>`, ≥ 2 `<g>` | Visuelle Galerie |
| **CS-03** | Schach gegen Stockfish (Elo 1350 / 1600) | Chess vs. Stockfish (Fixed Elo) | 0 illegale Züge (`python-chess`) | Interaktiver PGN-Brett-Replay |
| **CS-04** | Spielbares 2D-Mini-Game (Canvas + WebAudio) | Playable 2D Mini-Game | 0 Laufzeitfehler beim Start | Direkt spielbares Browser-Embed |
| **CS-05** | Interaktive Datenvisualisierung | Interactive Data Visualization | Valides SVG/Canvas + Tooltips | Interaktive Chart-Galerie |
| **CS-06** | Prozedurales WebAudio-Sounddesign | Procedural WebAudio Synthesizer | Fehlerfreier `AudioContext`-Start | Browser-Audio-Player + Oszilloskop |
| **CS-07** | Echtzeit-WebGL-Shader / Generative Art | Real-Time WebGL Shader / Gen-Art | Shader kompiliert ohne WebGL-Error | Live-Canvas mit FPS & Slidern |
| **CS-08** | Pointiertes Copywriting (DE & EN) | Concise Engineering Copywriting | Wortlimit `<= 250` Wörter | Text-gegen-Text-Vergleich |

---

## CS-01: UI-Design & Product-Landingpage / UI Design & Product Landing Page
- **DE — Ziel & Aussagekraft:** Zeigt sofort Layout-Gefühl, Typografie, Farbharmonie, Abstände und Liebe zum Detail ohne externe CSS-/JS-Frameworks.
- **EN — Goal & Diagnostic Value:** Immediately reveals layout sense, typography, color harmony, spacing, and polish without external frameworks.
- **Prompt (DE):**
  > Erstelle eine vollständige, eigenständige Single-File-HTML-Seite (`<!DOCTYPE html>`) ohne externe CDNs für ein lokales KI-Benchmark-Cockpit namens **„LocalBench Studio“**. Dunkles, präzises Lab-Design (Deep Charcoal + warmes Amber/Smaragd), Hero-Bereich, 3 KPI-Karten, interaktive Filter-Tabelle mit Sortierung und ein responsives Layout für Desktop & Mobile. Gib ausschließlich den vollständigen ```html```-Code aus.
- **Prompt (EN):**
  > Create a complete, self-contained single-file HTML page (`<!DOCTYPE html>`) with zero external CDNs for a local AI benchmark cockpit named **"LocalBench Studio"**. Use a refined dark lab aesthetic (deep charcoal + warm amber/emerald accents), a hero section, 3 KPI cards, an interactive sortable/filterable table, and responsive desktop/mobile layout. Output only the complete ```html``` code.
- **Auswertung / Evaluation:**
  - **Technisches Gate:** Valides HTML5, keine externen `<script src="http...">` oder `<link href="http...">`, 0 JS-Console-Errors beim Laden in Headless Chromium.
  - **Showcase-Kriterien:** Visuelle Hierarchie, Kontrast, Responsiveness, echte Interaktivität der Tabelle.

---

## CS-02: Hochauflösende SVG-Illustration / High-Detail SVG Illustration
- **DE — Ziel & Aussagekraft:** Misst räumliches Vorstellungsvermögen, Licht-/Tiefengestaltung und kompositorischen Freiraum ohne starres Pixel-Grid — schwache Modelle liefern platte Kästchen, starke Modelle echte Layer-Tiefe mit Verläufen und Details.
- **EN — Goal & Diagnostic Value:** Evaluates spatial reasoning, lighting/depth composition, and artistic freedom without a rigid pixel grid — weak models emit flat boxes, strong models build layered depth with gradients and fine detail.
- **Prompt (DE):**
  > Erstelle eine detailreiche, eigenständige Vektor-Illustration als einzelnen ```svg```-Codeblock (`viewBox="0 0 1200 750"`, `xmlns="http://www.w3.org/2000/svg"`). Motiv-Impuls (mit vollem kreativem Freiraum bei Stil, Perspektive, Farbpalette und Komposition): Eine nächtliche KI-Forschungswerkstatt — kompakte Workstation, autonomer Labor-Roboter oder holografischer Rechenkern, feine Datenverbindungen und großes Atelierfenster mit Skyline/Sternenhimmel. Vorgaben: sauberes Layering (`<g>`), ≥ 25 Vektor-Primitives, ≥ 2 `<defs>`-Effekte, keine externen URLs/Raster-`<image>`.
- **Prompt (EN):**
  > Create a detailed, self-contained vector illustration as a single ```svg``` code block (`viewBox="0 0 1200 750"`, `xmlns="http://www.w3.org/2000/svg"`). Creative brief (full artistic freedom in style, perspective, palette, and composition): a nocturnal AI research workshop with a compact workstation, autonomous lab robot or holographic compute core, subtle data conduits, and a large studio window overlooking a night skyline or starry sky. Requirements: clean `<g>` layering, ≥ 25 vector primitives, ≥ 2 `<defs>` effects, no external URLs or `<image>`.
- **Auswertung / Evaluation:**
  - **Technisches Gate (`6/6`):** `valid_xml`, `has_viewbox`, `rich_geometry` (≥ 25 Primitives), `defs_effects` (≥ 2 Gradients/Filter), `grouped_layers` (≥ 2 `<g>`), `self_contained` (keine externen URLs/`<image>`).
  - **Showcase-Kriterien:** Komposition, Perspektive, Lichtstimmung, Detailgrad.

---

## CS-03: Schach gegen Stockfish (festes Elo) / Chess vs. Stockfish (Fixed Elo)
- **DE — Ziel & Aussagekraft:** Verbindet kreatives strategisches Denken mit harter Regel- und Zugdisziplin über 30–60 Züge hinweg.
- **EN — Goal & Diagnostic Value:** Combines strategic creativity with strict rule and move discipline over 30–60 turns.
- **Setup & Ablauf:**
  - Lokales `stockfish`-Binary mit `UCI_LimitStrength = true`, `UCI_Elo = 1350` (Stufe 1) bzw. `UCI_Elo = 1600` (Stufe 2).
  - Test-Harness nutzt `python-chess`, spielt eine volle Partie (Modell = Weiß, Stockfish = Schwarz, bei Bedarf umgekehrt).
- **Prompt pro Zug (DE / EN):**
  > Current board FEN: `<FEN>`
  > Move history (SAN): `<PGN_MOVES>`
  > Legal moves (UCI): `<LEGAL_UCI_LIST>` *(optional als Variante ohne Liste für höhere Schwierigkeit)*
  > Return exclusively JSON `{"move": "<uci_or_san>", "plan": "<short 1-sentence reason>"}`.
- **Auswertung / Evaluation:**
  - **Harte Metriken:** Anzahl illegaler Zugversuche (Abbruch nach 3 Fehlversuchen in einem Zug), **ACPL** (Average Centipawn Loss, berechnet durch Stockfish bei voller Tiefe), Zuganzahl und Endresultat (`1-0`, `½-½`, `0-1`).
  - **Showcase-Präsentation:** Vollständiges PGN zum interaktiven Nachspielen auf der Website.

---

## CS-04: Spielbares 2D-Mini-Game / Playable 2D Mini-Game
- **DE — Ziel & Aussagekraft:** Prüft, ob ein LLM nicht nur Code-Snippets schreibt, sondern ein rundes, spaßiges Spielerlebnis mit Physik, Kollisionen und Audio in einer Datei baut.
- **EN — Goal & Diagnostic Value:** Tests whether an LLM can ship a complete, fun interactive experience with physics, collisions, and audio in one file.
- **Prompt (DE / EN):**
  > Baue ein komplett spielbares 2D-Arcade-Spiel („Neon Asteroid Defender“) in einer einzigen HTML-Datei (`<!DOCTYPE html>`) ohne externe Assets: HTML5 `<canvas>`, 60-FPS-`requestAnimationFrame`-Loop, Tastatursteuerung (Pfeiltasten/WASD + Leertaste), Partikeleffekte bei Treffern, dezente WebAudio-Soundeffekte, Startscreen, Punktestand und Game-Over-Restart.
  > *(EN: Build a fully playable 2D arcade game "Neon Asteroid Defender" in a single self-contained HTML file with HTML5 canvas, 60 FPS loop, keyboard controls, particle effects, WebAudio SFX, start screen, score, and restart.)*
- **Auswertung / Evaluation:**
  - **Technisches Gate:** 0 Laufzeitfehler beim Laden & simulierten Tastendruck (`Space` / `ArrowLeft`).
  - **Showcase-Kriterien:** Spielgefühl, Kollisionspräzision, visuelles Feedback.

---

## CS-05: Interaktive Datenvisualisierung / Interactive Data Visualization
- **DE — Ziel & Aussagekraft:** Zeigt, wie gut ein LLM rohe Zahlen in klares, interaktives Informationsdesign übersetzt.
- **EN — Goal & Diagnostic Value:** Shows how well an LLM turns raw numbers into clear, interactive information design.
- **Prompt (DE / EN):**
  > Visualisiere diesen Datensatz (`[{model:"A", tok_s:111, ram:22, score:90.7}, {model:"B", tok_s:118, ram:34, score:90.8}, {model:"C", tok_s:68, ram:74, score:93.3}, {model:"D", tok_s:15, ram:21, score:94.3}]`) als interaktives SVG-Scatter-/Bubble-Diagramm in einer Single-File-HTML-Datei (X = Speed, Y = Score, Bubble-Größe = RAM, Hover-Tooltip, Achsenbeschriftung, Highlight des Pareto-Optimums).
- **Auswertung / Evaluation:**
  - **Technisches Gate:** Valides HTML + gerendertes `<svg>` mit mindestens 4 Datenpunkten und Hover-Event-Handlern.
  - **Showcase-Kriterien:** Lesbarkeit ohne überlappende Labels, Ästhetik, Informationsdichte.

---

## CS-06: Prozedurales WebAudio-Sounddesign / Procedural WebAudio Synthesizer
- **DE — Ziel & Aussagekraft:** Ungewöhnlicher Kreativtest abseits von Text/Pixeln: zeigt Beherrschung der WebAudio-API und musikalisches Strukturgefühl.
- **EN — Goal & Diagnostic Value:** Unusual creative benchmark beyond text/pixels: demonstrates WebAudio API mastery and musical structure.
- **Prompt (DE / EN):**
  > Erstelle eine Single-File-HTML-Anwendung mit einem prozeduralen 16-Step-Synthwave-Sequencer (Bassline + Arpeggio + Kick/Snare) über die reine WebAudio-API (keine MP3/WAV-Dateien), Play/Stop-Button, BPM-Regler (`90–140`) und Echtzeit-Oszilloskop auf `<canvas>`.
- **Auswertung / Evaluation:**
  - **Technisches Gate:** `AudioContext` + `AnalyserNode` fehlerfrei initialisierbar bei Klick auf Play, 0 Console Errors.
  - **Showcase-Kriterien:** Klangqualität, Timing-Stabilität, Bedienbarkeit.

---

## CS-07: Echtzeit-WebGL-Shader / Generative Art
- **DE — Ziel & Aussagekraft:** Verbindet Mathematik (Trigonometrie, SDFs, Farbpaletten) mit visueller Ästhetik in Echtzeit.
- **EN — Goal & Diagnostic Value:** Combines math (trigonometry, SDFs, color palettes) with real-time visual aesthetics.
- **Prompt (DE / EN):**
  > Schreibe eine Single-File-HTML-Seite mit einem vollflächigen WebGL2-Fragment-Shader (alternativ 2D-Flowfield-Canvas), der eine organische, flüssige Plasma-/Raymarching-Landschaft in Smaragdgrün und Gold rendert, inklusive Live-Slidern für Geschwindigkeit und Komplexität sowie FPS-Anzeige.
- **Auswertung / Evaluation:**
  - **Technisches Gate:** `gl.getShaderParameter(..., gl.COMPILE_STATUS)` bzw. `LINK_STATUS` ohne Fehler (`0` Console Errors).
  - **Showcase-Kriterien:** Bildwirkung, Flüssigkeitsgrad, Wirkung der Regler.

---

## CS-08: Pointiertes Copywriting (DE & EN) / Concise Engineering Copywriting
- **DE — Ziel & Aussagekraft:** Macht Tonalität, Sprachgefühl und Buzzword-Disziplin im direkten Textvergleich sichtbar.
- **EN — Goal & Diagnostic Value:** Makes tone, style, and buzzword discipline immediately visible in a side-by-side text comparison.
- **Prompt (DE):**
  > Schreibe einen 150–200 Wörter langen Launch-Text für ein lokales LLM-Benchmark-Portal. Vorgabe: nüchterner, faktenbasierter Ingenieurs-Ton (wie ein guter Systemarchitekt), **ohne** Marketing-Buzzwords („revolutionär“, „Game-Changer“, „Bahnbrechend“, „KI-Zeitalter“).
- **Prompt (EN):**
  > Write a 150–200 word launch blurb for a local LLM benchmark portal. Tone: dry, factual engineering voice (like a senior systems architect), **strictly zero** marketing buzzwords ("revolutionary", "game-changer", "groundbreaking", "AI era").
- **Auswertung / Evaluation:**
  - **Technisches Gate:** Wortanzahl im Zielkorridor (`140–220` Wörter) + `0` verbotene Buzzwords.
  - **Showcase-Kriterien:** Prägnanz, Rhythmus, Authentizität im Direktvergleich.
