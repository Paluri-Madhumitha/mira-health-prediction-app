"""
predictor.py
A lightweight health-risk prediction model.

Approach: rule-based scoring using standard clinical reference ranges
for glucose, haemoglobin, and cholesterol. Each value is checked against
normal ranges and contributes a risk score. This is the same general
approach used in many real-world clinical decision-support tools before
they move to full statistical/ML models - it's explainable, fast, and
doesn't depend on an external API being online during a demo.

Reference ranges used (standard adult ranges):
- Glucose (fasting):      70-99 mg/dL is normal
- Haemoglobin:             13.5-17.5 g/dL (male), 12.0-15.5 g/dL (female) - we use a general 12-17 band
- Cholesterol (total):     under 200 mg/dL is desirable
"""


def predict_health_condition(glucose, haemoglobin, cholesterol):
    """
    Takes the three blood test values and returns a prediction string
    to be stored in the 'Remarks' field.
    """
    risk_points = 0
    findings = []

    # --- Glucose check ---
    if glucose < 70:
        risk_points += 1
        findings.append("Low glucose (possible hypoglycemia)")
    elif glucose > 125:
        risk_points += 2
        findings.append("High glucose (possible diabetes risk)")
    elif glucose > 99:
        risk_points += 1
        findings.append("Elevated glucose (prediabetes range)")

    # --- Haemoglobin check ---
    if haemoglobin < 12:
        risk_points += 2
        findings.append("Low haemoglobin (possible anemia)")
    elif haemoglobin > 17.5:
        risk_points += 1
        findings.append("High haemoglobin (monitor recommended)")

    # --- Cholesterol check ---
    if cholesterol > 240:
        risk_points += 2
        findings.append("High cholesterol (cardiovascular risk)")
    elif cholesterol > 200:
        risk_points += 1
        findings.append("Borderline high cholesterol")

    # --- Convert score into an overall remark ---
    if risk_points == 0:
        return "All values within normal range. Low health risk."
    elif risk_points <= 2:
        return "Mild risk indicators: " + "; ".join(findings) + ". Routine follow-up advised."
    else:
        return "Elevated risk indicators: " + "; ".join(findings) + ". Medical consultation recommended."
