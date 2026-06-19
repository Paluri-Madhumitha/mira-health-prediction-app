"""
database.py
Handles all interaction with our SQLite database.
Keeping this separate from app.py is good practice — it means the UI
code doesn't need to know anything about SQL.
"""

import sqlite3

DB_NAME = "patients.db"


def get_connection():
    """Opens a connection to our SQLite database file."""
    return sqlite3.connect(DB_NAME)


def init_db():
    """Creates the patients table if it doesn't already exist.
    Called once when the app starts."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            dob TEXT NOT NULL,
            email TEXT NOT NULL,
            glucose REAL NOT NULL,
            haemoglobin REAL NOT NULL,
            cholesterol REAL NOT NULL,
            remarks TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_patient(full_name, dob, email, glucose, haemoglobin, cholesterol, remarks):
    """CREATE: Inserts a new patient record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO patients (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks))
    conn.commit()
    conn.close()


def get_all_patients():
    """READ: Returns every patient record, most recent first."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_patient(patient_id):
    """READ: Returns a single patient by id."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients WHERE id = ?", (patient_id,))
    row = cursor.fetchone()
    conn.close()
    return row


def update_patient(patient_id, full_name, dob, email, glucose, haemoglobin, cholesterol, remarks):
    """UPDATE: Edits an existing patient record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE patients
        SET full_name = ?, dob = ?, email = ?, glucose = ?, haemoglobin = ?, cholesterol = ?, remarks = ?
        WHERE id = ?
    """, (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks, patient_id))
    conn.commit()
    conn.close()


def delete_patient(patient_id):
    """DELETE: Removes a patient record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
    conn.commit()
    conn.close()
