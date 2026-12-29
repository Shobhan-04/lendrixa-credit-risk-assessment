import pandas as pd

from app.core.errors import ApiError
from app.schemas.prediction import FEATURE_NAMES, LoanApplication, input_warnings
from app.schemas.response import PredictionResponse
from app.services.model_loader import ModelBundle


def predict(bundle: ModelBundle, application: LoanApplication) -> PredictionResponse:
    # Gate before touching the model, so no score is even computed.
    if not bundle.prediction_available:
        raise ApiError(
            503, "PREDICTION_UNAVAILABLE",
            "Predictions are disabled until the target class and threshold are approved.",
        )
    frame = pd.DataFrame([application.model_dump()], columns=list(FEATURE_NAMES))
    column = list(bundle.model.classes_).index(bundle.release.default_class.value)
    probability = float(bundle.model.predict_proba(frame)[0, column])
    threshold = bundle.release.threshold.value
    decision = int(probability >= threshold)
    return PredictionResponse(
        default_probability=probability,
        default_prediction=decision,
        risk_label="High Risk" if decision else "Low Risk",
        threshold=threshold,
        warnings=input_warnings(application),
    )
