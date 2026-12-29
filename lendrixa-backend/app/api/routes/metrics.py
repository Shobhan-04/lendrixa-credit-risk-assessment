from fastapi import APIRouter

from app.schemas.response import (
    ConfidenceInterval,
    ConfusionMatrix,
    HoldoutMetricsResponse,
)

router = APIRouter()


@router.get("/metrics", response_model=HoldoutMetricsResponse)
def metrics() -> HoldoutMetricsResponse:
    """Return the verified offline holdout evaluation, not live performance."""
    return HoldoutMetricsResponse(
        evaluation_type="offline_holdout",
        intended_use="Portfolio demonstration and offline model evaluation only.",
        dataset="Kaggle laotse/credit-risk-dataset",
        dataset_sha256="b32fa6878cc21181e78cd91ceafeaaa0e48a830fab2acd8ba56fc8879124ab1b",
        test_samples=6306,
        non_default_samples=4944,
        default_samples=1362,
        threshold=0.5040265555356491,
        threshold_objective="max_f1 via nested cross-validation",
        accuracy=0.93720,
        precision=0.95225,
        recall=0.74670,
        f1=0.83704,
        specificity=0.98968,
        balanced_accuracy=0.86819,
        confusion_matrix=ConfusionMatrix(
            true_negative=4893,
            false_positive=51,
            false_negative=345,
            true_positive=1017,
        ),
        f1_confidence_interval_95=ConfidenceInterval(
            lower=0.82129,
            upper=0.85300,
        ),
        recall_confidence_interval_95=ConfidenceInterval(
            lower=0.72302,
            upper=0.76929,
        ),
        limitations=[
            "Metrics describe an offline holdout test set, not live production traffic.",
            "The dataset is historical and does not establish suitability for real lending decisions.",
            "The threshold optimizes F1 and does not encode real-world lending costs or policy.",
            "Performance may change under population shift or on new data.",
        ],
    )
