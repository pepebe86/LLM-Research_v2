from decimal import Decimal, ROUND_HALF_UP

def round_money(value: Decimal) -> Decimal:
    # BUG: uses banker's rounding implicitly via default context instead of ROUND_HALF_UP
    return value.quantize(Decimal("0.01"))

def compute_tax(net_amount: Decimal, tax_rate: Decimal) -> Decimal:
    return round_money(net_amount * tax_rate)

def refund_gross(original_gross: Decimal, ratio: Decimal, tax_rate: Decimal) -> Decimal:
    # BUG: subtracts tax incorrectly instead of proportional gross refund with ROUND_HALF_UP
    return round_money(original_gross * ratio * (Decimal("1") - tax_rate))
