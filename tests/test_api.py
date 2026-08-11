from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_prediction():
    response = client.post("/api/v1/risk/predict", json={
        "age": 30,
        "annual_income": 75000,
        "vehicle_age": 4,
        "claims_last_3_years": 1,
        "coverage_amount": 50000
    })
    assert response.status_code == 200
    assert "risk_score" in response.json()
