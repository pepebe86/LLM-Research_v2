# Benchmark Summary: `gemma-4-12B-it-oQ4e-mtp` (DE)
- Timestamp: `2026-12-23T21:08:41.550669+00:00`
- Deterministic Pass Rate: **25/32**
- Creative Gates Passed: **6/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 0/3 | 1.028 | 42.359 | 44.6 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 5.515 | 22.065 | 105.2 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.296 | 24.322 | 123.5 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.5 | 27.896 | 110.5 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | FAIL | 0/2 | 2.815 | 96.858 | 174.2 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 2.256 | 5.209 | 164.9 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | FAIL | 0/1 | 0.278 | 37.196 | 96.9 |
| `DT-08` | Asyncio Backpressure & Shutdown | PASS | 1/1 | 0.498 | 24.91 | 89.5 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.206 | 17.276 | 114.0 |
| `DT-10` | JSON-Schema- & Escaping-Treue | FAIL | 0/1 | 0.264 | 78.517 | 209.4 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 1.638 | 22.196 | 87.1 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.32 | 19.027 | 97.7 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.327 | 14.45 | 129.2 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | FAIL | 2/5 | 0.31 | 13.4 | 100.8 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.313 | 9.051 | 121.7 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.319 | 2.934 | 126.5 |
| `DT-17` | Security-Audit & Vulnerability-Patching | PASS | 1/1 | 0.28 | 25.645 | 91.8 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.404 | 4.683 | 147.0 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | PASS | 2/2 | 0.297 | 7.626 | 141.4 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.31 | 2.985 | 150.6 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.264 | 5.693 | 162.5 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.254 | 21.449 | 82.4 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | FAIL | 3/4 | 0.35 | 8.55 | 122.6 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.285 | 2.373 | 151.8 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | FAIL | 4/5 | 31.773 | 74.945 | 58.9 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 46.874 | 57.541 | 68.6 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 75.011 | 90.975 | 54.9 |
| `DT-28` | Deduktive Constraint-Logik | PASS | 1/1 | 8.397 | 12.093 | 157.2 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | PASS | 3/3 | 0.281 | 12.517 | 122.3 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.401 | 22.605 | 126.9 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.576 | 16.887 | 123.5 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.574 | 28.12 | 116.6 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 6/6 | 0.52 | 32.077 | 117.3 |
| `CS-02` | Hochauflösende SVG-Illustration | PASS | 6/6 | 0.466 | 33.732 | 99.8 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | FAIL | 0/1 (forfeit) | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 7/7 | 0.275 | 36.068 | 121.1 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.675 | 51.303 | 106.7 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 7/7 | 0.677 | 38.751 | 107.7 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 7/7 | 0.614 | 34.564 | 103.3 |
| `CS-08` | Pointiertes Copywriting (DE) | FAIL | 0/1 | 0.462 | 11.629 | 91.7 |
