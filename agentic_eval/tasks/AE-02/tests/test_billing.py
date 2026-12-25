from billing import format_invoice_line
from billing.export_csv import render_csv
from billing.export_md import render_markdown

def test_legacy_call():
    assert format_invoice_line("A1", 2, 10.5) == "A1: 2 x 10.50 = 21.00 EUR"

def test_exports():
    assert "A1: 2 x 10.50 = 21.00 EUR" in render_csv([("A1", 2, 10.5)])
    assert "- A1: 2 x 10.50 = 21.00 EUR" in render_markdown([("A1", 2, 10.5)])
