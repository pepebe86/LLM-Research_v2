# Benchmark Summary: `Qwen 4 35B` (DE)
- Timestamp: `2026-12-07T21:02:02.257730+00:00`
- Deterministic Pass Rate: **26/32**
- Creative Gates Passed: **7/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | PASS | 3/3 | 0.2 | 5.108 | 132.8 |
| `DT-02` | Bestandscode-Refactoring | FAIL | 0/3 | 0.218 | 7.425 | 141.2 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.199 | 8.38 | 199.4 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.18 | 23.579 | 182.6 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | FAIL | 0/2 | 1.007 | 2.032 | 186.3 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.187 | 2.451 | 167.8 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | FAIL | 0/1 | 0.193 | 9.195 | 161.1 |
| `DT-08` | Asyncio Backpressure & Shutdown | PASS | 1/1 | 0.212 | 7.352 | 138.7 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.142 | 3.425 | 186.1 |
| `DT-10` | JSON-Schema- & Escaping-Treue | PASS | 1/1 | 0.18 | 0.38 | 145.3 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.199 | 3.126 | 116.5 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.205 | 9.215 | 160.5 |
| `DT-13` | Token-Budget-Disziplin | PASS | 1/1 | 0.187 | 3.839 | 194.7 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | PASS | 5/5 | 0.218 | 1.808 | 147.7 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.199 | 1.222 | 146.6 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.219 | 0.461 | 115.6 |
| `DT-17` | Security-Audit & Vulnerability-Patching | FAIL | 0/1 | 0.091 | 10.703 | 159.3 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | PASS | 3/3 | 0.208 | 1.469 | 164.9 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | FAIL | 1/2 | 0.187 | 1.577 | 187.1 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.22 | 0.422 | 158.8 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | FAIL | 3/4 | 0.227 | 1.596 | 200.9 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.193 | 20.789 | 120.7 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | PASS | 4/4 | 0.166 | 0.512 | 182.3 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.198 | 0.429 | 181.2 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 8.445 | 15.316 | 125.9 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 12.359 | 12.753 | 129.2 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 17.559 | 17.9 | 117.3 |
| `DT-28` | Deduktive Constraint-Logik | PASS | 1/1 | 0.842 | 0.986 | 173.7 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | PASS | 3/3 | 0.179 | 2.269 | 148.3 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.892 | 6.133 | 202.7 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.207 | 4.276 | 186.0 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.242 | 6.891 | 184.4 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 5/5 | 0.233 | 46.943 | 189.8 |
| `CS-02` | SVG-Illustration & 32x32 Pixel-Art | PASS | 2/2 | 0.232 | 35.272 | 183.5 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | PASS | Result 0-1 | ACPL=546.5 | illegal=0 | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | FAIL | 6/7 (JS-Err) | 0.205 | 36.836 | 177.1 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 6/6 | 0.197 | 20.878 | 193.3 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 6/6 | 0.177 | 24.043 | 199.0 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 6/6 | 0.227 | 31.743 | 180.6 |
| `CS-08` | Pointiertes Copywriting (DE) | PASS | 1/1 | 0.216 | 2.983 | 102.7 |
