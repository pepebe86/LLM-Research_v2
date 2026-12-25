from billing import format_invoice_line, InvoiceItem
from billing.models import InvoiceItem as ModelItem
from billing.export_csv import render_csv
from billing.export_md import render_markdown

def test_reexport_identity():
    assert InvoiceItem is ModelItem

def test_item_currency():
    item = InvoiceItem(sku="B2", qty=3, unit_price=5.0, currency="USD")
    assert format_invoice_line(item) == "B2: 3 x 5.00 = 15.00 USD"

def test_legacy_and_default_currency():
    assert format_invoice_line("A1", 2, 10.5) == "A1: 2 x 10.50 = 21.00 EUR"
    assert format_invoice_line("A1", 2, 10.5, currency="CHF") == "A1: 2 x 10.50 = 21.00 CHF"

def test_csv_mixed_and_items():
    items = [InvoiceItem("X", 1, 9.99, "GBP")]
    assert "X: 1 x 9.99 = 9.99 GBP" in render_csv(items)
    assert "A1: 2 x 10.00 = 20.00 EUR" in render_csv([("A1", 2, 10.0)])

def test_md_items():
    items = [InvoiceItem("Z", 4, 2.5, "EUR")]
    assert render_markdown(items) == "- Z: 4 x 2.50 = 10.00 EUR"
