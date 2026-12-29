"""One error shape for every failure: {"detail": {code, message, errors}}."""
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException


class ApiError(Exception):
    def __init__(self, status: int, code: str, message: str):
        super().__init__(message)
        self.status, self.code, self.message = status, code, message


def error_response(status: int, code: str, message: str, errors: list | None = None) -> JSONResponse:
    detail = {"code": code, "message": message, "errors": errors or []}
    return JSONResponse(status_code=status, content={"detail": detail})


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApiError)
    async def api_error(_: Request, exc: ApiError):
        return error_response(exc.status, exc.code, exc.message)

    @app.exception_handler(RequestValidationError)
    async def validation_error(_: Request, exc: RequestValidationError):
        errors = []
        for e in exc.errors():  # submitted values are deliberately not echoed
            if e["type"] == "json_invalid":
                errors.append({"field": "body", "message": "Malformed JSON."})
                continue
            field = ".".join(str(p) for p in e["loc"] if p != "body") or "body"
            errors.append({"field": field, "message": e["msg"].removeprefix("Value error, ")})
        return error_response(422, "VALIDATION_ERROR", "Invalid input.", errors)

    @app.exception_handler(HTTPException)
    async def http_error(_: Request, exc: HTTPException):
        response = error_response(exc.status_code, "HTTP_ERROR", str(exc.detail))
        response.headers.update(exc.headers or {})
        return response
