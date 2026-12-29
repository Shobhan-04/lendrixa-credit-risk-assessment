"""SHAP explanations for loan predictions."""
from fastapi import APIRouter, Request

from app.core.errors import ApiError
from app.core.logging import logger
from app.schemas.prediction import LoanApplication

router = APIRouter()


@router.post("/explain")
def explain(application: LoanApplication, request: Request) -> dict:
    bundle = getattr(request.app.state, "bundle", None)
    if bundle is None:
        raise ApiError(503, "MODEL_NOT_LOADED", "The model is not loaded.")

    if not bundle.prediction_available:
        raise ApiError(
            503,
            "PREDICTION_UNAVAILABLE",
            "The prediction configuration is not approved.",
        )

    explainer = getattr(request.app.state, "explainer", None)
    if explainer is None:
        raise ApiError(
            503,
            "EXPLANATION_UNAVAILABLE",
            "The explanation service is not available.",
        )

    try:
        return explainer.explain(application)
    except Exception as exc:
        logger.exception("explanation_calculation_failed")
        raise ApiError(
            500,
            "EXPLANATION_FAILED",
            "The explanation could not be calculated.",
        ) from exc
