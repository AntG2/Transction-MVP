import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "transaction-intelligence"}


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Transaction Intelligence MVP API"}


def test_score_endpoint():
    test_request = {
        "user_id": "user123",
        "amount": 100.0,
        "merchant": "Test Store",
        "mcc": "5411",
        "lat": 40.7128,
        "lon": -74.0060,
        "device_id": "device123"
    }

    response = client.post("/score", json=test_request)
    assert response.status_code == 200

    data = response.json()
    assert "risk_score" in data
    assert "rule_hits" in data
    assert "reasons" in data
    assert "action" in data
    assert isinstance(data["risk_score"], float)
    assert isinstance(data["rule_hits"], list)
    assert isinstance(data["reasons"], list)
    assert data["action"] in ["approve", "review", "decline"]