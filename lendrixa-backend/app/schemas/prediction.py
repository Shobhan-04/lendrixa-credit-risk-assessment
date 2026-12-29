"""Request contract. Field names and order match the training columns."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationInfo, field_validator

# Technical ceiling that keeps absurd magnitudes from overflowing inside the model.
MAX_AMOUNT = 1e12


class LoanApplication(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)

    person_age: int = Field(ge=18, le=120)
    person_income: float = Field(gt=0, le=MAX_AMOUNT)
    person_home_ownership: Literal["RENT", "OWN", "MORTGAGE", "OTHER"]
    person_emp_length: float = Field(ge=0, le=120)
    loan_intent: Literal[
        "PERSONAL", "EDUCATION", "MEDICAL", "VENTURE", "HOMEIMPROVEMENT", "DEBTCONSOLIDATION"
    ]
    loan_grade: Literal["A", "B", "C", "D", "E", "F", "G"]
    loan_amnt: float = Field(gt=0, le=MAX_AMOUNT)
    loan_int_rate: float = Field(ge=0, le=1000)
    # ge=0, not gt=0: the form rounds to 2 decimals, so a small loan can send 0.00.
    loan_percent_income: float = Field(ge=0, le=MAX_AMOUNT)
    cb_person_default_on_file: Literal["N", "Y"]
    cb_person_cred_hist_length: int = Field(ge=0, le=120)

    @field_validator("person_emp_length", "cb_person_cred_hist_length")
    @classmethod
    def not_longer_than_age(cls, value, info: ValidationInfo):
        age = info.data.get("person_age")
        if age is not None and value > age:
            raise ValueError("Cannot be greater than age.")
        return value


FEATURE_NAMES: tuple[str, ...] = tuple(LoanApplication.model_fields)

# Ranges of the full dataset as printed in Lendrixa.ipynb (units unverified).
# The age ceiling is 100 because the dataset maximum (144) is an evident data error.
OBSERVED_RANGES = {
    "person_age": (20, 100),
    "person_income": (4_000, 6_000_000),
    "loan_amnt": (500, 35_000),
    "loan_int_rate": (5.42, 23.22),
}


def input_warnings(application: LoanApplication) -> list[str]:
    """Advisory only. Submitted values are never changed."""
    warnings = [
        f"{name} is outside the observed data range ({low} to {high})."
        for name, (low, high) in OBSERVED_RANGES.items()
        if not low <= getattr(application, name) <= high
    ]
    ratio = application.loan_amnt / application.person_income
    if abs(application.loan_percent_income - ratio) > 0.01:
        warnings.append("loan_percent_income does not match loan_amnt / person_income.")
    return warnings
