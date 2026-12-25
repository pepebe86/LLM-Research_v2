from decimal import Decimal
from .models import Order
from .tax import compute_tax, round_money

def total_order(order: Order) -> dict[str, Decimal]:
    # BUG 1: subtracts fixed coupon BEFORE percentage discount (spec requires pct first, then coupon)
    # BUG 2: does not clamp net total at Decimal("0.00")
    after_coupon = order.subtotal - order.coupon_amount
    net = round_money(after_coupon * (Decimal("1") - order.discount_pct))
    tax = compute_tax(net, order.tax_rate)
    gross = round_money(net + tax)
    return {"net": net, "tax": tax, "gross": gross}
