import numpy as np
import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app
from app.services.model_loader import CANARY, ModelBundle, Release


class FakeModel:
    def __init__(self, probability=0.7):
        self.classes_ = np.array([0, 1])
        self.probability = probability
        self.calls = []

    def predict_proba(self, frame):
        self.calls.append(frame)
        return np.array([[1 - self.probability, self.probability]])


def make_release(default=None, threshold=None) -> Release:
    """Test-only approvals. They never touch artifacts/release.json."""
    return Release.model_validate({
        "model_sha256": "test",
        "default_class": {"value": default, "verified": default is not None,
                          "source": "test only" if default is not None else None},
        "threshold": {"value": threshold, "approved": threshold is not None,
                      "objective": "max_f1", "method": "test",
                      "dataset_sha256": "test", "approved_by": "test", "approved_on": "2026-01-01"},
    })


@pytest.fixture
def applicant():
    return dict(CANARY)


@pytest.fixture
def make_client():
    clients = []

    def build(model=None, default=None, threshold=None, origins=("http://localhost:3000",)):
        bundle = ModelBundle(model or FakeModel(), make_release(default, threshold))
        app = create_app(Settings(allowed_origins=origins), loader=lambda _: bundle)
        client = TestClient(app)
        client.__enter__()
        clients.append(client)
        return client

    yield build
    for client in clients:
        client.__exit__(None, None, None)
