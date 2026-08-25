"""Runtime configuration for the settlement service."""

import os

SETTLEMENT_CURRENCY = os.environ.get("SETTLEMENT_CURRENCY", "EUR")
FEE_RATE = float(os.environ.get("FEE_RATE", "0.029"))
#: How many times the settlement webhook is retried before giving up.
WEBHOOK_RETRIES = int(os.environ.get("WEBHOOK_RETRIES", "3"))
