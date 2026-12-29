from tests.conftest import FakeModel


class StubExplainer:
    def explain(self, application):
        return {
            "method": "SHAP PermutationExplainer",
            "output_scale": "probability",
            "target_class": 1,
            "base_value": 0.2,
            "output_value": 0.7,
            "additivity_error": 0.0,
            "background_size": 50,
            "max_evals": 101,
            "contributions": [
                {
                    "feature": "person_income",
                    "feature_value": application.person_income,
                    "shap_value": 0.5,
                }
            ],
        }


def test_explanation_success(make_client, applicant):
    client = make_client(FakeModel(), default=1, threshold=0.5)
    client.app.state.explainer = StubExplainer()

    response = client.post("/explain", json=applicant)

    assert response.status_code == 200
    body = response.json()
    assert body["method"] == "SHAP PermutationExplainer"
    assert body["output_scale"] == "probability"
    assert body["target_class"] == 1
    assert body["output_value"] == 0.7
    assert body["additivity_error"] == 0.0
    assert body["contributions"][0]["feature"] == "person_income"
    assert body["contributions"][0]["feature_value"] == applicant["person_income"]


def test_explanation_unavailable_when_model_not_loaded():
    from fastapi.testclient import TestClient

    from app.core.config import Settings
    from app.main import create_app
    from app.services.model_loader import CANARY

    client = TestClient(create_app(Settings()))
    response = client.post("/explain", json=CANARY)

    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "MODEL_NOT_LOADED"


def test_explanation_unavailable_when_prediction_is_gated(make_client, applicant):
    client = make_client()
    client.app.state.explainer = StubExplainer()

    response = client.post("/explain", json=applicant)

    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "PREDICTION_UNAVAILABLE"


def test_explanation_unavailable_when_explainer_missing(make_client, applicant):
    client = make_client(FakeModel(), default=1, threshold=0.5)
    client.app.state.explainer = None

    response = client.post("/explain", json=applicant)

    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "EXPLANATION_UNAVAILABLE"


def test_explanation_rejects_invalid_input(make_client, applicant):
    client = make_client(FakeModel(), default=1, threshold=0.5)
    client.app.state.explainer = StubExplainer()
    invalid = {**applicant, "person_age": 17}

    response = client.post("/explain", json=invalid)

    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "VALIDATION_ERROR"


def test_explanation_hides_internal_errors(make_client, applicant):
    class BrokenExplainer:
        def explain(self, application):
            raise RuntimeError("secret /path/internal-model.pkl")

    client = make_client(FakeModel(), default=1, threshold=0.5)
    client.app.state.explainer = BrokenExplainer()

    response = client.post(
        "/explain",
        json=applicant,
        headers={"Origin": "http://localhost:3000"},
    )

    assert response.status_code == 500
    assert response.json()["detail"]["code"] == "EXPLANATION_FAILED"
    assert "secret" not in response.text
    assert "internal-model.pkl" not in response.text
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"
