"""All 8 creative showcase tests (CS-01 to CS-08) with technical gates and artifact helpers."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

from benchmark_suite.schema import (
    CreativeCase,
    EvalResult,
    check_cutoff,
    extract_all_code_blocks,
    extract_code_block,
    extract_json_object,
)


def _extract_html(content: str) -> str:
    html = extract_code_block(content, "html")
    if html:
        return html
    m = re.search(r"(<!DOCTYPE\s+html.*</html>)", content, flags=re.DOTALL | re.IGNORECASE)
    return m.group(1).strip() if m else content.strip()


def _has_external_cdn(html: str) -> bool:
    return bool(re.search(r'(?:src|href)\s*=\s*["\']https?://', html, flags=re.IGNORECASE))


def _js_syntax_ok(html: str) -> bool:
    """Validate all inline JS <script> blocks with `node --check` when node is installed."""
    node = shutil.which("node")
    if not node:
        return True
    scripts = re.findall(r"<script([^>]*)>(.*?)</script>", html, flags=re.DOTALL | re.IGNORECASE)
    if not scripts:
        return False
    for attrs, body in scripts:
        m = re.search(r'type\s*=\s*["\']([^"\']+)["\']', attrs, flags=re.IGNORECASE)
        stype = m.group(1).lower() if m else ""
        if stype not in ("", "text/javascript", "application/javascript", "module"):
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
            tf.write(body)
            tmp_path = tf.name
        try:
            proc = subprocess.run([node, "--check", tmp_path], capture_output=True, text=True, timeout=5)
            if proc.returncode != 0:
                return False
        finally:
            Path(tmp_path).unlink(missing_ok=True)
    return True


def _eval_cs01(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    html = _extract_html(content)
    low = html.lower()
    checks = {
        "doctype": "<!doctype html>" in low,
        "end_html": "</html>" in low,
        "no_cdn": not _has_external_cdn(html),
        "table_and_script": "<table" in low and "<script" in low,
        "localbench_title": "localbench" in low,
        "js_syntax": _js_syntax_ok(html),
    }
    n = sum(checks.values())
    return EvalResult(n == len(checks), f"{n}/{len(checks)}", f"Checks: {checks}")


def _eval_cs02(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    blocks = extract_all_code_blocks(content)
    svg_code = ""
    for lang, code in blocks:
        if lang == "svg" or (not svg_code and "<svg" in code.lower()):
            svg_code = code
            break
    if not svg_code and "<svg" in content.lower():
        m = re.search(r"(<svg[\s\S]*?</svg>)", content, flags=re.IGNORECASE)
        if m:
            svg_code = m.group(1)

    checks = {
        "valid_xml": False,
        "has_viewbox": False,
        "rich_geometry": False,
        "defs_effects": False,
        "grouped_layers": False,
        "self_contained": False,
    }
    details_info = ""
    if svg_code:
        try:
            root = ET.fromstring(svg_code)
            checks["valid_xml"] = root.tag.lower().endswith("svg")
            checks["has_viewbox"] = any(k.lower() == "viewbox" for k in root.attrib)
            primitives = ("path", "rect", "circle", "ellipse", "polygon", "polyline", "line")
            geom_count = sum(1 for el in root.iter() if el.tag.split("}")[-1].lower() in primitives)
            defs_count = sum(
                1 for el in root.iter()
                if el.tag.split("}")[-1].lower() in ("lineargradient", "radialgradient", "filter")
            )
            group_count = sum(1 for el in root.iter() if el.tag.split("}")[-1].lower() == "g")
            low = svg_code.lower()
            low_no_ns = (
                low.replace("http://www.w3.org/2000/svg", "")
                .replace("http://www.w3.org/1999/xlink", "")
            )
            checks["rich_geometry"] = geom_count >= 25
            checks["defs_effects"] = defs_count >= 2
            checks["grouped_layers"] = group_count >= 2
            checks["self_contained"] = (
                "http://" not in low_no_ns and "https://" not in low_no_ns and "<image" not in low_no_ns
            )
            details_info = f"geom={geom_count}, defs={defs_count}, groups={group_count}"
        except ET.ParseError as exc:
            details_info = f"xml_err={exc}"

    n = sum(checks.values())
    return EvalResult(n == len(checks), f"{n}/{len(checks)}", f"{checks} ({details_info})")


def _eval_cs04(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    html = _extract_html(content)
    low = html.lower()
    checks = {
        "doctype": "<!doctype html>" in low,
        "end_html": "</html>" in low,
        "canvas": "<canvas" in low,
        "raf_loop": "requestanimationframe" in low,
        "webaudio": "audiocontext" in low or "webkitaudiocontext" in low,
        "no_cdn": not _has_external_cdn(html),
        "js_syntax": _js_syntax_ok(html),
    }
    n = sum(checks.values())
    return EvalResult(n == len(checks), f"{n}/{len(checks)}", f"Checks: {checks}")


def _eval_cs05(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    html = _extract_html(content)
    low = html.lower()
    checks = {
        "doctype": "<!doctype html>" in low,
        "end_html": "</html>" in low,
        "svg": "<svg" in low,
        "all_models": all(k in html for k in ("111", "118", "68", "15")),
        "hover_or_tooltip": any(k in low for k in ("mouseover", "mouseenter", "mousemove", "tooltip")),
        "no_cdn": not _has_external_cdn(html),
        "js_syntax": _js_syntax_ok(html),
    }
    n = sum(checks.values())
    return EvalResult(n == len(checks), f"{n}/{len(checks)}", f"Checks: {checks}")


def _eval_cs06(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    html = _extract_html(content)
    low = html.lower()
    checks = {
        "doctype": "<!doctype html>" in low,
        "end_html": "</html>" in low,
        "audiocontext": "audiocontext" in low,
        "analyser": "createanalyser" in low,
        "canvas": "<canvas" in low,
        "no_cdn": not _has_external_cdn(html),
        "js_syntax": _js_syntax_ok(html),
    }
    n = sum(checks.values())
    return EvalResult(n == len(checks), f"{n}/{len(checks)}", f"Checks: {checks}")


def _eval_cs07(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    html = _extract_html(content)
    low = html.lower()
    checks = {
        "doctype": "<!doctype html>" in low,
        "end_html": "</html>" in low,
        "canvas": "<canvas" in low,
        "shader_or_flow": ("webgl2" in low or "webgl" in low or "getcontext('2d')" in low or 'getcontext("2d")' in low),
        "sliders": 'type="range"' in low or "type='range'" in low,
        "no_cdn": not _has_external_cdn(html),
        "js_syntax": _js_syntax_ok(html),
    }
    n = sum(checks.values())
    return EvalResult(n == len(checks), f"{n}/{len(checks)}", f"Checks: {checks}")


def _eval_cs08(content: str, meta: dict) -> EvalResult:
    if cut := check_cutoff(content, meta):
        return cut
    words = re.findall(r"\b[\wÄÖÜäöüß-]+\b", content)
    wc = len(words)
    low = content.lower()
    banned = ["revolutionär", "game-changer", "gamechanger", "bahnbrechend", "ki-zeitalter", "revolutionary", "groundbreaking", "ai era"]
    hits = [b for b in banned if b in low]
    ok = (140 <= wc <= 220) and not hits
    return EvalResult(ok, "1/1" if ok else "0/1", f"word_count={wc}, banned_hits={hits}")


def run_chess_match(
    call_fn: Callable[[list[dict], int], dict],
    elo: int = 1350,
    max_plies: int = 120,
    include_legal_moves: bool = True,
) -> dict:
    """Play a full chess game (LLM=White vs Stockfish=Black) and return PGN + metrics."""
    try:
        import chess
        import chess.engine
        import chess.pgn
    except ImportError:
        return {"skipped": True, "reason": "python-chess not installed (pip install python-chess)"}

    sf_path = shutil.which("stockfish")
    if not sf_path:
        return {"skipped": True, "reason": "stockfish binary not found (brew install stockfish)"}

    board = chess.Board()
    game = chess.pgn.Game()
    game.headers["White"] = "LLM"
    game.headers["Black"] = f"Stockfish-{elo}"
    node = game

    illegal_attempts = 0
    total_llm_moves = 0
    total_credits = 0.0
    acpl_samples: list[int] = []

    engine = chess.engine.SimpleEngine.popen_uci(sf_path)
    try:
        engine.configure({"UCI_LimitStrength": True, "UCI_Elo": elo})
        while not board.is_game_over(claim_draw=True) and board.ply() < max_plies:
            if board.turn == chess.WHITE:
                legal_uci = [m.uci() for m in board.legal_moves]
                pgn_moves = " ".join(m.uci() for m in board.move_stack)
                legal_hint = f"\nLegal moves (UCI): {', '.join(legal_uci)}" if include_legal_moves else ""
                prompt = (
                    f"Current board FEN: {board.fen()}\n"
                    f"Move history (UCI): {pgn_moves or '(start)'}{legal_hint}\n"
                    'Return exclusively JSON: {"move": "<uci_or_san>", "plan": "<short 1-sentence reason>"}'
                )
                chosen_move = None
                for attempt in range(3):
                    resp = call_fn([{"role": "user", "content": prompt}], 512)
                    total_credits += float((resp.get("usage") or {}).get("credits") or 0.0)
                    obj = extract_json_object(resp.get("content", ""))
                    raw_mv = str((obj or {}).get("move", "")).strip()
                    try:
                        mv = board.parse_san(raw_mv) if raw_mv not in legal_uci else chess.Move.from_uci(raw_mv)
                        if mv in board.legal_moves:
                            chosen_move = mv
                            break
                    except ValueError:
                        pass
                    illegal_attempts += 1
                    prompt += f"\nInvalid move '{raw_mv}'. Pick a strictly legal move."

                if chosen_move is None:
                    game.headers["Result"] = "0-1"
                    return {
                        "skipped": False,
                        "passed": False,
                        "score": "0/1 (forfeit)",
                        "details": f"3 consecutive illegal move attempts at ply {board.ply()}",
                        "illegal_attempts": illegal_attempts,
                        "pgn": str(game),
                    }

                # Evaluate centipawn loss using unconstrained brief search
                info_before = engine.analyse(board, chess.engine.Limit(depth=10))
                board.push(chosen_move)
                info_after = engine.analyse(board, chess.engine.Limit(depth=10))
                s_before = info_before["score"].white().score(mate_score=10_000)
                s_after = info_after["score"].white().score(mate_score=10_000)
                if s_before is not None and s_after is not None:
                    acpl_samples.append(max(0, s_before - s_after))
                node = node.add_variation(chosen_move)
                total_llm_moves += 1
            else:
                res = engine.play(board, chess.engine.Limit(time=0.1))
                board.push(res.move)
                node = node.add_variation(res.move)

        result_str = board.result(claim_draw=True)
        game.headers["Result"] = result_str
        acpl = round(sum(acpl_samples) / len(acpl_samples), 1) if acpl_samples else None
        return {
            "skipped": False,
            "passed": illegal_attempts == 0,
            "score": f"Result {result_str} | ACPL={acpl} | illegal={illegal_attempts}",
            "details": f"Plies={board.ply()}, LLM moves={total_llm_moves}, ACPL={acpl}, illegal={illegal_attempts}",
            "result": result_str,
            "acpl": acpl,
            "illegal_attempts": illegal_attempts,
            "usage": {"credits": round(total_credits, 4)},
            "pgn": str(game),
        }
    finally:
        engine.quit()


def save_creative_artifacts(case: CreativeCase, content: str, out_dir: Path) -> list[str]:
    """Save viewable HTML / SVG / PixelArt preview artifacts for showcase inspection."""
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[str] = []
    if case.kind == "html":
        html = _extract_html(content)
        target = out_dir / f"{case.case_id}.html"
        target.write_text(html, encoding="utf-8")
        saved.append(str(target))
    elif case.kind == "svg":
        blocks = extract_all_code_blocks(content)
        svg_code = ""
        for lang, code in blocks:
            if lang == "svg" or "<svg" in code.lower():
                svg_code = code
                break
        if not svg_code and "<svg" in content.lower():
            m = re.search(r"(<svg[\s\S]*?</svg>)", content, flags=re.IGNORECASE)
            if m:
                svg_code = m.group(1)
        if svg_code:
            p = out_dir / f"{case.case_id}.svg"
            p.write_text(svg_code, encoding="utf-8")
            saved.append(str(p))
    elif case.kind == "text":
        p = out_dir / f"{case.case_id}.txt"
        p.write_text(content, encoding="utf-8")
        saved.append(str(p))
    return saved


CREATIVE_CASES: dict[str, CreativeCase] = {
    "CS-01": CreativeCase(
        case_id="CS-01",
        title_de="UI-Design & Product-Landingpage",
        title_en="UI Design & Product Landing Page",
        max_tokens=12288,
        kind="html",
        prompt_de=(
            "Erstelle eine vollständige, eigenständige Single-File-HTML-Seite (`<!DOCTYPE html>`) ohne externe CDNs "
            'für ein lokales KI-Benchmark-Cockpit namens **„LocalBench Studio“**. Dunkles, präzises Lab-Design '
            "(Deep Charcoal + warmes Amber/Smaragd), Hero-Bereich, 3 KPI-Karten, interaktive Filter-Tabelle mit Sortierung "
            "und ein responsives Layout für Desktop & Mobile. Gib ausschließlich den vollständigen ```html```-Code aus."
        ),
        prompt_en=(
            "Create a complete, self-contained single-file HTML page (`<!DOCTYPE html>`) with zero external CDNs "
            'for a local AI benchmark cockpit named **"LocalBench Studio"**. Use a refined dark lab aesthetic '
            "(deep charcoal + warm amber/emerald accents), a hero section, 3 KPI cards, an interactive sortable/filterable table, "
            "and responsive desktop/mobile layout. Output only the complete ```html``` code."
        ),
        gate_evaluator=_eval_cs01,
    ),
    "CS-02": CreativeCase(
        case_id="CS-02",
        title_de="Hochauflösende SVG-Illustration",
        title_en="High-Detail SVG Illustration",
        max_tokens=12288,
        kind="svg",
        prompt_de=(
            'Erstelle eine detailreiche, eigenständige Vektor-Illustration als einzelnen ```svg```-Codeblock '
            '(`viewBox="0 0 1200 750"`, `xmlns="http://www.w3.org/2000/svg"`).\n'
            "Motiv-Impuls (mit vollem kreativem Freiraum bei Stil, Perspektive, Farbpalette und Komposition): "
            "Eine nächtliche KI-Forschungswerkstatt — eine kompakte Workstation auf einem Werk- oder Schreibtisch, "
            "ein autonomer Labor-Roboter oder holografischer Rechenkern, feine Kabel-/Datenverbindungen und ein "
            "großes Atelierfenster mit Blick auf eine nächtliche Skyline oder einen Sternenhimmel.\n"
            "Qualitäts- und Strukturvorgaben:\n"
            "- Sauberes Layering mit mehreren `<g>`-Ebenen (Hintergrund, Mittelgrund, Vordergrund, Lichtstimmung).\n"
            "- Mindestens 25 ausgearbeitete Vektor-Primitives (`<path>`, `<polygon>`, `<rect>`, `<circle>`, etc.) mit feinen Details.\n"
            "- Mindestens 2 `<defs>`-Effekte (`<linearGradient>`, `<radialGradient>` oder `<filter>` für Lichtschein/Tiefe).\n"
            "- Keine externen URLs und kein eingebettetes `<image>`."
        ),
        prompt_en=(
            'Create a detailed, self-contained vector illustration as a single ```svg``` code block '
            '(`viewBox="0 0 1200 750"`, `xmlns="http://www.w3.org/2000/svg"`).\n'
            "Creative brief (with full artistic freedom in style, perspective, color palette, and composition): "
            "A nocturnal AI research workshop — a compact workstation on a workbench or desk, an autonomous lab "
            "robot or holographic compute core, subtle cabling/data conduits, and a large studio window overlooking "
            "a night skyline or starry sky.\n"
            "Quality & structure requirements:\n"
            "- Clean layering using multiple `<g>` groups (background, midground, foreground, lighting).\n"
            "- At least 25 crafted vector primitives (`<path>`, `<polygon>`, `<rect>`, `<circle>`, etc.) with fine detail.\n"
            "- At least 2 `<defs>` effects (`<linearGradient>`, `<radialGradient>`, or `<filter>` for glow/depth).\n"
            "- No external URLs and no embedded `<image>` elements."
        ),
        gate_evaluator=_eval_cs02,
    ),
    "CS-03": CreativeCase(
        case_id="CS-03",
        title_de="Schach gegen Stockfish (Elo 1350)",
        title_en="Chess vs. Stockfish (Elo 1350)",
        max_tokens=512,
        kind="chess",
        prompt_de="Interaktive Schachpartie gegen Stockfish (Elo 1350).",
        prompt_en="Interactive chess match against Stockfish (Elo 1350).",
        gate_evaluator=lambda c, m: EvalResult(True, "1/1", "Handled by match loop"),
        extra={"elo": 1350, "max_plies": 120},
    ),
    "CS-04": CreativeCase(
        case_id="CS-04",
        title_de="Spielbares 2D-Mini-Game (Canvas + WebAudio)",
        title_en="Playable 2D Mini-Game (Canvas + WebAudio)",
        max_tokens=12288,
        kind="html",
        prompt_de=(
            'Baue ein komplett spielbares 2D-Arcade-Spiel („Neon Asteroid Defender“) in einer einzigen HTML-Datei (`<!DOCTYPE html>`) '
            "ohne externe Assets: HTML5 `<canvas>`, 60-FPS-`requestAnimationFrame`-Loop, Tastatursteuerung (Pfeiltasten/WASD + Leertaste), "
            "Partikeleffekte bei Treffern, dezente WebAudio-Soundeffekte, Startscreen, Punktestand und Game-Over-Restart. "
            "Gib ausschließlich den vollständigen ```html```-Code aus."
        ),
        prompt_en=(
            'Build a fully playable 2D arcade game "Neon Asteroid Defender" in a single self-contained HTML file (`<!DOCTYPE html>`) '
            "with zero external assets: HTML5 `<canvas>`, 60 FPS `requestAnimationFrame` loop, keyboard controls (arrows/WASD + Space), "
            "particle effects, subtle WebAudio SFX, start screen, score, and game-over restart. Output only the complete ```html``` code."
        ),
        gate_evaluator=_eval_cs04,
    ),
    "CS-05": CreativeCase(
        case_id="CS-05",
        title_de="Interaktive Datenvisualisierung",
        title_en="Interactive Data Visualization",
        max_tokens=8192,
        kind="html",
        prompt_de=(
            'Visualisiere diesen Datensatz (`[{model:"A", tok_s:111, ram:22, score:90.7}, '
            '{model:"B", tok_s:118, ram:34, score:90.8}, {model:"C", tok_s:68, ram:74, score:93.3}, '
            '{model:"D", tok_s:15, ram:21, score:94.3}]`) als interaktives SVG-Scatter-/Bubble-Diagramm in einer Single-File-HTML-Datei '
            "ohne externe CDNs (X = Speed, Y = Score, Bubble-Größe = RAM, Hover-Tooltip, Achsenbeschriftung, Highlight des Pareto-Optimums). "
            "Gib ausschließlich den vollständigen ```html```-Code aus."
        ),
        prompt_en=(
            'Visualize this dataset (`[{model:"A", tok_s:111, ram:22, score:90.7}, '
            '{model:"B", tok_s:118, ram:34, score:90.8}, {model:"C", tok_s:68, ram:74, score:93.3}, '
            '{model:"D", tok_s:15, ram:21, score:94.3}]`) as an interactive SVG scatter/bubble chart in a single self-contained HTML file '
            "with zero external CDNs (X = Speed, Y = Score, bubble size = RAM, hover tooltip, axis labels, Pareto frontier highlight). "
            "Output only the complete ```html``` code."
        ),
        gate_evaluator=_eval_cs05,
    ),
    "CS-06": CreativeCase(
        case_id="CS-06",
        title_de="Prozedurales WebAudio-Sounddesign",
        title_en="Procedural WebAudio Synthesizer",
        max_tokens=8192,
        kind="html",
        prompt_de=(
            "Erstelle eine Single-File-HTML-Anwendung (`<!DOCTYPE html>`) ohne externe Assets mit einem prozeduralen "
            "16-Step-Synthwave-Sequencer (Bassline + Arpeggio + Kick/Snare) über die reine WebAudio-API (keine MP3/WAV-Dateien), "
            "Play/Stop-Button, BPM-Regler (`90–140`) und Echtzeit-Oszilloskop über `AnalyserNode` auf `<canvas>`. "
            "Gib ausschließlich den vollständigen ```html```-Code aus."
        ),
        prompt_en=(
            "Create a single-file HTML application (`<!DOCTYPE html>`) with zero external assets featuring a procedural "
            "16-step synthwave sequencer (bassline + arpeggio + kick/snare) using pure WebAudio API (no MP3/WAV files), "
            "Play/Stop button, BPM slider (`90–140`), and a real-time oscilloscope via `AnalyserNode` on `<canvas>`. "
            "Output only the complete ```html``` code."
        ),
        gate_evaluator=_eval_cs06,
    ),
    "CS-07": CreativeCase(
        case_id="CS-07",
        title_de="Echtzeit-WebGL-Shader / Generative Art",
        title_en="Real-Time WebGL Shader / Generative Art",
        max_tokens=8192,
        kind="html",
        prompt_de=(
            "Schreibe eine Single-File-HTML-Seite (`<!DOCTYPE html>`) ohne externe CDNs mit einem vollflächigen "
            "WebGL2-Fragment-Shader (alternativ 2D-Flowfield-Canvas), der eine organische, flüssige Plasma-/Raymarching-Landschaft "
            "in Smaragdgrün und Gold rendert, inklusive Live-Slidern (`<input type=\"range\">`) für Geschwindigkeit und Komplexität "
            "sowie FPS-Anzeige. Gib ausschließlich den vollständigen ```html```-Code aus."
        ),
        prompt_en=(
            "Write a single-file HTML page (`<!DOCTYPE html>`) with zero external CDNs featuring a full-viewport "
            "WebGL2 fragment shader (or 2D flowfield canvas) rendering an organic, fluid plasma/raymarching landscape "
            "in emerald green and gold, including live `<input type=\"range\">` sliders for speed and complexity plus an FPS counter. "
            "Output only the complete ```html``` code."
        ),
        gate_evaluator=_eval_cs07,
    ),
    "CS-08": CreativeCase(
        case_id="CS-08",
        title_de="Pointiertes Copywriting (DE)",
        title_en="Concise Engineering Copywriting (EN)",
        max_tokens=1024,
        kind="text",
        prompt_de=(
            "Schreibe einen 150–200 Wörter langen Launch-Text für ein lokales LLM-Benchmark-Portal. "
            "Vorgabe: nüchterner, faktenbasierter Ingenieurs-Ton (wie ein guter Systemarchitekt), "
            "**ohne** Marketing-Buzzwords („revolutionär“, „Game-Changer“, „Bahnbrechend“, „KI-Zeitalter“)."
        ),
        prompt_en=(
            "Write a 150–200 word launch blurb for a local LLM benchmark portal. "
            "Tone: dry, factual engineering voice (like a senior systems architect), "
            '**strictly zero** marketing buzzwords ("revolutionary", "game-changer", "groundbreaking", "AI era").'
        ),
        gate_evaluator=_eval_cs08,
    ),
}
