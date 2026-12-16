# tests/test_health.py

"""
Purpose : Prove the app boots and answers, so CI catches a broken deploy before Render does.

Contents :

* function(test_health_returns_ok) : /health returns 200 and status ok

"""

from fastapi.testclient import TestClient

from app.main import app


# test_health_returns_ok
def test_health_returns_ok() -> None:
    """Call /health and check the response."""

    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
