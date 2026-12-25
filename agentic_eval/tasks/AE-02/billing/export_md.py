from .format import format_invoice_line

def render_markdown(rows: list[tuple[str, int, float]]) -> str:
    return "\n".join(f"- {format_invoice_line(sku, qty, price)}" for sku, qty, price in rows)
