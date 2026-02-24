import pandas as pd
import numpy as np
import os
from src.config import CLEANED_DATA_PATH, RUNTIME_CSV


# ==========================================
# 1️⃣ Calculate Historical Vendor Stats
# ==========================================

def calculate_vendor_stats(vendor_id, total_gross_amount):

    cleaned_df = pd.read_csv(CLEANED_DATA_PATH)

    runtime_df = pd.DataFrame()
    if os.path.exists(RUNTIME_CSV):
        runtime_df = pd.read_csv(RUNTIME_CSV)

    cleaned_vendor = cleaned_df[cleaned_df["vendor_id"] == vendor_id]

    runtime_vendor = pd.DataFrame()
    if not runtime_df.empty and "vendor_id" in runtime_df.columns:
        runtime_vendor = runtime_df[runtime_df["vendor_id"] == vendor_id]

    # NEW VENDOR
    if cleaned_vendor.empty and runtime_vendor.empty:
        return total_gross_amount, 1

    amounts = []

    if not cleaned_vendor.empty:
        amounts.extend(cleaned_vendor["total_gross_amount"].tolist())

    if not runtime_vendor.empty:
        amounts.extend(runtime_vendor["total_gross_amount"].tolist())

    historical_avg = np.mean(amounts)
    vendor_count = len(amounts) + 1

    return historical_avg, vendor_count


# ==========================================
# 2️⃣ Multi-Service Encoding
# ==========================================

def encode_services(service_type, feature_columns):

    service_flags = {col: 0 for col in feature_columns if col.startswith("is_")}

    services = [s.strip().lower() for s in service_type.split(",") if s.strip()]

    for service in services:
        col_name = "is_" + service.replace(" ", "_").replace("&", "and")
        if col_name in service_flags:
            service_flags[col_name] = 1

    return service_flags


# ==========================================
# 3️⃣ Main Prediction Function
# ==========================================

def predict_invoice(raw_data, risk_model, priority_model, feature_columns):

    vendor_id = raw_data["vendor_id"]
    total_gross_amount = raw_data["total_gross_amount"]
    billing_period_days = raw_data["billing_period_days"]
    ocr_conf = raw_data["ocr_overall_confidence"]
    service_type = raw_data["service_type"]

    # Historical
    historical_avg, vendor_count = calculate_vendor_stats(
        vendor_id,
        total_gross_amount
    )

    # Derived features
    deviation_percent = (
        (total_gross_amount - historical_avg)
        / (historical_avg + 1)
    )

    billing_intensity = (
        total_gross_amount / (billing_period_days + 1)
    )

    high_value_flag = 1 if total_gross_amount > historical_avg * 1.5 else 0

    # Service encoding
    service_flags = encode_services(service_type, feature_columns)

    # Feature dictionary
    features = {
        "billing_period_days": billing_period_days,
        "total_gross_amount": total_gross_amount,
        "historical_avg_amount": historical_avg,
        "deviation_percent": deviation_percent,
        "billing_intensity": billing_intensity,
        "high_value_flag": high_value_flag,
        "vendor_invoice_count": vendor_count,
        "ocr_overall_confidence": ocr_conf
    }

    features.update(service_flags)

    # Arrange in trained order
    ordered_features = {col: features.get(col, 0) for col in feature_columns}

    df = pd.DataFrame([ordered_features])

    # Predict
    risk_pred = risk_model.predict(df)[0]
    priority_pred = priority_model.predict(df)[0]

    priority_label = "High" if priority_pred == 1 else "Normal"

    return {
        "historical_avg_amount": historical_avg,
        "deviation_percent": deviation_percent,
        "billing_intensity": billing_intensity,
        "high_value_flag": high_value_flag,
        "vendor_invoice_count": vendor_count,
        "risk_prediction": risk_pred,
        "priority_prediction": priority_label
    }
