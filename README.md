# 📄 Intelligent Invoice Processing System (6C101)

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
INVOICE_PROCESSING_SYSTEM/
│
├── app.py
├── requirements.txt
│
├── models/
│ ├── risk_model.pkl
│ ├── priority_model.pkl
│ └── feature_columns.pkl
│
├── data/
│ └── runtime_invoices.csv
│
├── src/
│ ├── config.py
│ ├── invoice_processor.py
│ ├── ml/
│ └── validation/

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

