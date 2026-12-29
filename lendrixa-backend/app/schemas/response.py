from typing import Literal

from pydantic import BaseModel, ConfigDict


class HealthResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    status: Literal["healthy"]
    service: str
    model_loaded: bool
    prediction_available: bool
    explanation_available: bool


class PredictionResponse(BaseModel):
    default_probability: float
    default_prediction: Literal[0, 1]
    risk_label: Literal["High Risk", "Low Risk"]
    threshold: float
    warnings: list[str]


class ErrorItem(BaseModel):
    field: str
    message: str


class ErrorDetail(BaseModel):
    code: str
    message: str
    errors: list[ErrorItem]


class ErrorResponse(BaseModel):
    detail: ErrorDetail


class ConfusionMatrix(BaseModel):
    true_negative: int
    false_positive: int
    false_negative: int
    true_positive: int


class ConfidenceInterval(BaseModel):
    lower: float
    upper: float


class HoldoutMetricsResponse(BaseModel):
    evaluation_type: Literal["offline_holdout"]
    intended_use: str
    dataset: str
    dataset_sha256: str
    test_samples: int
    non_default_samples: int
    default_samples: int
    threshold: float
    threshold_objective: str
    accuracy: float
    precision: float
    recall: float
    f1: float
    specificity: float
    balanced_accuracy: float
    confusion_matrix: ConfusionMatrix
    f1_confidence_interval_95: ConfidenceInterval
    recall_confidence_interval_95: ConfidenceInterval
    limitations: list[str]
