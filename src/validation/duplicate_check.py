import os
import pandas as pd
from src.config import RUNTIME_CSV


def check_duplicate(vendor_id, invoice_id, total_amount):

    if not os.path.exists(RUNTIME_CSV):
        return 0

    df = pd.read_csv(RUNTIME_CSV)

    if df.empty:
        return 0

    # Strict duplicate check using invoice_id + vendor_id
    duplicate = df[
        (df["invoice_id"] == invoice_id) &
        (df["vendor_id"] == vendor_id)
    ]

    if not duplicate.empty:
        return 1

    return 0
