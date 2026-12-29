from fastapi.testclient import TestClient

from app.core.config import Settings, load_settings
from app.main import create_app
import pytest


def test_healthy_while_gated(make_client):
    response = make_client().get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy", "service": "Lendrixa Credit Risk API", "model_loaded": True,
        "prediction_available": False, "explanation_available": False,
    }


def test_not_loaded_is_not_healthy():
    client = TestClient(create_app(Settings()))  # no lifespan, so no model
    response = client.get("/health")
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "MODEL_NOT_LOADED"


def test_cors_allows_only_listed_origin(make_client):
    client = make_client()
    ok = client.get("/health", headers={"Origin": "http://localhost:3000"})
    other = client.get("/health", headers={"Origin": "https://evil.example"})
    assert ok.headers["access-control-allow-origin"] == "http://localhost:3000"
    assert "access-control-allow-origin" not in other.headers


def test_wildcard_origin_rejected(monkeypatch):
    monkeypatch.setenv("ALLOWED_ORIGINS", "*")
    with pytest.raises(ValueError):
        load_settings()


def test_production_has_no_default_origin(monkeypatch):
    monkeypatch.setenv("ENVIRONMENT", "production")
    monkeypatch.delenv("ALLOWED_ORIGINS", raising=False)
    assert load_settings().allowed_origins == ()
