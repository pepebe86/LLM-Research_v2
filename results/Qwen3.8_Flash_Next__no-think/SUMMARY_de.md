# Benchmark Summary: `Qwen3.8 Flash Next (no-think)` (DE)
- Timestamp: `2026-12-09T07:54:02.180236+00:00`
- Deterministic Pass Rate: **30/32**
- Creative Gates Passed: **5/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 2/3 | 0.42 | 19.341 | 58.8 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.655 | 5.691 | 62.0 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.448 | 13.968 | 124.0 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.365 | 62.407 | 112.8 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | PASS | 2/2 | 1.921 | 3.56 | 119.0 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.454 | 0.982 | 109.9 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | PASS | 1/1 | 0.43 | 5.636 | 105.6 |
| `DT-08` | Asyncio Backpressure & Shutdown | PASS | 1/1 | 0.364 | 3.958 | 106.6 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.257 | 2.179 | 115.0 |
| `DT-10` | JSON-Schema- & Escaping-Treue | PASS | 1/1 | 0.355 | 0.802 | 84.9 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.387 | 10.461 | 85.0 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.392 | 5.644 | 110.2 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.323 | 4.866 | 113.8 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | PASS | 5/5 | 0.385 | 1.666 | 104.5 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.383 | 1.463 | 94.4 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.395 | 0.701 | 72.0 |
| `DT-17` | Security-Audit & Vulnerability-Patching | PASS | 1/1 | 0.487 | 7.212 | 116.0 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.455 | 0.806 | 91.4 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | PASS | 2/2 | 0.52 | 1.189 | 101.8 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.416 | 0.916 | 112.2 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.387 | 1.147 | 107.9 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.354 | 8.446 | 84.0 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | PASS | 4/4 | 0.455 | 0.908 | 99.4 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.329 | 0.747 | 100.5 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 16.376 | 33.566 | 84.3 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 24.552 | 25.179 | 81.3 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 32.091 | 33.008 | 68.7 |
| `DT-28` | Deduktive Constraint-Logik | FAIL | 0/1 | 1.028 | 1.428 | 90.0 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | PASS | 3/3 | 0.498 | 0.9 | 99.4 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.429 | 15.338 | 117.8 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.362 | 10.699 | 114.5 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.422 | 23.309 | 108.5 |
| `CS-01` | UI-Design & Product-Landingpage | FAIL | 4/6 | 0.414 | 105.238 | 117.2 |
| `CS-02` | Hochauflösende SVG-Illustration | PASS | 6/6 | 0.485 | 82.905 | 101.6 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | PASS | Result 0-1 | ACPL=472.6 | illegal=0 | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | FAIL | 4/7 | 0.45 | 111.041 | 111.1 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.57 | 69.414 | 114.0 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | FAIL | 5/7 | 0.414 | 74.085 | 111.2 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 7/7 | 0.49 | 64.309 | 115.7 |
| `CS-08` | Pointiertes Copywriting (DE) | PASS | 1/1 | 0.329 | 4.677 | 77.5 |
