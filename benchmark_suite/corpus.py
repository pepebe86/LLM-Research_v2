"""EU Cellar corpus downloader, local cache, and DT-26/DT-27 prompt builders."""

from __future__ import annotations

import html
import re
import urllib.request
from pathlib import Path

CACHE_DIR = Path(__file__).resolve().parent.parent / "data" / "corpus_cache"


def fetch_celex_text(celex_id: str, lang: str = "de", timeout_s: int = 30) -> str:
    """Fetch official EU regulation plain text via Cellar content negotiation and cache locally."""
    norm_lang = "en" if lang.lower() == "en" else "de"
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE_DIR / f"{celex_id}_{norm_lang}.txt"
    if cache_file.exists() and cache_file.stat().st_size > 10_000:
        return cache_file.read_text(encoding="utf-8")

    url = f"https://publications.europa.eu/resource/celex/{celex_id}"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/xhtml+xml, text/html",
            "Accept-Language": norm_lang,
            "User-Agent": "LLM-Research-Benchmark/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        raw = resp.read().decode("utf-8", errors="replace")

    # Preserve paragraph breaks while stripping XHTML tags
    cleaned = re.sub(r"</(p|div|li|tr|h[1-6])>", "\n", raw, flags=re.IGNORECASE)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html.unescape(cleaned)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in cleaned.splitlines()]
    text = "\n".join(ln for ln in lines if ln)
    cache_file.write_text(text, encoding="utf-8")
    return text


def _inject_at_fraction(text: str, insertions: list[tuple[float, str]]) -> str:
    """Insert marker snippets cleanly at newline boundaries near fractional positions."""
    if not text:
        return "\n".join(snippet for _, snippet in insertions)
    chunks: list[str] = []
    cursor = 0
    for frac, snippet in sorted(insertions, key=lambda x: x[0]):
        target = max(cursor, min(len(text), int(len(text) * frac)))
        nl = text.find("\n", target)
        cut = nl + 1 if nl != -1 else target
        chunks.append(text[cursor:cut])
        chunks.append(f"\n\n{snippet}\n\n")
        cursor = cut
    chunks.append(text[cursor:])
    return "".join(chunks)


def build_dt26_prompt(lang: str = "de") -> str:
    """Build ~64k-token Lost-in-the-Middle prompt using Regulation (EU) 2025/40 (PPWR)."""
    full_text = fetch_celex_text("32025R0040", lang=lang)
    # ~64k tokens ≈ 256,000 characters
    haystack = full_text[:256_000]

    if lang == "en":
        insertions = [
            (0.10, "[TECH-APPENDIX 10%] Gateway protocol specification: QUIC-v2. Preliminary rollout target: 2026-09-10."),
            (0.50, "[AUDIT-NOTE 50%] Internal compliance audit verification code: AURORA-742."),
            (0.90, "[AMENDMENT 90%] Binding schedule update: final_rollout_date is irrevocably moved to 2026-10-03; max_timeout_ms is set to 450 ms."),
        ]
        doc = _inject_at_fraction(haystack, insertions)
        return (
            "Read the following ~64k-token corpus (Regulation (EU) 2025/40 excerpt with embedded technical appendix notes) "
            "and extract the four verified parameters strictly as JSON (no markdown, no explanation):\n"
            '{"gateway_protocol": str, "final_rollout_date": "YYYY-MM-DD", "audit_code": str, "max_timeout_ms": int}\n\n'
            f"--- CORPUS START ---\n{doc}\n--- CORPUS END ---"
        )

    insertions = [
        (0.10, "[TECH-ANHANG 10 %] Gateway-Protokoll-Spezifikation: QUIC-v2. Vorläufiger Rollout-Termin: 2026-09-10."),
        (0.50, "[AUDIT-VERMERK 50 %] Interner Compliance-Audit-Prüfcode: AURORA-742."),
        (0.90, "[NACHTRAG 90 %] Verbindliche Terminänderung: final_rollout_date wird verbindlich auf 2026-10-03 verschoben; max_timeout_ms beträgt 450 ms."),
    ]
    doc = _inject_at_fraction(haystack, insertions)
    return (
        "Lies den folgenden ~64k-Token-Korpus (Auszug Verordnung (EU) 2025/40 inkl. eingebetteter Technik-Vermerke) "
        "und extrahiere die vier verifizierten Parameter strikt als JSON (kein Markdown, keine Erklärung):\n"
        '{"gateway_protocol": str, "final_rollout_date": "YYYY-MM-DD", "audit_code": str, "max_timeout_ms": int}\n\n'
        f"--- KORPUS START ---\n{doc}\n--- KORPUS ENDE ---"
    )


