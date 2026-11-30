
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

cliente_ejemplo = {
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

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_predict_logistic_regression():
    response = client.post(
        "/predict?modelo=logistic_regression",
        json=cliente_ejemplo
    )
    assert response.status_code == 200
    assert "prediccion" in response.json()
    assert "probabilidad_churn" in response.json()

def test_predict_random_forest():
    response = client.post(
        "/predict?modelo=random_forest",
        json=cliente_ejemplo
    )
    assert response.status_code == 200
    assert "prediccion" in response.json()

def test_invalid_model():
    response = client.post(
        "/predict?modelo=modelo_inexistente",
        json=cliente_ejemplo
    )
    assert response.status_code == 400
