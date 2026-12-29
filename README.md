# Lendrixa — Explainable Credit Risk Assessment

**An end-to-end machine learning application for credit risk assessment, model evaluation, and explainable AI.**

\<p align="center">   \<a href="[https://lendrixa.vercel.app/](https://lendrixa.vercel.app/)">     \<strong>Live Application\</strong>   \</a>   \&nbsp; | \&nbsp;   \<a href="[https://credit-ledger-80rn.onrender.com/docs](https://credit-ledger-80rn.onrender.com/docs)">     \<strong>API Documentation\</strong>   \</a>   \&nbsp; | \&nbsp;   \<a href="[https://github.com/Shobhan-04/lendrixa-credit-risk-assessment](https://github.com/Shobhan-04/lendrixa-credit-risk-assessment)">     \<strong>GitHub Repository\</strong>   \</a> \</p>

---

## Overview

Lendrixa is an explainable machine learning prototype designed to demonstrate how machine learning can support credit risk assessment.

The project explores and compares three classification algorithms — **Logistic Regression, Random Forest, and XGBoost** — and implements an end-to-end workflow covering data preprocessing, model training, hyperparameter tuning, probability calibration, decision threshold optimization, and SHAP-based explainability.

The deployed application uses a calibrated XGBoost-based model exposed through a FastAPI backend and an interactive React frontend.

Its objective is to make model predictions and their underlying feature contributions easier to understand through an accessible web application.

### Key Highlights

- End-to-end credit risk modelling workflow.
- Comparison of Logistic Regression, Random Forest, and XGBoost.
- Hyperparameter tuning and model evaluation.
- Probability calibration and decision threshold optimization.
- SHAP-based model explainability.
- REST API integration using FastAPI.
- Interactive React-based frontend.
- Offline holdout evaluation metrics and confidence intervals.
- Automated backend test suite.
- Cloud deployment using Vercel and Render.

---

## Application Screenshots

The following screenshots showcase the three main sections of the deployed Lendrixa application.

### 1. Overview



*The application overview and project dashboard.*

### 2. Credit Assessment



*The credit assessment interface for entering applicant information and obtaining a model prediction.*

### 3. Model Performance



*Offline holdout evaluation metrics, classification performance, and model evaluation information.*

**Screenshot setup:** Save the three production screenshots in `docs/screenshots/` using these exact filenames:

- `overview.png`
- `credit-assessment.png`
- `model-performance.png`

