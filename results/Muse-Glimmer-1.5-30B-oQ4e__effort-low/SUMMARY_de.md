# Benchmark Summary: `Muse-Glimmer-1.5-30B-oQ4e (effort=low)` (DE)
- Timestamp: `2026-12-23T04:29:37.453024+00:00`
- Deterministic Pass Rate: **31/32**
- Creative Gates Passed: **6/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | PASS | 3/3 | 0.421 | 16.196 | 64.4 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.533 | 9.816 | 80.7 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.567 | 13.135 | 151.1 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.441 | 15.542 | 122.1 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | PASS | 2/2 | 3.983 | 6.845 | 107.3 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.608 | 1.823 | 167.9 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | PASS | 1/1 | 0.53 | 11.572 | 111.6 |
| `DT-08` | Asyncio Backpressure & Shutdown | PASS | 1/1 | 0.457 | 10.273 | 81.7 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.382 | 4.424 | 80.9 |
| `DT-10` | JSON-Schema- & Escaping-Treue | PASS | 1/1 | 0.413 | 2.552 | 119.7 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.459 | 6.009 | 54.1 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.47 | 7.479 | 88.2 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.463 | 3.995 | 127.1 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | FAIL | 2/5 | 0.47 | 4.72 | 70.6 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.465 | 1.615 | 159.0 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.479 | 0.949 | 236.1 |
| `DT-17` | Security-Audit & Vulnerability-Patching | PASS | 1/1 | 0.527 | 9.921 | 104.9 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.497 | 1.72 | 153.7 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | PASS | 2/2 | 0.53 | 1.835 | 200.7 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.481 | 1.476 | 163.7 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.469 | 1.498 | 158.3 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.48 | 24.342 | 43.6 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | PASS | 4/4 | 0.535 | 2.086 | 176.0 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.461 | 1.149 | 225.5 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 39.581 | 48.905 | 92.1 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 59.92 | 62.565 | 71.8 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 89.418 | 92.218 | 75.4 |
| `DT-28` | Deduktive Constraint-Logik | PASS | 1/1 | 2.989 | 4.392 | 146.8 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | PASS | 3/3 | 0.519 | 3.72 | 118.4 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.62 | 9.582 | 126.2 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.591 | 8.155 | 115.7 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.776 | 11.747 | 102.5 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 6/6 | 0.513 | 75.791 | 119.5 |
| `CS-02` | Hochauflösende SVG-Illustration | PASS | 6/6 | 0.737 | 49.47 | 138.6 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | FAIL | 0/1 (forfeit) | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 7/7 | 0.527 | 48.592 | 134.3 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.691 | 26.143 | 131.7 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 7/7 | 0.523 | 30.836 | 159.1 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 7/7 | 0.584 | 46.508 | 108.8 |
| `CS-08` | Pointiertes Copywriting (DE) | FAIL | 0/1 | 0.521 | 12.322 | 86.8 |
