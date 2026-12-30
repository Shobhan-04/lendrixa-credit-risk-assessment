# Lendrixa — Explainable Credit Risk Assessment

**An end-to-end machine learning application for credit risk assessment, model evaluation, and explainable AI.**

([Live Application](https://lendrixa.vercel.app/)) · ([API Documentation](https://credit-ledger-80rn.onrender.com/docs)) · ([GitHub Repository](https://github.com/Shobhan-04/lendrixa-credit-risk-assessment))

---

## Overview

**Lendrixa** is a full-stack, Explainable AI application for credit risk assessment that combines machine learning, backend API development, and interactive frontend technologies to generate probability-based loan default predictions.

The application integrates a calibrated **XGBoost classification model** with **SHAP PermutationExplainer** to provide interpretable predictions and feature-level explanations. A **FastAPI backend** exposes REST APIs for risk prediction, model explainability, and performance evaluation, while a **React.js frontend** provides an interactive interface for applicant data entry and prediction visualization.

The application is deployed using **Vercel** (frontend) and **Render** (backend), demonstrating an end-to-end workflow from machine learning integration to full-stack deployment.

### Key Highlights

- **Full-Stack Development:** Built an interactive React.js frontend and a Python FastAPI backend with REST API integration.
- **Machine Learning:** Integrated a calibrated XGBoost classification model using 11 applicant and loan-related features.
- **Model Evaluation:** Achieved 93.72% accuracy, 95.23% precision, and 83.70% F1-score on an independent holdout dataset of 6,306 records.
- **Explainable AI:** Implemented SHAP PermutationExplainer to generate feature-level explanations for individual predictions.
- **Model Optimization:** Applied probability calibration and decision-threshold optimization.
- **Testing:** Validated backend functionality with 60 passing Pytest cases.
- **Deployment:** Deployed the frontend on Vercel and backend on Render.

**Project Classification:** Full-Stack Machine Learning | Explainable AI | FinTech

---

## Project Structure

```text
lendrixa-credit-risk-assessment/
│
├── lendrixa-frontend/
│   └── lendrixa/
│       ├── public/
│       ├── src/
│       │   ├── components/
│       │   ├── pages/
│       │   │   ├── CreditAssessment.jsx
│       │   │   └── ModelPerformance.jsx
│       │   ├── services/
│       │   │   └── api.js
│       │   ├── App.js
│       │   └── index.js
│       ├── .env.example
│       ├── package.json
│       ├── tailwind.config.js
│       └── README.md
│
├── lendrixa-backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── artifacts/
│   │   ├── credit_risk_model.pkl
│   │   ├── best_threshold.pkl
│   │   ├── release.json
│   │   └── shap_background.csv
│   ├── tests/
│   ├── requirements.in
│   ├── requirements.txt
│   ├── pytest.ini
│   └── README.md
│
├── lendrixa-ml/
│   ├── data/
│   │   └── credit_risk_dataset.csv
│   ├── notebooks/
│   ├── README.md
│   └── ...
│
├── docs/
│   └── screenshots/
│       ├── overview.png
│       ├── credit-assessment.png
│       └── model-performance.png
│
├── render.yaml
└── README.md
```

### Component Overview

| Directory | Responsibility |
|---|---|
| `lendrixa-frontend/` | React-based user interface and API integration |
| `lendrixa-backend/` | FastAPI services, model inference, SHAP explanations, and backend tests |
| `lendrixa-ml/` | Dataset exploration, preprocessing, model development, and evaluation |
| `docs/screenshots/` | Application screenshots used in the project documentation |
| `render.yaml` | Backend deployment configuration for Render |

---

## Application Screenshots

The following screenshots showcase the main sections of the deployed application.

### 1. Application Overview

![Lendrixa Application Overview](docs/screenshots/overview.png)

*The application overview and project dashboard.*

### 2. Credit Assessment

![Lendrixa Credit Assessment](docs/screenshots/credit-assessment.png)

*The credit assessment interface for entering applicant information and obtaining a model prediction.*

### 3. Model Performance

![Lendrixa Model Performance](docs/screenshots/model-performance.png)

*Offline holdout evaluation metrics and model performance information.*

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

| Algorithm | Purpose |
|---|---|
| Logistic Regression | Baseline classification model |
| Random Forest | Ensemble-based classification |
| XGBoost | Gradient-boosted classification |

The deployed prediction service uses the selected calibrated XGBoost-based model.

### Probability Calibration and Threshold Optimization

The project incorporates probability calibration to improve the interpretation of predicted default probabilities.

A decision threshold is optimized using a nested cross-validation approach with an F1-based objective.

The selected demonstration threshold is approximately **0.5040**.

The final classification uses this optimized threshold rather than assuming that every model should use the default 0.50 cutoff.

### Explainable AI — SHAP

Lendrixa integrates SHAP (SHapley Additive exPlanations) to help explain individual model predictions.

The backend uses SHAP's `PermutationExplainer` to estimate feature contributions to an applicant's predicted default probability.

These contributions help users understand which applicant attributes influence the model's output. They describe model behaviour and should not be interpreted as causal relationships.

---

## Model Performance

Lendrixa reports performance using a verified **offline holdout evaluation**.

| Evaluation Detail | Value |
|---|---:|
| Evaluation Type | Offline Holdout Evaluation |
| Test Samples | 6,306 |
| Decision Threshold | 0.5040265555 |

### Evaluation Metrics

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

These results represent an offline holdout evaluation. They should not be interpreted as guaranteed performance on future or real-world lending populations.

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

### Deployment and Version Control
- Vercel — Frontend hosting
- Render — Backend hosting
- GitHub — Version control and source management

## System Architecture

```text
                    USER
                      |
                      v
        +----------------------------+
        |      REACT FRONTEND        |
        |          Vercel            |
        |                            |
        |  Applicant Input Interface |
        |  Prediction Dashboard      |
        |  Model Performance View    |
        +----------------------------+
                      |
                      | HTTPS / REST API
                      v
        +----------------------------+
        |       FASTAPI BACKEND      |
        |           Render           |
        |                            |
        |  /predict   /explain       |
        |  /metrics   /health        |
        +----------------------------+
                      |
             +--------+--------+
             |                 |
             v                 v
  +----------------------+  +----------------------+
  |  CREDIT RISK MODEL   |  | SHAP EXPLANATION     |
  |                      |  |       SERVICE        |
  |  Calibrated XGBoost  |  | PermutationExplainer |
  |  Default Probability|   | Feature Contributions|
  |  Risk Classification|   | Prediction Insights  |
  +----------------------+  +----------------------+
             |                 |
             +--------+--------+
                      |
                      v
        +----------------------------+
        |      API RESPONSE          |
        |                            |
        |  Default Probability       |
        |  Risk Classification       |
        |  Decision Threshold        |
        |  SHAP Feature Contributions|
        +----------------------------+
                      |
                      | JSON Response
                      v
        +----------------------------+
        |      REACT FRONTEND        |
        |                            |
        |  Display Prediction        |
        |  Display Explanations      |
        |  Display Model Metrics     |
        +----------------------------+
```

**Architecture overview:**
- **Frontend:** React application hosted on Vercel for applicant input and result visualization.
- **Backend:** FastAPI service hosted on Render, exposing REST API endpoints.
- **Prediction service:** Calibrated XGBoost-based model generates default probabilities and risk classifications.
- **Explainability service:** SHAP `PermutationExplainer` estimates feature contributions for individual predictions.
- **API response:** Structured JSON responses are returned to the frontend for visualization.

## API Endpoints

The FastAPI backend exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Backend and model health status |
| POST | `/predict` | Generate a credit risk prediction |
| POST | `/explain` | Generate SHAP-based explanations |
| GET | `/metrics` | Retrieve offline holdout evaluation metrics |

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

([Open Lendrixa API Documentation](https://credit-ledger-80rn.onrender.com/docs))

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

Activate the virtual environment.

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

([http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs))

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

([http://localhost:3000](http://localhost:3000))

**Note:** Frontend environment variables are embedded during the build. Restart the development server after changing `.env`. Never commit private environment files or secrets.

---

## Testing

The backend test suite is implemented using Pytest.

Run the tests:

```bash
cd lendrixa-backend

pytest -q
```

**Latest verified backend test result: 60 passed.**

---

## Deployment

Lendrixa is deployed using separate frontend and backend services.

| Component | Platform | Deployment |
|---|---|---|
| Frontend | Vercel | [lendrixa.vercel.app](https://lendrixa.vercel.app/) |
| Backend | Render | [credit-ledger-80rn.onrender.com](https://credit-ledger-80rn.onrender.com/) |
| API Documentation | FastAPI / Render | [Swagger UI](https://credit-ledger-80rn.onrender.com/docs) |

The frontend communicates with the backend using HTTPS REST API requests. The deployed backend is configured to allow requests from the production frontend origin.

---

## Limitations and Responsible Use

Lendrixa is an educational and portfolio demonstration prototype.

- Predictions are based on the model and dataset used during development.
- Offline holdout metrics do not guarantee future or real-world performance.
- Loan amount limitation: The model was trained on loan amounts ranging from ₹500 to ₹35,000. Inputs outside this observed range trigger a warning and may result in unreliable predictions.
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

- **GitHub:** ([Shobhan-04](https://github.com/Shobhan-04))
- **LinkedIn:** ([shobhanengineer](https://www.linkedin.com/in/shobhanengineer/))

---

## Acknowledgements

The project uses publicly available credit risk data for educational machine learning experimentation.

**Dataset:** ([Credit Risk Dataset — Kaggle by laotse](https://www.kaggle.com/datasets/laotse/credit-risk-dataset))

---

**Lendrixa — Making Credit Risk Modelling More Explainable.**
