"""Model-agnostic SHAP explanations for the complete calibrated model."""
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import shap

from app.schemas.prediction import FEATURE_NAMES, LoanApplication

BACKGROUND_SIZE = 50
MAX_EVALS = 101
ADDITIVITY_TOLERANCE = 1e-5

CATEGORICAL_LEVELS = {
    "person_home_ownership": ("MORTGAGE", "OTHER", "OWN", "RENT"),
    "loan_intent": (
        "DEBTCONSOLIDATION",
        "EDUCATION",
        "HOMEIMPROVEMENT",
        "MEDICAL",
        "PERSONAL",
        "VENTURE",
    ),
    "loan_grade": ("A", "B", "C", "D", "E", "F", "G"),
    "cb_person_default_on_file": ("N", "Y"),
}

ENCODERS = {
    name: {value: index for index, value in enumerate(levels)}
    for name, levels in CATEGORICAL_LEVELS.items()
}
DECODERS = {
    name: {index: value for value, index in mapping.items()}
    for name, mapping in ENCODERS.items()
}


class ExplanationService:
    """Caches a permutation explainer over the deployed model's probability output."""

    def __init__(
        self,
        model: Any,
        background_path: Path,
        target_class: int,
    ) -> None:
        if target_class not in (0, 1):
            raise ValueError("Explanation target class must be 0 or 1.")

        background = pd.read_csv(background_path)
        if list(background.columns) != list(FEATURE_NAMES):
            raise ValueError("SHAP background feature order does not match the API schema.")
        if len(background) != BACKGROUND_SIZE:
            raise ValueError(f"SHAP background must contain exactly {BACKGROUND_SIZE} rows.")

        self.model = model
        self.target_class = target_class
        self.background = self._encode(background)
        self.masker = shap.maskers.Independent(
            self.background.to_numpy(dtype=float),
            max_samples=BACKGROUND_SIZE,
        )
        self.explainer = shap.PermutationExplainer(
            self._predict_probability,
            self.masker,
            seed=42,
        )

    @staticmethod
    def _encode(frame: pd.DataFrame) -> pd.DataFrame:
        encoded = frame.copy()
        for name, mapping in ENCODERS.items():
            values = encoded[name]
            unknown = values.notna() & ~values.isin(mapping)
            if unknown.any():
                raise ValueError(f"Unsupported category in SHAP background: {name}.")
            encoded[name] = values.map(mapping)
        return encoded.loc[:, list(FEATURE_NAMES)]

    @staticmethod
    def _decode(values: np.ndarray) -> pd.DataFrame:
        frame = pd.DataFrame(values, columns=list(FEATURE_NAMES))
        for name, mapping in DECODERS.items():
            codes = np.rint(frame[name]).astype(int)
            if not codes.isin(mapping).all():
                raise ValueError(f"SHAP generated an invalid category code for {name}.")
            frame[name] = codes.map(mapping)
        return frame.loc[:, list(FEATURE_NAMES)]

    def _predict_probability(self, values: np.ndarray) -> np.ndarray:
        frame = self._decode(np.asarray(values, dtype=float))
        probabilities = self.model.predict_proba(frame)
        class_index = list(self.model.classes_).index(self.target_class)
        return np.asarray(probabilities[:, class_index], dtype=float)

    def explain(self, application: LoanApplication) -> dict:
        if application is None:
            raise ValueError("An application is required.")

        original = pd.DataFrame(
            [application.model_dump()],
            columns=list(FEATURE_NAMES),
        )
        encoded = self._encode(original).to_numpy(dtype=float)

        result = self.explainer(
            encoded,
            max_evals=MAX_EVALS,
        )

        values = np.asarray(result.values, dtype=float).reshape(-1)
        base_value = float(np.asarray(result.base_values).reshape(-1)[0])
        output_value = float(self._predict_probability(encoded)[0])
        reconstructed = base_value + float(values.sum())
        additivity_error = abs(reconstructed - output_value)

        if not np.isfinite(values).all() or not np.isfinite(
            [base_value, output_value, additivity_error]
        ).all():
            raise RuntimeError("SHAP produced a non-finite explanation.")
        if additivity_error > ADDITIVITY_TOLERANCE:
            raise RuntimeError("SHAP contributions failed the additivity check.")

        contributions = [
            {
                "feature": name,
                "feature_value": (original.iloc[0][name].item() if isinstance(original.iloc[0][name], np.generic) else original.iloc[0][name]),
                "shap_value": float(values[index]),
            }
            for index, name in enumerate(FEATURE_NAMES)
        ]
        contributions.sort(key=lambda item: abs(item["shap_value"]), reverse=True)

        return {
            "method": "SHAP PermutationExplainer",
            "output_scale": "probability",
            "target_class": self.target_class,
            "base_value": base_value,
            "output_value": output_value,
            "additivity_error": additivity_error,
            "background_size": BACKGROUND_SIZE,
            "max_evals": MAX_EVALS,
            "contributions": contributions,
        }
