"""Real saved model. The test-only approval below is not a real threshold."""
import joblib
import numpy as np
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from app.core.config import BACKEND_DIR, Settings
from app.main import create_app
from app.schemas.prediction import FEATURE_NAMES
from app.services.model_loader import ModelBundle, load_bundle
from tests.conftest import make_release

ARTIFACTS = BACKEND_DIR / "artifacts"


def rows(count=300):
    rng = np.random.default_rng(0)
    for _ in range(count):
        income = float(rng.integers(4_000, 200_000))
        amount = float(rng.integers(500, 35_000))
        yield {
            "person_age": int(rng.integers(30, 70)), "person_income": income,
            "person_home_ownership": str(rng.choice(["RENT", "OWN", "MORTGAGE", "OTHER"])),
            "person_emp_length": float(rng.integers(0, 12)),
            "loan_intent": str(rng.choice(["PERSONAL", "EDUCATION", "MEDICAL", "VENTURE",
                                           "HOMEIMPROVEMENT", "DEBTCONSOLIDATION"])),
            "loan_grade": str(rng.choice(list("ABCDEFG"))), "loan_amnt": amount,
            "loan_int_rate": float(rng.uniform(5.42, 23.22)),
            "loan_percent_income": round(amount / income, 2),
            "cb_person_default_on_file": str(rng.choice(["N", "Y"])),
            "cb_person_cred_hist_length": int(rng.integers(2, 25)),
        }


def test_api_matches_direct_model_calls():
    data = list(rows())
    direct = joblib.load(ARTIFACTS / "credit_risk_model.pkl").predict_proba(
        pd.DataFrame(data, columns=list(FEATURE_NAMES)))[:, 1]
    loaded = load_bundle(ARTIFACTS)
    bundle = ModelBundle(loaded.model, make_release(default=1, threshold=0.5))
    with TestClient(create_app(Settings(), loader=lambda _: bundle)) as client:
        served = [client.post("/predict", json=r).json()["default_probability"] for r in data]
    assert served == pytest.approx(list(direct), abs=1e-6)


def test_real_app_uses_approved_release(applicant):
    bundle = load_bundle(ARTIFACTS)

    assert bundle.prediction_available is True
    expected_probability = float(
        bundle.model.predict_proba(pd.DataFrame(
            [applicant], columns=list(FEATURE_NAMES)
        ))[0, 1]
    )

    with TestClient(create_app(Settings())) as client:
        health = client.get("/health")
        assert health.status_code == 200
        assert health.json()["prediction_available"] is True

        response = client.post("/predict", json=applicant)
        assert response.status_code == 200

        result = response.json()
        assert result["default_probability"] == pytest.approx(
            expected_probability, abs=1e-6
        )
        assert result["threshold"] == pytest.approx(0.5040265555356491)
        assert result["default_prediction"] == int(
            expected_probability >= 0.5040265555356491
        )


def test_real_app_explanation_matches_prediction(applicant):
    with TestClient(create_app(Settings())) as client:
        health = client.get("/health").json()
        assert health["prediction_available"] is True
        assert health["explanation_available"] is True

        prediction = client.post("/predict", json=applicant)
        explanation = client.post("/explain", json=applicant)

    assert prediction.status_code == 200
    assert explanation.status_code == 200

    prediction_body = prediction.json()
    explanation_body = explanation.json()

    assert explanation_body["method"] == "SHAP PermutationExplainer"
    assert explanation_body["output_scale"] == "probability"
    assert explanation_body["target_class"] == 1
    assert explanation_body["output_value"] == pytest.approx(
        prediction_body["default_probability"], abs=1e-6
    )

    contributions = explanation_body["contributions"]
    assert len(contributions) == len(FEATURE_NAMES)
    assert {item["feature"] for item in contributions} == set(FEATURE_NAMES)
    assert all(np.isfinite(item["shap_value"]) for item in contributions)

    reconstructed = explanation_body["base_value"] + sum(
        item["shap_value"] for item in contributions
    )
    assert reconstructed == pytest.approx(
        explanation_body["output_value"], abs=1e-5
    )
    assert explanation_body["additivity_error"] <= 1e-5
