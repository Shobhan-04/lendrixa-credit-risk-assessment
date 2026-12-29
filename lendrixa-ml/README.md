# Lendrixa — Machine Learning

The machine learning component of **Lendrixa**, an explainable credit risk assessment prototype.

This module focuses on dataset exploration, preprocessing, classification model development, hyperparameter tuning, probability calibration, decision threshold optimization, offline evaluation, and model explainability.

The trained model is integrated into the Lendrixa FastAPI backend to generate credit risk predictions and SHAP-based explanations.

---

## Project Objectives

- Explore and preprocess credit risk data.
- Analyse applicant and loan-related characteristics.
- Compare multiple classification algorithms.
- Tune model hyperparameters.
- Calibrate predicted probabilities.
- Optimize the classification decision threshold.
- Evaluate the selected model using an offline holdout dataset.
- Apply SHAP-based explainability to individual predictions.
- Export model artifacts for backend integration.

---

## Dataset

The project uses the publicly available **Credit Risk Dataset** by laotse on Kaggle.

**Dataset Source:** ([Credit Risk Dataset — Kaggle](https://www.kaggle.com/datasets/laotse/credit-risk-dataset))

The dataset contains applicant, employment, loan, and credit history information for credit risk classification.

### Dataset Features

| Feature | Description |
|---|---|
| `person_age` | Applicant age |
| `person_income` | Annual income |
| `person_home_ownership` | Home ownership status |
| `person_emp_length` | Employment length |
| `loan_intent` | Purpose of the loan |
| `loan_grade` | Loan grade |
| `loan_amnt` | Loan amount |
| `loan_int_rate` | Loan interest rate |
| `loan_percent_income` | Loan amount as a proportion of income |
| `cb_person_default_on_file` | Previous default indicator |
| `cb_person_cred_hist_length` | Credit history length |
| `loan_status` | Target classification |

The target variable `loan_status` represents the loan default classification.

---

## Machine Learning Pipeline

The project follows a structured machine learning workflow.

### 1. Data Collection

Load the credit risk dataset and examine its structure, feature types, and target distribution.

### 2. Exploratory Data Analysis

Perform exploratory analysis to understand:

- Feature distributions.
- Relationships between applicant characteristics and loan outcomes.
- Class distribution.
- Potential data quality issues.

### 3. Data Preprocessing

Prepare the dataset for machine learning, including handling categorical and numerical features and addressing data quality issues.

### 4. Class Imbalance Analysis

Examine the distribution of default and non-default observations and account for class imbalance during model development.

### 5. Outlier Analysis

Inspect numerical features for unusual values and assess their potential influence on model training.

### 6. Model Training

Develop and compare three classification algorithms:

- Logistic Regression
- Random Forest
- XGBoost

### 7. Hyperparameter Tuning

Tune model parameters to improve classification performance and identify a suitable model configuration.

### 8. Model Evaluation

Evaluate model performance using classification metrics and a separate offline holdout dataset.

### 9. Probability Calibration

Apply probability calibration to improve the interpretation of predicted default probabilities.

### 10. Decision Threshold Optimization

Select a decision threshold using nested cross-validation with an F1-based optimization objective.

### 11. SHAP Explainability

Use SHAP to estimate feature contributions to individual default probability predictions.

### 12. Model Export

Export the selected calibrated model, decision threshold, release metadata, and explanation background data for integration with the FastAPI backend.

---

## Algorithms Explored

| Algorithm | Role |
|---|---|
| Logistic Regression | Baseline classification |
| Random Forest | Ensemble classification |
| XGBoost | Gradient-boosted classification |

The deployed model uses a calibrated XGBoost-based classification pipeline.

---

## Model Configuration

The selected model is implemented using Scikit-learn's `CalibratedClassifierCV` around five XGBoost pipelines.

The model uses the following feature set:

```text
person_age
person_income
person_home_ownership
person_emp_length
loan_intent
loan_grade
loan_amnt
loan_int_rate
loan_percent_income
cb_person_default_on_file
cb_person_cred_hist_length
```

The target class is:

```text
Class 1 = Default
```

### Probability Calibration and Threshold Selection

The project uses probability calibration and a threshold selected through nested cross-validation.

**Selected demonstration threshold:**

```text
0.5040265555356491
```

The threshold is optimized using an F1-based objective and is intended for this educational model evaluation workflow.

---

## Model Explainability — SHAP

Lendrixa uses SHAP (SHapley Additive exPlanations) to interpret individual model predictions.

### Explanation Method

```python
shap.PermutationExplainer
```

### Implementation Details

| Configuration | Value |
|---|---|
| Explainer | PermutationExplainer |
| Random Seed | 42 |
| Background Samples | 50 |
| Maximum Evaluations | 101 |
| Output Scale | Probability |
| Target Class | 1 — Default |

The explanation service estimates how individual input features contribute to the model's predicted default probability.

Positive and negative SHAP contributions describe the direction of influence on the model output, not causal effects.

---

## Model Performance

The selected model was evaluated using a verified offline holdout dataset.

### Evaluation Details

| Evaluation Detail | Value |
|---|---:|
| Dataset | Credit Risk Dataset |
| Holdout Samples | 6,306 |
| Non-default Samples | 4,944 |
| Default Samples | 1,362 |
| Decision Threshold | 0.5040265555 |

### Classification Metrics

| Metric | Result |
|---|---:|
| Accuracy | 93.72% |
| Precision | 95.23% |
| Recall | 74.67% |
| F1-score | 83.70% |
| Specificity | 98.97% |
| Balanced Accuracy | 86.82% |

### Confusion Matrix

| Actual / Predicted | Non-default | Default |
|---|---:|---:|
| Non-default | 4,893 | 51 |
| Default | 345 | 1,017 |

### 95% Confidence Intervals

| Metric | Lower Bound | Upper Bound |
|---|---:|---:|
| F1-score | 82.13% | 85.30% |
| Recall | 72.30% | 76.93% |

These metrics describe the evaluated offline holdout dataset and should not be interpreted as guaranteed performance on future lending populations.

---

## Model Artifacts

The selected model artifacts are integrated into the backend.

| Artifact | Purpose |
|---|---|
| `credit_risk_model.pkl` | Serialized calibrated classification model |
| `best_threshold.pkl` | Selected decision threshold |
| `release.json` | Model release metadata and verification information |
| `shap_background.csv` | Background data used by the explanation service |

These artifacts are maintained in the backend's `artifacts/` directory for deployment and inference.

---

## Model Integration

The trained model is consumed by the Lendrixa FastAPI backend.

### Prediction Flow

1. The frontend submits applicant information.
2. The FastAPI backend validates the input.
3. The model receives the prepared feature values.
4. The model calculates the default probability.
5. The configured threshold is applied to generate a binary prediction.
6. The backend returns the risk classification and prediction details.
7. The SHAP service can generate feature contributions for individual predictions.

### Related Backend Endpoints

| Endpoint | Purpose |
|---|---|
| `POST /predict` | Generate default probability and classification |
| `POST /explain` | Generate individual SHAP explanations |
| `GET /metrics` | Retrieve offline holdout evaluation metrics |

---

## Limitations and Responsible Use

- The model is developed using a publicly available historical credit risk dataset.
- The training data does not necessarily represent all real-world lending populations.
- Loan amounts outside the observed training range of ₹500–₹35,000 trigger warnings and may result in unreliable predictions.
- Offline holdout metrics do not guarantee future model performance.
- Model predictions may be affected by dataset limitations, sampling, and potential biases.
- SHAP contributions explain model behaviour but do not establish causation.
- The model is intended for educational and portfolio demonstration purposes.

**The model is not validated or approved for real-world lending or credit approval decisions.**

---

## Future Improvements

Potential areas for further development include:

- Evaluation on additional and more representative datasets.
- Expanded model comparison and validation.
- Further calibration analysis.
- Out-of-distribution detection.
- Model drift monitoring.
- Additional explainability and fairness analysis.
- More extensive model robustness testing.

---

## Related Resources

- **Main Repository:** ([Lendrixa GitHub](https://github.com/Shobhan-04/lendrixa-credit-risk-assessment))
- **Live Application:** ([Lendrixa — Vercel](https://lendrixa.vercel.app/))
- **Backend API:** ([Lendrixa — Render](https://credit-ledger-80rn.onrender.com/))
- **API Documentation:** ([Swagger UI](https://credit-ledger-80rn.onrender.com/docs))
- **Dataset:** ([Credit Risk Dataset — Kaggle](https://www.kaggle.com/datasets/laotse/credit-risk-dataset))

---

**Lendrixa — Making Credit Risk Modelling More Explainable.**
