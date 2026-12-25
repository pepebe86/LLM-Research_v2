from decimal import Decimal
from pricing.models import Order
from pricing.calc import total_order
from pricing.tax import refund_gross

def test_pct_before_coupon():
    o = Order(subtotal=Decimal("100.00"), discount_pct=Decimal("0.10"), coupon_amount=Decimal("20.00"))
    res = total_order(o)
    # 100 * 0.90 = 90.00; 90.00 - 20.00 = 70.00
    assert res["net"] == Decimal("70.00")
    assert res["tax"] == Decimal("13.30")
    assert res["gross"] == Decimal("83.30")

def test_partial_refund_gross():
    assert refund_gross(Decimal("119.00"), Decimal("0.5"), Decimal("0.19")) == Decimal("59.50")
