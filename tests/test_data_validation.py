import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from data_validation import validate_customer_data


cliente_valido = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 12,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "DSL",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 70.35,
    "TotalCharges": 844.20
}


def test_valid_customer_data():
    assert validate_customer_data(cliente_valido.copy()) == []


def test_negative_tenure():
    data = cliente_valido.copy()
    data["tenure"] = -5
    assert "tenure cannot be negative" in validate_customer_data(data)


def test_missing_contract_field():
    data = cliente_valido.copy()
    del data["Contract"]
    errors = validate_customer_data(data)
    assert any("Contract" in error for error in errors)


def test_null_monthly_charges():
    data = cliente_valido.copy()
    data["MonthlyCharges"] = None
    errors = validate_customer_data(data)
    assert any("Null values" in error for error in errors)
