import os
import re
import pdfplumber
import pandas as pd
from datetime import datetime
import numpy as np

from src.validation.duplicate_check import check_duplicate
from src.ml.model_loader import load_models
from src.ml.predict import predict_invoice
from src.config import RUNTIME_CSV


# ==========================================
# Extract Text Using pdfplumber
# ==========================================

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    return text


# ==========================================
# MAIN PROCESS FUNCTION
# ==========================================

def process_invoice(file_path):

    print("\n🔎 Extracting text using pdfplumber...")

    text_content = extract_text_from_pdf(file_path)
    text_content = re.sub(r"\s+", " ", text_content)

    print("\n--- Extracted Text Preview ---")
    print(text_content[:600])
    print("--------------------------------\n")

    # ==========================================
    # Invoice No
    # ==========================================

    invoice_match = re.search(
        r"Invoice\s*No\s*:\s*([A-Za-z0-9\/\-]+)",
        text_content,
        re.IGNORECASE
    )

    invoice_id = invoice_match.group(1) if invoice_match else "UNKNOWN_INVOICE"

    # ==========================================
    # Vendor ID
    # ==========================================

    vendor_match = re.search(
        r"Vendor\s*ID\s*:\s*(\d+)",
        text_content,
        re.IGNORECASE
    )

    vendor_id = int(vendor_match.group(1)) if vendor_match else 0

    # ==========================================
    # Vendor Name
    # ==========================================

    vendor_name_match = re.search(
        r"FROM\s*\(VENDOR\)\s*(.*?)\s*Vendor\s*ID",
        text_content,
        re.IGNORECASE
    )

    vendor_name = vendor_name_match.group(1).strip() if vendor_name_match else "Unknown Vendor"

    # ==========================================
    # Service Period
    # ==========================================

    start_match = re.search(
        r"Start\s*Date\s*:\s*(\d{2}/\d{2}/\d{4})",
        text_content,
        re.IGNORECASE
    )

    end_match = re.search(
        r"End\s*Date\s*:\s*(\d{2}/\d{2}/\d{4})",
        text_content,
        re.IGNORECASE
    )

    start_date = start_match.group(1) if start_match else None
    end_date = end_match.group(1) if end_match else None

    if start_date and end_date:
        start_dt = datetime.strptime(start_date, "%d/%m/%Y")
        end_dt = datetime.strptime(end_date, "%d/%m/%Y")
        billing_period_days = (end_dt - start_dt).days
    else:
        billing_period_days = 0

    # ==========================================
    # Grand Total
    # ==========================================

    total_match = re.search(
        r"Grand\s*Total\s*:\s*INR\s*([\d,]+\.?\d*)",
        text_content,
        re.IGNORECASE
    )

    total_gross_amount = float(total_match.group(1).replace(",", "")) if total_match else 0

    # ==========================================
    # Service Detection
    # ==========================================

    services = []

    if "Software Development" in text_content:
        services.append("Software Development")

    if "Cloud Services" in text_content:
        services.append("Cloud Services")

    if "IT Maintenance and Support" in text_content:
        services.append("IT Maintenance and Support")

    if "Cybersecurity Services" in text_content:
        services.append("Cybersecurity Services")

    if "Data and Analytics Services" in text_content:
        services.append("Data and Analytics Services")

    service_type = ", ".join(services)

    # ==========================================
    # Duplicate Check FIRST
    # ==========================================

    is_duplicate = check_duplicate(
        vendor_id,
        invoice_id,
        total_gross_amount
    )

    stamp_detected = 0
    signature_detected = 0

    if is_duplicate:
        validation_status = "Rejected - Duplicate"

    else:
        # TEXT-BASED VALIDATION (DEMO SAFE)

        has_signature_text = "Authorized Signature" in text_content
        has_stamp_text = "Company Seal" in text_content

        if has_signature_text and has_stamp_text:
            stamp_detected = 1
            signature_detected = 1
            validation_status = "Valid"
        else:
            stamp_detected = 0
            signature_detected = 0
            validation_status = "Rejected - Missing Stamp or Signature"

    # ==========================================
    # Prepare Raw Data
    # ==========================================

    raw_data = {
        "invoice_id": invoice_id,
        "vendor_id": vendor_id,
        "vendor_name": vendor_name,
        "service_type": service_type,
        "start_date": start_date,
        "end_date": end_date,
        "billing_period_days": billing_period_days,
        "total_gross_amount": total_gross_amount,
        "ocr_overall_confidence": 0.95
    }

    # ==========================================
    # ML Prediction (ONLY IF VALID)
    # ==========================================

    derived = {
        "historical_avg_amount": 0,
        "deviation_percent": 0,
        "billing_intensity": 0,
        "high_value_flag": 0,
        "vendor_invoice_count": 0
    }

    risk_pred = "Not Evaluated"
    priority_pred = "Not Evaluated"

    if validation_status == "Valid":

        risk_model, priority_model, feature_columns = load_models()

        result = predict_invoice(
            raw_data,
            risk_model,
            priority_model,
            feature_columns
        )

        derived.update(result)

        risk_pred = result["risk_prediction"]
        priority_pred = result["priority_prediction"]

        # Rule-Based Override
        override_triggered = False

        deviation_percent = result.get("deviation_percent", 0)
        high_value_flag = result.get("high_value_flag", 0)

        if deviation_percent >= 3:
            override_triggered = True
        elif high_value_flag == 1 and deviation_percent >= 2:
            override_triggered = True

        if override_triggered:
            risk_pred = "High"
            priority_pred = "High"

    # ==========================================
    # Save Runtime Record
    # ==========================================

    record = {**raw_data, **derived}
    record.update({
        "is_duplicate_exact": is_duplicate,
        "stamp_detected": stamp_detected,
        "signature_detected": signature_detected,
        "validation_status": validation_status,
        "risk_prediction": risk_pred,
        "priority_prediction": priority_pred
    })

    if not is_duplicate:

        df = pd.DataFrame([record])

        if os.path.exists(RUNTIME_CSV):
            existing_df = pd.read_csv(RUNTIME_CSV)
            df = df.reindex(columns=existing_df.columns)
            df.to_csv(RUNTIME_CSV, mode="a", header=False, index=False)
        else:
            df.to_csv(RUNTIME_CSV, index=False)

    return record