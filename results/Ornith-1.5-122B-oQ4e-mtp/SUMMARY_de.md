# Benchmark Summary: `Ornith-1.5-122B-oQ4e-mtp` (DE)
- Timestamp: `2026-12-23T15:16:01.558101+00:00`
- Deterministic Pass Rate: **25/32**
- Creative Gates Passed: **4/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 2/3 | 0.635 | 81.87 | 71.7 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.432 | 40.875 | 77.5 |
| `DT-03` | Multi-File-Coding Zero-Shot | FAIL | 0/1 | 0.377 | 229.222 | 71.6 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.353 | 54.515 | 72.3 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | FAIL | 0/2 | 2.289 | 10.296 | 85.5 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.52 | 2.476 | 87.4 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | FAIL | 0/1 (cutoff) | 0.49 | 57.776 | 71.5 |
| `DT-08` | Asyncio Backpressure & Shutdown | FAIL | 0/1 (cutoff) | 0.333 | 56.178 | 73.3 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.242 | 7.309 | 73.9 |
| `DT-10` | JSON-Schema- & Escaping-Treue | PASS | 1/1 | 0.306 | 13.334 | 77.9 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.321 | 13.12 | 68.8 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.325 | 42.514 | 80.2 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.279 | 25.505 | 77.1 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | FAIL | 0/1 (cutoff) | 0.373 | 30.757 | 67.4 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.416 | 7.233 | 74.8 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.324 | 2.367 | 85.2 |
| `DT-17` | Security-Audit & Vulnerability-Patching | FAIL | 0/1 (cutoff) | 0.403 | 59.788 | 69.0 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.317 | 4.9 | 75.9 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | PASS | 2/2 | 0.285 | 7.768 | 70.2 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.374 | 4.262 | 82.3 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.435 | 6.97 | 76.2 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.314 | 64.847 | 68.9 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | PASS | 4/4 | 0.388 | 7.566 | 77.3 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.325 | 2.441 | 83.2 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 26.852 | 116.198 | 56.7 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 44.711 | 54.91 | 50.7 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 77.162 | 92.591 | 46.5 |
| `DT-28` | Deduktive Constraint-Logik | PASS | 1/1 | 1.833 | 7.467 | 67.6 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | PASS | 3/3 | 0.337 | 18.937 | 74.4 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.37 | 22.279 | 72.2 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.32 | 15.878 | 77.3 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.46 | 33.586 | 73.0 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 6/6 | 0.375 | 140.619 | 72.5 |
| `CS-02` | Hochauflösende SVG-Illustration | FAIL | 0/6 | 0.338 | 171.647 | 71.7 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | FAIL | 0/1 (forfeit) | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 7/7 | 0.447 | 63.595 | 72.7 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.321 | 60.844 | 71.8 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | FAIL | 3/7 | 0.406 | 114.489 | 71.8 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 7/7 | 0.399 | 62.209 | 71.8 |
| `CS-08` | Pointiertes Copywriting (DE) | FAIL | 0/1 (cutoff) | 0.377 | 16.201 | 64.7 |