The images should be captured from the live production application at [https://lendrixa.vercel.app](https://lendrixa.vercel.app).

---

## Machine Learning Pipeline

The project follows a structured machine learning workflow:

1. Data Collection
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Class Imbalance Analysis
5. Outlier Analysis
6. Model Training
7. Hyperparameter Tuning
8. Model Evaluation
9. Probability Calibration
10. Decision Threshold Optimization
11. SHAP-based Explainability
12. API-based Prediction

### Algorithms Explored

| Algorithm           | Purpose                         |
| ------------------- | ------------------------------- |
| Logistic Regression | Baseline classification model   |
| Random Forest       | Ensemble-based classification   |
| XGBoost             | Gradient-boosted classification |

The deployed prediction service uses the selected calibrated XGBoost-based model.

### Probability Calibration and Threshold Optimization

The project incorporates probability calibration to improve the interpretation of predicted default probabilities.

A decision threshold is optimized using a nested cross-validation approach with an F1-based objective.

The selected demonstration threshold is approximately **0.5040**.

The final classification is based on the optimized threshold rather than assuming that every model should use the default 0.50 cutoff.

### Explainable AI — SHAP

Lendrixa integrates SHAP (SHapley Additive exPlanations) to help explain individual model predictions.

The backend uses SHAP's `PermutationExplainer` to estimate feature contributions for an applicant's predicted default probability.

This helps users understand which applicant attributes contribute positively or negatively to the model's output.

---

## Model Performance

Lendrixa reports performance using a verified offline holdout evaluation.

**Evaluation type:** Offline holdout evaluation
**Test samples:** 6,306
**Evaluation threshold:** 0.5040265555

### Evaluation Metrics

| Metric            | Result |
| ----------------- | -----: |
| Accuracy          | 93.72% |
| Precision         | 95.23% |
| Recall            | 74.67% |
| F1-score          | 83.70% |
| Specificity       | 98.97% |
| Balanced Accuracy | 86.82% |

### Confusion Matrix

| Actual / Predicted | Non-default | Default |
| ------------------ | ----------: | ------: |
| Non-default        |       4,893 |      51 |
| Default            |         345 |   1,017 |

### 95% Confidence Intervals

| Metric   | Lower Bound | Upper Bound |
| -------- | ----------: | ----------: |
| F1-score |      82.13% |      85.30% |
| Recall   |      72.30% |      76.93% |

These results represent an offline holdout evaluation and should not be interpreted as guaranteed performance on future or real-world lending populations.

---

## Technology Stack

### Frontend

- React.js
- JavaScript
- Tailwind CSS
- Axios

### Backend

- Python
- FastAPI
- Pydantic
- Uvicorn

### Machine Learning and Explainability

- Scikit-learn
- XGBoost
- SHAP
- Pandas
- NumPy

### Testing

- Pytest

### Deployment

- Vercel — Frontend hosting
- Render — Backend hosting
- GitHub — Version control and source management

---

## System Architecture

```text
                 USER
                   |
                   v
        +----------------------+
        |   React Frontend     |
        |      (Vercel)        |
        +----------------------+
                   |
                   | HTTPS / REST API
                   v
        +----------------------+
        |    FastAPI Backend   |
        |      (Render)        |
        +----------------------+
                   |
          +--------+--------+
          |                 |
          v                 v
 +----------------+  +----------------+
 | Credit Risk    |  | SHAP            |
 | Prediction     |  | Explainability  |
 | Model          |  | Service         |
 +----------------+  +----------------+
          |
          v
 +----------------------+
 | Prediction Response  |
 | Default Probability  |
 | Risk Classification |
 +----------------------+
          |
          v
      FRONTEND
```

---

## API Endpoints

The FastAPI backend exposes the following endpoints:

| Method | Endpoint   | Description                                 |
| ------ | ---------- | ------------------------------------------- |
| GET    | `/health`  | Backend and model health status             |
| POST   | `/predict` | Generate a credit risk prediction           |
| POST   | `/explain` | Generate SHAP-based explanations            |
| GET    | `/metrics` | Retrieve offline holdout evaluation metrics |

### Example Prediction Request

```json
{
  "person_age": 28,
  "person_income": 60000,
  "person_home_ownership": "RENT",
  "person_emp_length": 4,
  "loan_intent": "PERSONAL",
  "loan_grade": "B",
  "loan_amnt": 12000,
  "loan_int_rate": 11.5,
  "loan_percent_income": 0.20,
  "cb_person_default_on_file": "N",
  "cb_person_cred_hist_length": 6
}
```

The prediction endpoint returns information including:

- Predicted default probability.
- Binary default prediction.
- Risk classification.
- Applied decision threshold.
- Relevant warnings.

### API Documentation

Explore the interactive Swagger documentation:

[https://credit-ledger-80rn.onrender.com/docs](https://credit-ledger-80rn.onrender.com/docs)

---

## Running Locally

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Shobhan-04/lendrixa-credit-risk-assessment.git

cd lendrixa-credit-risk-assessment
```

### 2. Backend Setup

```bash
cd lendrixa-backend

python -m venv env
```

Activate the virtual environment:

**Linux / macOS / WSL**

```bash
source env/bin/activate
```

**Windows PowerShell**

```powershell
.\env\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 3. Frontend Setup

Open another terminal:

```bash
cd lendrixa-frontend/lendrixa
```

Install dependencies:

```bash
npm install
```

Create a `.env` file in the frontend project root:

```env
REACT_APP_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm start
```

Frontend:

[http://localhost:3000](http://localhost:3000)

**Note:** Environment variables are embedded during the frontend build. Restart the development server after changing `.env`. Never commit secrets or private environment files.

---

## Testing

The backend test suite is implemented using Pytest.

Run:

```bash
cd lendrixa-backend

pytest -q
```

**Latest verified test result:** 60 passed.

---

## Deployment

Lendrixa is deployed using separate frontend and backend services.

| Component         | Platform         | Deployment                                                                 |
| ----------------- | ---------------- | -------------------------------------------------------------------------- |
| Frontend          | Vercel           | [lendrixa.vercel.app](https://lendrixa.vercel.app)                         |
| Backend           | Render           | [credit-ledger-80rn.onrender.com](https://credit-ledger-80rn.onrender.com) |
| API Documentation | FastAPI / Render | [Swagger UI](https://credit-ledger-80rn.onrender.com/docs)                 |

The frontend communicates with the backend using HTTPS REST API requests.

The deployed backend is configured to allow requests from the production frontend origin.

---

## Limitations and Responsible Use

Lendrixa is an educational and portfolio demonstration prototype.

- Predictions are based on the model and dataset used during development.
- Offline holdout metrics do not guarantee future or real-world performance.
- Model outputs may reflect limitations or biases in the underlying dataset.
- SHAP explanations describe model behaviour; they do not establish causation.
- The application is not a production lending or credit approval system.
- Predictions must not be used as the sole basis for actual lending decisions.

**Lendrixa does not provide financial advice or make actual credit decisions.**

---

## Future Improvements

Potential areas for further development include:

- User authentication and role-based access control.
- Secure storage of individual prediction histories.
- Expanded model monitoring and drift detection.
- Additional model comparison and validation workflows.
- Enhanced dashboard visualizations.
- Containerization and CI/CD improvements.
- More comprehensive security and deployment hardening.

---

## Author

**Shobhan Satpathy**

B.Tech — Computer Science and Engineering

Siksha 'O' Anusandhan University, ITER

- GitHub: [https://github.com/Shobhan-04](https://github.com/Shobhan-04)
- LinkedIn: [https://www.linkedin.com/in/shobhanengineer/](https://www.linkedin.com/in/shobhanengineer/)

---

## Acknowledgements

The project uses publicly available credit risk data for educational machine learning experimentation.

Dataset reference: Kaggle — [Credit Risk Dataset by laotse](https://www.kaggle.com/datasets/laotse/credit-risk-dataset).

---

\<p align="center">
&#x20; \<strong>Lendrixa — Making Credit Risk Modelling More Explainable.\</strong>
\</p>
