"""Request logging. Never logs bodies, query strings or probabilities."""
import logging
import time
import uuid

from fastapi import Request

from app.core.errors import error_response

logger = logging.getLogger("lendrixa")


def configure_logging(level: str) -> None:
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(handler)
    logger.setLevel(level)


async def log_requests(request: Request, call_next):
    request_id = uuid.uuid4().hex[:12]
    start = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception as exc:  # handled here so the 500 still gets CORS headers
        # Type only: exception messages can contain submitted values.
        logger.error("request_id=%s unhandled=%s", request_id, type(exc).__name__)
        response = error_response(500, "INTERNAL_ERROR", "An internal error occurred.")
    response.headers["X-Request-ID"] = request_id
    logger.info(
        "request_id=%s method=%s path=%r status=%s ms=%.1f",
        request_id, request.method, request.url.path, response.status_code,
        (time.perf_counter() - start) * 1000,
    )
    return response
