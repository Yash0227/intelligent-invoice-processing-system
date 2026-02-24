import streamlit as st
import tempfile
import os

from src.invoice_processor import process_invoice

# ==============================
# Page Config
# ==============================

st.set_page_config(
    page_title="Intelligent Invoice Processing System",
    page_icon="📄",
    layout="centered"
)

st.title("📄 Intelligent Invoice Processing System")
st.markdown("Upload an invoice PDF to process and predict risk & priority.")

st.divider()

# ==============================
# File Upload Section
# ==============================

uploaded_file = st.file_uploader(
    "Upload Invoice (PDF only)",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("🚀 Process Invoice"):

        with st.spinner("Processing invoice... Please wait..."):

            try:
                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                    tmp_file.write(uploaded_file.read())
                    temp_file_path = tmp_file.name

                # Call your existing backend function
                result = process_invoice(temp_file_path)

                # Remove temp file
                os.remove(temp_file_path)

                st.success("✅ Invoice Processed Successfully!")

                st.divider()

                # ==============================
                # Display Basic Info
                # ==============================

                st.subheader("📌 Invoice Details")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Invoice ID:**", result.get("invoice_id"))
                    st.write("**Vendor ID:**", result.get("vendor_id"))
                    st.write("**Vendor Name:**", result.get("vendor_name"))

                with col2:
                    st.write("**Total Amount (INR):**", result.get("total_gross_amount"))
                    st.write("**Billing Period (Days):**", result.get("billing_period_days"))

                st.divider()

                # ==============================
                # Validation Status
                # ==============================

                st.subheader("🛡 Validation Status")

                validation_status = result.get("validation_status")

                if "Valid" in validation_status:
                    st.success(f"Status: {validation_status}")
                else:
                    st.error(f"Status: {validation_status}")

                # ==============================
                # ML Predictions (If Valid)
                # ==============================

                if validation_status == "Valid":

                    st.divider()
                    st.subheader("🤖 ML Prediction Results")

                    risk = result.get("risk_prediction")
                    priority = result.get("priority_prediction")

                    col3, col4 = st.columns(2)

                    with col3:
                        if risk == "High":
                            st.error(f"Risk Level: {risk}")
                        else:
                            st.success(f"Risk Level: {risk}")

                    with col4:
                        if priority == "High":
                            st.warning(f"Priority Level: {priority}")
                        else:
                            st.info(f"Priority Level: {priority}")

                    st.divider()

                    # Summary Message
                    st.subheader("📢 Summary")

                    if risk == "High":
                        st.error("High risk invoice detected. Immediate review recommended.")
                    elif priority == "High":
                        st.warning("High priority invoice. Fast processing recommended.")
                    else:
                        st.success("Invoice processed successfully. No anomaly detected.")

                else:
                    st.info("ML prediction skipped due to validation failure.")

            except Exception as e:
                st.error(f"❌ Error occurred: {e}")