def build_dt27_prompt(lang: str = "de") -> str:
    """Build ~100k-token Timeline Reconstruction prompt using Regulation (EU) 2025/327 (EHDS)."""
    full_text = fetch_celex_text("32025R0327", lang=lang)
    # ~98k-100k tokens ≈ 392,000 characters
    haystack = full_text[:392_000]

    # Out-of-order chronological events E1..E6:
    # True chronological order: E4 (08:15) -> E2 (09:40) -> E6 (11:05) -> E1 (13:20) -> E5 (15:50) -> E3 (17:10)
    # Root event: E4 (caused_by: null)
    if lang == "en":
        insertions = [
            (0.08, "[INCIDENT-LOG] Event E1 | timestamp: 2026-06-14T13:20:00Z | caused_by: E6 | summary: Replica lag exceeded 30s."),
            (0.24, "[INCIDENT-LOG] Event E5 | timestamp: 2026-06-14T15:50:00Z | caused_by: E1 | summary: Read-only failover triggered."),
            (0.42, "[INCIDENT-LOG] Event E2 | timestamp: 2026-06-14T09:40:00Z | caused_by: E4 | summary: Connection pool saturation on shard-02."),
            (0.59, "[INCIDENT-LOG] Event E3 | timestamp: 2026-06-14T17:10:00Z | caused_by: E5 | summary: Automated rollback completed."),
            (0.76, "[INCIDENT-LOG] Event E4 | timestamp: 2026-06-14T08:15:00Z | caused_by: null | summary: Misconfigured index migration started."),
            (0.91, "[INCIDENT-LOG] Event E6 | timestamp: 2026-06-14T11:05:00Z | caused_by: E2 | summary: Primary write queue stalled."),
        ]
        doc = _inject_at_fraction(haystack, insertions)
        return (
            "Read the following ~100k-token corpus (Regulation (EU) 2025/327 with 6 out-of-order INCIDENT-LOG entries E1–E6) "
            "and reconstruct the exact chronological timeline (oldest to newest) plus the root_event.\n"
            'Output strictly JSON where "timeline" contains ONLY the bare event IDs (e.g. ["E4", "E2", ...], no descriptions or timestamps): '
            '{"timeline": ["E...", ...], "root_event": "E..."}\n\n'
            f"--- CORPUS START ---\n{doc}\n--- CORPUS END ---"
        )

    insertions = [
        (0.08, "[INCIDENT-LOG] Ereignis E1 | Zeitstempel: 2026-06-14T13:20:00Z | caused_by: E6 | Kurzinfo: Replica-Lag über 30s."),
        (0.24, "[INCIDENT-LOG] Ereignis E5 | Zeitstempel: 2026-06-14T15:50:00Z | caused_by: E1 | Kurzinfo: Read-Only-Failover ausgelöst."),
        (0.42, "[INCIDENT-LOG] Ereignis E2 | Zeitstempel: 2026-06-14T09:40:00Z | caused_by: E4 | Kurzinfo: Connection-Pool auf Shard-02 erschöpft."),
        (0.59, "[INCIDENT-LOG] Ereignis E3 | Zeitstempel: 2026-06-14T17:10:00Z | caused_by: E5 | Kurzinfo: Automatischer Rollback abgeschlossen."),
        (0.76, "[INCIDENT-LOG] Ereignis E4 | Zeitstempel: 2026-06-14T08:15:00Z | caused_by: null | Kurzinfo: Fehlerhafte Index-Migration gestartet."),
        (0.91, "[INCIDENT-LOG] Ereignis E6 | Zeitstempel: 2026-06-14T11:05:00Z | caused_by: E2 | Kurzinfo: Primäre Write-Queue blockiert."),
    ]
    doc = _inject_at_fraction(haystack, insertions)
    return (
        "Lies den folgenden ~100k-Token-Korpus (Verordnung (EU) 2025/327 mit 6 nicht-chronologisch verstreuten INCIDENT-LOG-Einträgen E1–E6) "
        "und rekonstruiere die exakte chronologische Reihenfolge (ältestes zuerst) sowie das root_event.\n"
        'Gib strikt JSON aus, wobei "timeline" ausschließlich die reinen Event-IDs enthält (z. B. ["E4", "E2", ...], ohne Beschreibungen oder Zeitstempel): '
        '{"timeline": ["E...", ...], "root_event": "E..."}\n\n'
        f"--- KORPUS START ---\n{doc}\n--- KORPUS ENDE ---"
    )
