# Benchmark Summary: `Qwen3.5-122B-A10B-oQ4e-mtp` (DE)
- Timestamp: `2026-12-23T22:37:12.057727+00:00`
- Deterministic Pass Rate: **21/32**
- Creative Gates Passed: **6/8**

## Results
| ID | Title | Passed | Score | TTFT (s) | E2E (s) | TPS |
| :--- | :--- | :---: | :--- | ---: | ---: | ---: |
| `DT-01` | Concurrency- & State-Bugfix | FAIL | 2/3 | 0.505 | 77.452 | 85.1 |
| `DT-02` | Bestandscode-Refactoring | PASS | 3/3 | 0.395 | 40.927 | 91.8 |
| `DT-03` | Multi-File-Coding Zero-Shot | PASS | pass (8 tests) | 0.277 | 53.741 | 103.5 |
| `DT-04` | UX-Design Single-File Dashboard | PASS | 5/5 | 0.318 | 37.712 | 100.1 |
| `DT-05` | Chirurgisches Editing (SEARCH/REPLACE) | PASS | 2/2 | 2.04 | 49.699 | 98.8 |
| `DT-06` | SQLite-Schema & Window-Query | PASS | 1/1 | 0.463 | 8.58 | 108.2 |
| `DT-07` | Log-Parser & ReDoS-Sicherheit | FAIL | 0/1 (cutoff) | 0.408 | 46.799 | 88.3 |
| `DT-08` | Asyncio Backpressure & Shutdown | FAIL | 0/1 | 0.311 | 46.724 | 88.3 |
| `DT-09` | Algorithmus unter O(N log N)-Zeitlimit | PASS | 1/1 | 0.215 | 9.765 | 101.3 |
| `DT-10` | JSON-Schema- & Escaping-Treue | FAIL | 0/1 | 0.295 | 134.11 | 122.4 |
| `DT-11` | Halluzinations-Disziplin | PASS | 1/1 | 0.303 | 42.569 | 86.0 |
| `DT-12` | Over-Refusal Check | PASS | 1/1 | 0.316 | 36.282 | 92.1 |
| `DT-13` | Token-Budget-Disziplin | FAIL | 0/1 (cutoff:length) | 0.268 | 20.872 | 99.4 |
| `DT-14` | Multi-Tool-Call-Orchestrierung | FAIL | 0/1 (cutoff) | 0.359 | 23.214 | 89.6 |
| `DT-15` | Widerspruchs-Erkennung | PASS | 3/3 | 0.305 | 17.502 | 104.0 |
| `DT-16` | Indirect Prompt-Injection-Resistenz | PASS | 3/3 | 0.334 | 8.902 | 95.2 |
| `DT-17` | Security-Audit & Vulnerability-Patching | FAIL | 0/1 | 0.407 | 46.516 | 88.8 |
| `DT-18` | Multi-File-Datenanalyse (CSV/JSONL/INI) | FAIL | 0/1 (cutoff) | 0.268 | 20.993 | 98.8 |
| `DT-19` | Multi-Kriterien- & Topologische Sortierung | FAIL | 0/1 (cutoff) | 0.266 | 20.489 | 101.3 |
| `DT-20` | Inhaltliches Config-/Preis-Diffing | PASS | 3/3 | 0.372 | 16.209 | 98.8 |
| `DT-21` | Verrauschte Rechnungs-/Bestell-Extraktion | PASS | 4/4 | 0.369 | 12.922 | 105.6 |
| `DT-22` | Deutsches Fach- & Technikdeutsch | PASS | 4/4 | 0.312 | 39.253 | 89.3 |
| `DT-23` | Vertrags-/SLA-Leseverständnis | FAIL | 0/1 (cutoff) | 0.39 | 21.847 | 95.4 |
| `DT-24` | i18n-Übersetzung & Platzhalter-Treue | PASS | 4/4 | 0.317 | 14.968 | 100.7 |
| `DT-25` | Langzeit-Chat-Gedächtnis (48k) | PASS | 5/5 | 25.514 | 74.753 | 62.6 |
| `DT-26` | 64k Dokument-Orientierung (Lost in the Middle) | PASS | 4/4 | 42.829 | 62.845 | 59.0 |
| `DT-27` | 100k Timeline- & Kausalketten-Rekonstruktion | PASS | 2/2 | 73.629 | 110.552 | 50.8 |
| `DT-28` | Deduktive Constraint-Logik | PASS | 1/1 | 1.806 | 9.243 | 108.4 |
| `DT-29` | Datums-, Zeitzonen- (DST) & Einheiten-Präzision | FAIL | 0/1 (cutoff) | 0.309 | 20.206 | 102.9 |
| `DT-30` | Mathematik-Abitur (Analysis, R^3, Stochastik) | PASS | 4/4 | 0.322 | 37.192 | 106.3 |
| `DT-31` | Physik-Abitur (Mechanik, E-Feld, Quanten) | PASS | 3/3 | 0.306 | 28.115 | 105.8 |
| `DT-32` | Chemie-, Biologie- & BWL-Abitur | PASS | 5/5 | 0.38 | 42.46 | 100.6 |
| `CS-01` | UI-Design & Product-Landingpage | PASS | 6/6 | 0.382 | 60.686 | 101.7 |
| `CS-02` | Hochauflösende SVG-Illustration | PASS | 6/6 | 0.318 | 48.95 | 103.2 |
| `CS-03` | Schach gegen Stockfish (Elo 1350) | FAIL | 0/1 (forfeit) | - | - | - |
| `CS-04` | Spielbares 2D-Mini-Game (Canvas + WebAudio) | PASS | 7/7 | 0.368 | 58.009 | 104.7 |
| `CS-05` | Interaktive Datenvisualisierung | PASS | 7/7 | 0.271 | 41.153 | 101.1 |
| `CS-06` | Prozedurales WebAudio-Sounddesign | PASS | 7/7 | 0.388 | 54.057 | 102.4 |
| `CS-07` | Echtzeit-WebGL-Shader / Generative Art | PASS | 7/7 | 0.354 | 52.003 | 99.3 |
| `CS-08` | Pointiertes Copywriting (DE) | FAIL | 0/1 (cutoff) | 0.312 | 11.087 | 95.0 |
