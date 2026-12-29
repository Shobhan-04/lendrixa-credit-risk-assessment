def test_metrics_returns_verified_holdout_report(make_client):
    client = make_client(default=None, threshold=None)

    response = client.get("/metrics")

    assert response.status_code == 200
    body = response.json()

    assert body["evaluation_type"] == "offline_holdout"
    assert body["test_samples"] == 6306
    assert body["non_default_samples"] == 4944
    assert body["default_samples"] == 1362
    assert body["threshold"] == 0.5040265555356491

    assert body["accuracy"] == 0.93720
    assert body["precision"] == 0.95225
    assert body["recall"] == 0.74670
    assert body["f1"] == 0.83704
    assert body["specificity"] == 0.98968
    assert body["balanced_accuracy"] == 0.86819

    assert body["confusion_matrix"] == {
        "true_negative": 4893,
        "false_positive": 51,
        "false_negative": 345,
        "true_positive": 1017,
    }

    assert body["f1_confidence_interval_95"] == {
        "lower": 0.82129,
        "upper": 0.85300,
    }
    assert body["recall_confidence_interval_95"] == {
        "lower": 0.72302,
        "upper": 0.76929,
    }


def test_metrics_available_when_prediction_is_gated(make_client):
    client = make_client(default=None, threshold=None)

    health = client.get("/health")
    metrics = client.get("/metrics")
    prediction = client.post("/predict", json={
        "person_age": 25,
        "person_income": 50000,
        "person_home_ownership": "RENT",
        "person_emp_length": 2,
        "loan_intent": "PERSONAL",
        "loan_grade": "C",
        "loan_amnt": 10000,
        "loan_int_rate": 12.5,
        "loan_percent_income": 0.2,
        "cb_person_default_on_file": "N",
        "cb_person_cred_hist_length": 3,
    })

    assert health.status_code == 200
    assert health.json()["prediction_available"] is False
    assert metrics.status_code == 200
    assert prediction.status_code == 503
