# 📄 Intelligent Invoice Processing System 

An AI-powered end-to-end Intelligent Invoice Processing System built using Python, Machine Learning, OCR, and Streamlit.

This project automates invoice validation, duplicate detection, risk prediction, and priority classification with dashboard monitoring.

---

## 🚀 Project Overview

This system performs:

- 📥 Invoice PDF Upload
- 🔎 OCR Text Extraction (pdfplumber)
- 🛡 Duplicate Detection
- 🏷 Stamp & Signature Validation
- 🤖 ML-Based Risk Prediction (Low / High)
- ⚡ ML-Based Priority Prediction (Normal / High)
- 💾 Runtime Data Storage
- 📊 Power BI Dashboard Monitoring
- 🌐 Streamlit Web Interface

---

## 🧠 Machine Learning Models

- **Risk Model:** HistGradientBoostingClassifier  
  - Labels: Low / High  

- **Priority Model:** HistGradientBoostingClassifier  
  - Labels: Normal / High  

Models are trained using leakage-safe feature engineering.

---

## 📂 Project Structure
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/app.py
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/main.py
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/requirements.txt

INTELLIGENT-INVOICE-PROCESSING-SYSTEM/models/risk_model.pkl
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/models/priority_model.pkl
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/models/feature_columns.pkl

INTELLIGENT-INVOICE-PROCESSING-SYSTEM/data/runtime_invoices.csv
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/data/invoices_cleaned.csv

INTELLIGENT-INVOICE-PROCESSING-SYSTEM/src/config.py
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/src/invoice_processor.py

INTELLIGENT-INVOICE-PROCESSING-SYSTEM/src/ml/model_loader.py
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/src/ml/predict.py

INTELLIGENT-INVOICE-PROCESSING-SYSTEM/src/validation/duplicate_check.py
INTELLIGENT-INVOICE-PROCESSING-SYSTEM/src/validation/stamp_signature_check.py

INTELLIGENT-INVOICE-PROCESSING-SYSTEM/sample_invoices/

---

## ⚙️ How It Works

1. Upload Invoice PDF
2. OCR extracts text
3. System validates invoice
4. ML predicts risk & priority (if valid)
5. Invoice stored in runtime dataset
6. Power BI dashboard updates on refresh

---

## 🌐 Web Application (Streamlit)

Run locally:
streamlit run app.py


The app allows:
- Invoice upload
- Real-time processing
- Instant result display

---

## 📊 Dashboard

Power BI dashboard visualizes:

- Total Invoices
- Valid vs Rejected
- Risk Distribution
- Priority Distribution
- Vendor Monitoring

---

## 🔐 Validation Logic

- Duplicate Invoice Check
- Stamp Detection
- Signature Detection
- Rule-Based Risk Override

---

## 🛠 Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- pdfplumber
- Power BI

---

## 🎯 Academic Project

Industrial Project – II  
Semester 6  
BSc IT (Data Science)

---

## 👨‍💻 Developed By

Yash Prajapati  

