from .format import format_invoice_line

def render_csv(rows: list[tuple[str, int, float]]) -> str:
    lines = ["line"]
    for sku, qty, price in rows:
        lines.append(format_invoice_line(sku, qty, price))
    return "\n".join(lines)
