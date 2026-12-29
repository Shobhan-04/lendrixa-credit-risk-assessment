import pytest

from app.schemas.prediction import FEATURE_NAMES
from tests.conftest import FakeModel


@pytest.mark.parametrize("default,threshold", [(None, None), (1, None), (None, 0.5)])
def test_gate_returns_no_score(make_client, applicant, default, threshold):
    model = FakeModel()
    response = make_client(model, default, threshold).post("/predict", json=applicant)
    assert response.status_code == 503
    assert set(response.json()) == {"detail"}
    assert response.json()["detail"]["code"] == "PREDICTION_UNAVAILABLE"
    assert model.calls == []


@pytest.mark.parametrize("probability,expected", [(0.4999, 0), (0.5, 1), (0.9, 1)])
def test_threshold_boundary(make_client, applicant, probability, expected):
    body = make_client(FakeModel(probability), 1, 0.5).post("/predict", json=applicant).json()
    assert body["default_prediction"] == expected
    assert body["risk_label"] == ("High Risk" if expected else "Low Risk")


@pytest.mark.parametrize("default,expected", [(1, 0.7), (0, 0.3)])
def test_probability_follows_configured_class(make_client, applicant, default, expected):
    body = make_client(FakeModel(0.7), default, 0.5).post("/predict", json=applicant).json()
    assert body["default_probability"] == pytest.approx(expected)


def test_feature_order_and_values_preserved(make_client, applicant):
    model = FakeModel()
    make_client(model, 1, 0.5).post("/predict", json=dict(reversed(list(applicant.items()))))
    frame = model.calls[0]
    assert list(frame.columns) == list(FEATURE_NAMES)
    assert frame.iloc[0].to_dict() == applicant


def test_unexpected_error_is_hidden(make_client, applicant):
    class Broken(FakeModel):
        def predict_proba(self, frame):
            raise RuntimeError("secret /path/model.pkl")

    response = make_client(Broken(), 1, 0.5).post(
        "/predict", json=applicant, headers={"Origin": "http://localhost:3000"})
    assert response.status_code == 500
    assert "secret" not in response.text
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"
