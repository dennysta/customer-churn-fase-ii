REQUIRED_FIELDS = [
    "gender", "SeniorCitizen", "Partner", "Dependents",
    "tenure", "PhoneService", "MultipleLines", "InternetService",
    "OnlineSecurity", "OnlineBackup", "DeviceProtection",
    "TechSupport", "StreamingTV", "StreamingMovies",
    "Contract", "PaperlessBilling", "PaymentMethod",
    "MonthlyCharges", "TotalCharges"
]

def validate_customer_data(data):
    errors = []

    missing = [field for field in REQUIRED_FIELDS if field not in data]

    if missing:
        errors.append(f"Missing required fields: {missing}")

    if any(value is None for value in data.values()):
        errors.append("Null values are not allowed")

    if "tenure" in data:
        if not isinstance(data["tenure"], (int, float)):
            errors.append("tenure must be numeric")
        elif data["tenure"] < 0:
            errors.append("tenure cannot be negative")

    if "SeniorCitizen" in data:
        if data["SeniorCitizen"] not in (0, 1):
            errors.append("SeniorCitizen must be 0 or 1")

    for field in ["MonthlyCharges", "TotalCharges"]:
        if field in data:
            if not isinstance(data[field], (int, float)):
                errors.append(f"{field} must be numeric")
            elif data[field] < 0:
                errors.append(f"{field} cannot be negative")

    return errors
