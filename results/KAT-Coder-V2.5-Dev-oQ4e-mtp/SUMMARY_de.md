# Benchmark Summary: `KAT-Coder-V2.5-Dev-oQ4e-mtp` (DE)
- Timestamp: `2026-12-24T20:59:47.328263+00:00`
- Deterministic Pass Rate: **26/32**
- Creative Gates Passed: **3/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 2/3 | 0.173 | 108.974 | 104.9 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.147 | 5.765 | 108.6 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.117 | 17.448 | 105.7 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.127 | 46.81 | 106.3 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | FAIL | 0/2 | 1.031 | 5.817 | 97.2 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.234 | 1.217 | 87.5 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | FAIL | 0/1 (cutoff) | 0.163 | 14.739 | 281.0 |
| `DT-08` | Asyncio Backpressure & Shutdown | PASS | 1/1 | 0.128 | 13.737 | 107.6 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.107 | 4.339 | 100.7 |
| `DT-10` | JSON-Schema- & Escaping-Treue | FAIL | 0/1 | 0.141 | 1.507 | 84.9 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.155 | 4.388 | 96.4 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.14 | 8.392 | 102.2 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.122 | 4.565 | 102.4 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | PASS | 5/5 | 0.146 | 1.894 | 88.1 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.139 | 2.233 | 100.3 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.164 | 1.283 | 82.2 |
| `DT-17` | Security-Audit & Vulnerability-Patching | FAIL | 0/1 | 0.159 | 12.319 | 102.8 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.111 | 2.666 | 104.9 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | PASS | 2/2 | 0.129 | 3.005 | 115.8 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.156 | 3.854 | 97.1 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.152 | 3.824 | 102.7 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.136 | 15.056 | 104.8 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | PASS | 4/4 | 0.168 | 2.447 | 103.1 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.159 | 4.701 | 96.9 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 10.502 | 36.794 | 87.1 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 17.976 | 23.303 | 75.3 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 31.179 | 37.648 | 72.7 |
| `DT-28` | Deduktive Constraint-Logik | PASS | 1/1 | 1.462 | 4.118 | 101.7 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | FAIL | 2/3 | 0.14 | 4.259 | 98.3 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.143 | 29.784 | 105.7 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.134 | 32.518 | 106.0 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.163 | 33.985 | 105.3 |
| `CS-01` | UI-Design & Product-Landingpage | FAIL | 4/6 | 0.163 | 117.933 | 104.3 |
| `CS-02` | Hochauflösende SVG-Illustration | FAIL | 0/6 | 0.146 | 117.624 | 104.6 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | FAIL | 0/1 (forfeit) | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 7/7 | 0.154 | 82.172 | 104.2 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.152 | 37.033 | 104.5 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 7/7 | 0.146 | 69.454 | 104.7 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | FAIL | 0/7 (GLSL-Err)| 0.148 | 45.865 | 100.7 |
| `CS-08` | Pointiertes Copywriting (DE) | FAIL | 0/1 | 0.125 | 3.582 | 101.3 |
