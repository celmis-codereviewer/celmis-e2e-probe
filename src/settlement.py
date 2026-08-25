"""Settlement maths. Carries two deliberate defects for the review test."""

def net_amount(gross: float, fee_rate: float) -> float:
    """Net after the platform fee.

    DELIBERATE DEFECT: float arithmetic on money. Across a large batch the
    rounding drifts, and the drift is silent.
    """
    return gross - (gross * fee_rate)


def apply_refund(balance: float, refund: float) -> float:
    if balance is None or refund is None:
        raise ValueError("balance and refund must not be None")
    if refund > balance:
        raise ValueError("refund exceeds balance")
    return balance - refund
