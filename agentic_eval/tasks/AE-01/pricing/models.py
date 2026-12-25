from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Order:
    subtotal: Decimal
    discount_pct: Decimal = Decimal("0")
    coupon_amount: Decimal = Decimal("0")
    tax_rate: Decimal = Decimal("0.19")
