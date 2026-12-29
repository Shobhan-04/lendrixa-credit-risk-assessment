from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import explanation, health, metrics, prediction
from app.core.config import SERVICE_NAME, Settings, load_settings
from app.core.errors import register_error_handlers
from app.core.logging import configure_logging, log_requests, logger
from app.services.model_loader import load_bundle
from app.services.explanation_service import ExplanationService


def create_app(settings: Settings | None = None, loader=load_bundle) -> FastAPI:
    settings = settings or load_settings()
    configure_logging(settings.log_level)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.bundle = loader(settings.artifacts_dir)  # any failure aborts startup
        app.state.explainer = None
        logger.info("model_loaded prediction_available=%s", app.state.bundle.prediction_available)
        if app.state.bundle.prediction_available:
            try:
                app.state.explainer = ExplanationService(
                    app.state.bundle.model,
                    settings.artifacts_dir / "shap_background.csv",
                    app.state.bundle.release.default_class.value,
                )
            except Exception:
                logger.exception("explanation_service_initialization_failed")
        logger.info("explanation_available=%s", app.state.explainer is not None)
        yield
        app.state.bundle = None
        app.state.explainer = None

    app = FastAPI(title=SERVICE_NAME, version="0.1.0", lifespan=lifespan)
    register_error_handlers(app)
    app.middleware("http")(log_requests)
    app.add_middleware(  # added last so it wraps everything, including error responses
        CORSMiddleware,
        allow_origins=list(settings.allowed_origins),
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )
    app.include_router(health.router)
    app.include_router(prediction.router)
    app.include_router(explanation.router)
    app.include_router(metrics.router)
    return app


app = create_app()
