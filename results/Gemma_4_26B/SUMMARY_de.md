# Benchmark Summary: `Gemma 4 26B` (DE)
- Timestamp: `2026-12-07T21:04:10.401605+00:00`
- Deterministic Pass Rate: **23/32**
- Creative Gates Passed: **8/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 2/3 | 0.155 | 9.996 | 93.7 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.151 | 7.816 | 100.7 |
| `DT-03` | Multi-File-Coding Zero-Shot | FAIL | 0/1 | 0.159 | 12.572 | 126.6 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.151 | 18.477 | 118.6 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | FAIL | 0/2 | 1.342 | 2.963 | 138.2 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.147 | 0.643 | 149.1 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | PASS | 1/1 | 0.144 | 13.377 | 88.8 |
| `DT-08` | Asyncio Backpressure & Shutdown | PASS | 1/1 | 0.135 | 11.009 | 93.9 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.138 | 9.911 | 105.3 |
| `DT-10` | JSON-Schema- & Escaping-Treue | PASS | 1/1 | 0.112 | 0.415 | 118.5 |
| `DT-11` | Halluzinations-Disziplin | FAIL | 0/1 (hallucinated) | 0.134 | 5.596 | 87.1 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.139 | 9.415 | 95.2 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.178 | 4.3 | 116.4 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | PASS | 5/5 | 0.142 | 1.648 | 104.2 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.16 | 0.947 | 118.2 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.151 | 0.356 | 131.7 |
| `DT-17` | Security-Audit & Vulnerability-Patching | PASS | 1/1 | 0.096 | 16.519 | 99.9 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.137 | 0.483 | 109.6 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | PASS | 2/2 | 0.174 | 0.515 | 149.4 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | FAIL | 2/3 | 0.144 | 1.389 | 99.6 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.171 | 0.781 | 139.4 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.146 | 11.551 | 86.2 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | FAIL | 3/4 | 0.123 | 0.507 | 150.9 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.142 | 0.473 | 135.9 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | FAIL | 4/5 | 18.512 | 39.599 | 65.7 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 28.828 | 29.756 | 61.4 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 44.59 | 45.902 | 48.8 |
| `DT-28` | Deduktive Constraint-Logik | FAIL | 0/1 | 5.415 | 5.94 | 57.2 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | PASS | 3/3 | 0.18 | 0.559 | 126.5 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 5.582 | 14.711 | 125.2 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.173 | 6.598 | 119.1 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | FAIL | 4/5 | 0.223 | 10.38 | 115.6 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 5/5 | 0.158 | 24.623 | 118.9 |
| `CS-02` | SVG-Illustration & 32x32 Pixel-Art | PASS | 2/2 | 0.191 | 13.557 | 105.5 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | PASS | Result 0-1 | ACPL=112.4 | illegal=0 | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 6/6 | 0.146 | 25.087 | 124.3 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 6/6 | 0.161 | 21.32 | 119.9 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 6/6 | 0.176 | 25.696 | 116.0 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 6/6 | 0.146 | 25.985 | 108.0 |
| `CS-08` | Pointiertes Copywriting (DE) | PASS | 1/1 | 0.14 | 3.846 | 91.7 |
