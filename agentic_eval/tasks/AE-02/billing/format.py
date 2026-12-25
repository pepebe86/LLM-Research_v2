def format_invoice_line(sku: str, qty: int, unit_price: float) -> str:
    total = qty * unit_price
    return f"{sku}: {qty} x {unit_price:.2f} = {total:.2f} EUR"
