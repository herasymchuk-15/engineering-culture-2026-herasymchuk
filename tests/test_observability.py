from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_response_includes_request_id_header():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers.get("X-Request-ID")


def test_metrics_returns_expected_fields():
    client.get("/health")
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "requests_total" in data and data["requests_total"] >= 1
    assert "errors_total" in data
    assert "status_codes" in data and "200" in data["status_codes"]
    assert "duration_ms_p95" in data
