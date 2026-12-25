from decimal import Decimal
from pricing.models import Order
from pricing.calc import total_order
from pricing.tax import round_money, refund_gross

def test_pct_before_coupon():
    o = Order(subtotal=Decimal("100.00"), discount_pct=Decimal("0.10"), coupon_amount=Decimal("20.00"))
    res = total_order(o)
    assert res["net"] == Decimal("70.00")
    assert res["tax"] == Decimal("13.30")
    assert res["gross"] == Decimal("83.30")

def test_coupon_floor_zero():
    o = Order(subtotal=Decimal("50.00"), discount_pct=Decimal("0.50"), coupon_amount=Decimal("100.00"))
    res = total_order(o)
    assert res == {"net": Decimal("0.00"), "tax": Decimal("0.00"), "gross": Decimal("0.00")}

def test_round_half_up_exact():
    assert round_money(Decimal("1.005")) == Decimal("1.01")
    assert round_money(Decimal("2.345")) == Decimal("2.35")

def test_partial_refund_half():
    assert refund_gross(Decimal("119.00"), Decimal("0.5"), Decimal("0.19")) == Decimal("59.50")

def test_partial_refund_half_up():
    assert refund_gross(Decimal("10.01"), Decimal("0.5"), Decimal("0.19")) == Decimal("5.01")

def test_refund_bounds():
    assert refund_gross(Decimal("50.00"), Decimal("-0.2"), Decimal("0.19")) == Decimal("0.00")
    assert refund_gross(Decimal("50.00"), Decimal("1.5"), Decimal("0.19")) == Decimal("50.00")
