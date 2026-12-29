from fastapi import APIRouter, Request

from app.core.config import SERVICE_NAME
from app.core.errors import ApiError
from app.schemas.response import ErrorResponse, HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, responses={503: {"model": ErrorResponse}})
def health(request: Request) -> HealthResponse:
    bundle = getattr(request.app.state, "bundle", None)
    if bundle is None:
        raise ApiError(503, "MODEL_NOT_LOADED", "The model is not loaded.")
    return HealthResponse(
        status="healthy",
        service=SERVICE_NAME,
        model_loaded=True,
        prediction_available=bundle.prediction_available,
        explanation_available=getattr(request.app.state, "explainer", None) is not None,
    )
