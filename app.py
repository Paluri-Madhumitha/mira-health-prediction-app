"""
app.py
Main Streamlit application.

Run with:  streamlit run app.py

This file is the UI layer. It uses database.py for storage and
predictor.py for the AI/ML health prediction. Keeping these separate
makes the code easier to read, test, and maintain.
"""

import re
from datetime import date

import streamlit as st

import database as db
import predictor

# Create the database table on first run
db.init_db()

st.set_page_config(page_title="MIRA Health Prediction App", layout="wide")
st.title("🏥 MIRA - Health Prediction Application")
st.caption("Patient blood test tracking with AI-based health risk prediction")

# ---------- Validation helpers ----------

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"


def is_valid_email(email):
    return re.match(EMAIL_REGEX, email) is not None


def validate_inputs(full_name, dob, email, glucose, haemoglobin, cholesterol):
    """Returns a list of error messages. Empty list means everything is valid."""
    errors = []

    if not full_name.strip():
        errors.append("Full Name cannot be empty.")

    if dob > date.today():
        errors.append("Date of Birth cannot be in the future.")

    if not is_valid_email(email):
        errors.append("Email address format is invalid.")

    # Numeric fields - Streamlit's number_input already forces numeric values,
    # but we still guard against unrealistic / blank values
    for label, value in [("Glucose", glucose), ("Haemoglobin", haemoglobin), ("Cholesterol", cholesterol)]:
        if value is None or value <= 0:
            errors.append(f"{label} must be a positive number.")

    return errors


# ---------- Sidebar: Add new patient ----------

st.sidebar.header("➕ Add New Patient Record")

with st.sidebar.form("add_patient_form", clear_on_submit=True):
    full_name = st.text_input("Full Name")
    dob = st.date_input("Date of Birth", min_value=date(1900, 1, 1), max_value=date.today())
    email = st.text_input("Email Address")
    glucose = st.number_input("Glucose (mg/dL)", min_value=0.0, step=0.1)
    haemoglobin = st.number_input("Haemoglobin (g/dL)", min_value=0.0, step=0.1)
    cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=0.0, step=0.1)

    submitted = st.form_submit_button("Save Record")

    if submitted:
        errors = validate_inputs(full_name, dob, email, glucose, haemoglobin, cholesterol)
        if errors:
            for e in errors:
                st.error(e)
        else:
            # This is the AI/ML integration step: once data is valid,
            # we run it through our prediction model and store the result.
            remarks = predictor.predict_health_condition(glucose, haemoglobin, cholesterol)
            db.add_patient(full_name, str(dob), email, glucose, haemoglobin, cholesterol, remarks)
            st.success(f"Record saved for {full_name}. Prediction: {remarks}")

# ---------- Main area: View, Update, Delete ----------

st.header("📋 Patient Records")

records = db.get_all_patients()

if not records:
    st.info("No patient records yet. Add one from the sidebar to get started.")
else:
    for row in records:
        (pid, name, dob_val, email_val, glucose_val, haemoglobin_val, cholesterol_val, remarks_val) = row

        with st.expander(f"{name}  |  DOB: {dob_val}  |  ID: {pid}"):
            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**Email:** {email_val}")
                st.write(f"**Glucose:** {glucose_val} mg/dL")
                st.write(f"**Haemoglobin:** {haemoglobin_val} g/dL")
                st.write(f"**Cholesterol:** {cholesterol_val} mg/dL")
                st.write(f"**Remarks (AI-generated):** {remarks_val}")

            with col2:
                st.markdown("**Edit this record**")
                with st.form(f"edit_form_{pid}"):
                    new_name = st.text_input("Full Name", value=name, key=f"name_{pid}")
                    new_dob = st.date_input(
                        "Date of Birth",
                        value=date.fromisoformat(dob_val),
                        min_value=date(1900, 1, 1),
                        max_value=date.today(),
                        key=f"dob_{pid}",
                    )
                    new_email = st.text_input("Email", value=email_val, key=f"email_{pid}")
                    new_glucose = st.number_input("Glucose", value=float(glucose_val), key=f"glucose_{pid}")
                    new_haemoglobin = st.number_input("Haemoglobin", value=float(haemoglobin_val), key=f"hb_{pid}")
                    new_cholesterol = st.number_input("Cholesterol", value=float(cholesterol_val), key=f"chol_{pid}")

                    update_col, delete_col = st.columns(2)
                    update_clicked = update_col.form_submit_button("Update")
                    delete_clicked = delete_col.form_submit_button("Delete", type="secondary")

                    if update_clicked:
                        errors = validate_inputs(new_name, new_dob, new_email, new_glucose, new_haemoglobin, new_cholesterol)
                        if errors:
                            for e in errors:
                                st.error(e)
                        else:
                            new_remarks = predictor.predict_health_condition(new_glucose, new_haemoglobin, new_cholesterol)
                            db.update_patient(pid, new_name, str(new_dob), new_email, new_glucose, new_haemoglobin, new_cholesterol, new_remarks)
                            st.success("Record updated.")
                            st.rerun()

                    if delete_clicked:
                        db.delete_patient(pid)
                        st.warning("Record deleted.")
                        st.rerun()
