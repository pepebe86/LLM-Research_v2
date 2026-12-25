# Benchmark Summary: `Ornith-1.5-35B-A3B-oQ4e-mtp (no-think)` (DE)
- Timestamp: `2026-12-25T13:52:11.609795+00:00`
- Deterministic Pass Rate: **22/32**
- Creative Gates Passed: **7/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 2/3 | 0.523 | 4.581 | 175.0 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.148 | 4.434 | 202.1 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.118 | 8.496 | 259.2 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.125 | 21.215 | 239.6 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | FAIL | 0/2 | 0.827 | 0.905 | 103.0 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.226 | 0.525 | 221.2 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | FAIL | 0/1 | 0.157 | 4.117 | 231.6 |
| `DT-08` | Asyncio Backpressure & Shutdown | FAIL | 0/1 | 0.117 | 4.382 | 192.0 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.113 | 2.71 | 213.7 |
| `DT-10` | JSON-Schema- & Escaping-Treue | PASS | 1/1 | 0.121 | 0.295 | 166.1 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.127 | 2.826 | 171.6 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.13 | 4.561 | 216.0 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.121 | 1.761 | 237.2 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | PASS | 5/5 | 0.135 | 0.524 | 210.4 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.137 | 0.482 | 208.9 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.129 | 0.278 | 181.0 |
| `DT-17` | Security-Audit & Vulnerability-Patching | FAIL | 0/1 | 0.162 | 7.59 | 203.4 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.101 | 0.28 | 206.7 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | FAIL | 1/2 | 0.124 | 0.335 | 199.7 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.154 | 0.323 | 189.9 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | FAIL | 0/4 | 0.151 | 1.949 | 209.2 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.135 | 4.922 | 176.9 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | FAIL | 3/4 | 0.16 | 0.337 | 219.9 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.131 | 0.342 | 198.9 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 9.77 | 16.488 | 165.5 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 16.812 | 17.151 | 150.3 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 29.022 | 29.383 | 110.7 |
| `DT-28` | Deduktive Constraint-Logik | FAIL | 0/1 | 1.471 | 1.623 | 198.2 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | FAIL | 2/3 | 0.122 | 0.328 | 179.2 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.145 | 3.167 | 227.4 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.135 | 2.325 | 233.3 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.161 | 4.184 | 212.3 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 6/6 | 0.154 | 35.239 | 243.6 |
| `CS-02` | Hochauflösende SVG-Illustration | PASS | 6/6 | 0.202 | 29.009 | 238.7 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | FAIL | Result 0-1 | ACPL=664.7 | illegal=2 | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 7/7 | 0.148 | 41.102 | 247.5 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.227 | 16.622 | 245.0 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 7/7 | 0.152 | 24.225 | 240.2 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 7/7 | 0.148 | 18.016 | 222.1 |
| `CS-08` | Pointiertes Copywriting (DE) | PASS | 1/1 | 0.123 | 1.81 | 167.2 |
