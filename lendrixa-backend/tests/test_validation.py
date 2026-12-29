import json

import pytest

from app.schemas.prediction import LoanApplication, input_warnings


@pytest.mark.parametrize("field,value", [
    ("person_age", 17), ("person_age", 121), ("person_age", "25"), ("person_age", 25.5),
    ("person_income", 0), ("person_income", 1e300), ("person_emp_length", -1),
    ("person_emp_length", 26), ("cb_person_cred_hist_length", 26), ("loan_amnt", -5),
    ("loan_int_rate", -0.1), ("loan_percent_income", -0.1), ("loan_grade", "Z"),
    ("person_home_ownership", "rent"), ("loan_intent", None),
    ("cb_person_default_on_file", "YES"),
])
def test_invalid_value_rejected(make_client, applicant, field, value):
    response = make_client().post("/predict", json={**applicant, field: value})
    assert response.status_code == 422
    assert field in [e["field"] for e in response.json()["detail"]["errors"]]


@pytest.mark.parametrize("token", ["NaN", "Infinity", "-Infinity"])
def test_non_finite_rejected(make_client, applicant, token):
    raw = json.dumps(applicant).replace("50000", token)
    response = make_client().post("/predict", content=raw, headers={"Content-Type": "application/json"})
    assert response.status_code == 422


def test_missing_extra_and_malformed(make_client, applicant):
    client = make_client()
    missing = {k: v for k, v in applicant.items() if k != "loan_amnt"}
    assert client.post("/predict", json=missing).status_code == 422
    assert client.post("/predict", json={**applicant, "extra": 1}).status_code == 422
    bad = client.post("/predict", content="{", headers={"Content-Type": "application/json"})
    assert bad.status_code == 422


def test_errors_do_not_echo_values(make_client, applicant):
    response = make_client().post("/predict", json={**applicant, "loan_grade": "SENSITIVE"})
    assert "SENSITIVE" not in response.text


def test_out_of_range_and_ratio_only_warn(applicant):
    values = {**applicant, "person_income": 2000.0, "loan_amnt": 90000.0,
              "loan_int_rate": 40.0, "loan_percent_income": 0.1}
    application = LoanApplication.model_validate(values)
    assert len(input_warnings(application)) == 4
    assert application.loan_percent_income == 0.1  # never corrected


def test_typical_and_rounded_to_zero_ratio_accepted(applicant):
    assert input_warnings(LoanApplication.model_validate(applicant)) == []
    small = {**applicant, "person_income": 1_000_000, "loan_amnt": 1000, "loan_percent_income": 0}
    LoanApplication.model_validate(small)


def test_extreme_accepted_values_reach_model(make_client, applicant):
    extreme = {**applicant, "person_income": 1e-9, "loan_amnt": 1e12, "loan_percent_income": 1e12}
    assert make_client(default=1, threshold=0.5).post("/predict", json=extreme).status_code == 200
