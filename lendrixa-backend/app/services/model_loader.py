"""Loads and verifies the saved model once, at startup."""
import hashlib
import io
import json
import warnings
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from pydantic import BaseModel, ConfigDict, model_validator

from app.schemas.prediction import FEATURE_NAMES

MODEL_FILE = "credit_risk_model.pkl"
RELEASE_FILE = "release.json"

# Startup canary: a fixed applicant and the class-1 probability the saved model gives.
CANARY = {
    "person_age": 25, "person_income": 50000, "person_home_ownership": "RENT",
    "person_emp_length": 3.0, "loan_intent": "PERSONAL", "loan_grade": "C",
    "loan_amnt": 10000, "loan_int_rate": 13.0, "loan_percent_income": 0.2,
    "cb_person_default_on_file": "N", "cb_person_cred_hist_length": 3,
}
CANARY_PROBABILITY = 0.036515547
CANARY_TOLERANCE = 1e-6


class ArtifactError(RuntimeError):
    """A critical artifact is missing or invalid. Startup must fail."""


class _Strict(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", protected_namespaces=())


class DefaultClass(_Strict):
    value: int | None
    verified: bool
    source: str | None

    @model_validator(mode="after")
    def check(self):
        if self.verified and (self.value not in (0, 1) or not (self.source or "").strip()):
            raise ValueError("A verified default class needs value 0 or 1 and a source.")
        return self


class Threshold(_Strict):
    value: float | None
    approved: bool
    objective: str
    method: str
    dataset_sha256: str | None
    approved_by: str | None
    approved_on: str | None

    @model_validator(mode="after")
    def check(self):
        if self.approved:
            required = (self.dataset_sha256, self.approved_by, self.approved_on)
            if self.value is None or not all((x or "").strip() for x in required):
                raise ValueError("An approved threshold needs value, dataset hash, approver and date.")
            date.fromisoformat(self.approved_on)
        return self


class Release(_Strict):
    model_sha256: str
    default_class: DefaultClass
    threshold: Threshold


@dataclass(frozen=True)
class ModelBundle:
    model: Any
    release: Release

    @property
    def prediction_available(self) -> bool:
        return self.release.default_class.verified and self.release.threshold.approved


def _read_release(path: Path) -> Release:
    try:
        return Release.model_validate(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        raise ArtifactError(f"Invalid or missing {RELEASE_FILE}: {exc}") from exc


def _output_range(model) -> tuple[float, float]:
    """Lowest and highest class-1 probability the sigmoid calibrators can produce."""
    params = [(c.calibrators[0].a_, c.calibrators[0].b_) for c in model.calibrated_classifiers_]
    low, high = (float(np.mean([1 / (1 + np.exp(a * f + b)) for a, b in params])) for f in (0, 1))
    return low, high


def load_bundle(artifacts_dir: Path) -> ModelBundle:
    release = _read_release(artifacts_dir / RELEASE_FILE)
    try:
        payload = (artifacts_dir / MODEL_FILE).read_bytes()
    except OSError as exc:
        raise ArtifactError(f"Cannot read {MODEL_FILE}.") from exc
    # Verify before unpickling: loading a pickle can execute code.
    if hashlib.sha256(payload).hexdigest() != release.model_sha256:
        raise ArtifactError("Model file hash does not match release.json.")
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", UserWarning)  # includes version mismatches
            model = joblib.load(io.BytesIO(payload))
    except Exception as exc:
        raise ArtifactError(f"Model failed to load: {type(exc).__name__}") from exc

    if list(getattr(model, "classes_", [])) != [0, 1]:
        raise ArtifactError("Unexpected model classes.")
    if list(getattr(model, "feature_names_in_", [])) != list(FEATURE_NAMES):
        raise ArtifactError("Model feature names do not match the API schema.")
    probability = float(model.predict_proba(pd.DataFrame([CANARY]))[0, 1])
    if abs(probability - CANARY_PROBABILITY) > CANARY_TOLERANCE:
        raise ArtifactError("Model output differs from the recorded reference prediction.")

    threshold = release.threshold
    if threshold.approved:
        low, high = _output_range(model)
        if release.default_class.value == 0:
            low, high = 1 - high, 1 - low
        if not low < threshold.value <= high:
            raise ArtifactError("Approved threshold is outside the model's output range.")
    return ModelBundle(model=model, release=release)
