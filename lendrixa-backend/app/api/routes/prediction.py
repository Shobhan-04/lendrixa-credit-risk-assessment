from fastapi import APIRouter, Request

from app.core.errors import ApiError
from app.schemas.prediction import LoanApplication
from app.schemas.response import ErrorResponse, PredictionResponse
from app.services import prediction_service

router = APIRouter()


@router.post(
    "/predict",
    response_model=PredictionResponse,
    responses={code: {"model": ErrorResponse} for code in (422, 500, 503)},
)
def predict(application: LoanApplication, request: Request) -> PredictionResponse:
    bundle = getattr(request.app.state, "bundle", None)
    if bundle is None:
        raise ApiError(503, "MODEL_NOT_LOADED", "The model is not loaded.")
    return prediction_service.predict(bundle, application)
