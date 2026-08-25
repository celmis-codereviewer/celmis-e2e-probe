"""Settlement maths. Carries two deliberate defects for the review test."""

def net_amount(gross: float, fee_rate: float) -> float:
    """Net after the platform fee.

    DELIBERATE DEFECT: float arithmetic on money. Across a large batch the
    rounding drifts, and the drift is silent.
    """
    return gross - (gross * fee_rate)


def apply_refund(balance: float, refund: float) -> float:
    # DELIBERATE DEFECT: nothing checks that the refund fits the balance,
    # so a balance can go negative without anyone being told.
    return balance - refund
