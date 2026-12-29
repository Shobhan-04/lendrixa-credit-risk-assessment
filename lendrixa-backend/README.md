# Lendrixa — Backend

The backend service for **Lendrixa**, an explainable machine learning prototype for credit risk assessment.

Built using Python and FastAPI, the backend provides REST API endpoints for credit risk prediction, SHAP-based explanations, model health monitoring, and offline evaluation metrics.

**Live API:** ([https://credit-ledger-80rn.onrender.com/](https://credit-ledger-80rn.onrender.com/))

**API Documentation:** ([FastAPI Swagger UI](https://credit-ledger-80rn.onrender.com/docs))

**Frontend:** ([https://lendrixa.vercel.app/](https://lendrixa.vercel.app/))

---

## Features

- **Credit Risk Prediction:** Generates default probabilities and risk classifications using a calibrated XGBoost-based model.
- **Probability Calibration:** Uses a calibrated classification model for probability estimation.
- **Decision Threshold Optimization:** Applies an optimized demonstration threshold selected through nested cross-validation.
- **SHAP Explainability:** Generates individual prediction explanations using SHAP `PermutationExplainer`.
- **Model Health Monitoring:** Reports backend and model availability through a health endpoint.
- **Evaluation Metrics:** Exposes verified offline holdout evaluation metrics.
- **Input Validation:** Validates applicant information using Pydantic schemas.
- **API Integration:** Provides structured JSON responses for the React frontend.
- **Automated Testing:** Includes backend tests implemented using Pytest.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| Pydantic | Request and response validation |
| Scikit-learn | Machine learning and calibration |
| XGBoost | Classification model |
| SHAP | Model explainability |
| NumPy | Numerical operations |
| Pandas | Data processing |
| Pytest | Automated testing |
| Render | Backend deployment |

---

## Project Structure

```text
lendrixa-backend/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── artifacts/
│   ├── credit_risk_model.pkl
│   ├── best_threshold.pkl
│   ├── release.json
│   └── shap_background.csv
│
├── tests/
│
├── requirements.in
├── requirements.txt
├── pytest.ini
├── .python-version
└── README.md
```

*This is a high-level representation of the backend structure.*

---

## API Endpoints

The FastAPI application exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Reports backend and model health status |
| POST | `/predict` | Generates a credit risk prediction |
| POST | `/explain` | Generates SHAP-based feature explanations |
| GET | `/metrics` | Returns offline holdout evaluation metrics |

### 1. Health Check

```http
GET /health
```

Checks the backend service and reports model availability.

### 2. Credit Risk Prediction

```http
POST /predict
```

Accepts applicant, loan, and credit bureau information and returns prediction details.

### 3. SHAP Explanation

```http
POST /explain
```

Generates feature contributions to help interpret an individual model prediction.

### 4. Model Metrics

```http
GET /metrics
```

Returns the offline holdout evaluation information associated with the deployed model.

---

## Machine Learning Integration

The backend loads the trained and calibrated XGBoost-based classification model from the model artifacts directory.

### Prediction Workflow

1. Receive applicant information through the prediction endpoint.
2. Validate the incoming request using Pydantic.
3. Prepare the input features in the expected model format.
4. Generate the predicted default probability.
5. Apply the configured decision threshold.
6. Determine the binary prediction and corresponding risk classification.
7. Return the structured prediction response.

### Decision Threshold

The selected demonstration threshold is:

```text
0.5040265555356491
```

The threshold was selected using nested cross-validation with an F1-based objective.

### Model Explainability

The explanation service uses:

```python
shap.PermutationExplainer
```

The implementation uses a background dataset and a configured evaluation budget to estimate feature contributions.

The explanation output is expressed on the probability scale for the default class.

SHAP contributions describe model behaviour and do not establish causation.

---

## Running Locally

### Prerequisites

- Python 3.12
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Shobhan-04/lendrixa-credit-risk-assessment.git

cd lendrixa-credit-risk-assessment/lendrixa-backend
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

Activate it:

**Linux / macOS / WSL**

```bash
source env/bin/activate
```

**Windows PowerShell**

```powershell
.\env\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Backend

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

([http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs))

---

## Environment and Configuration

The backend configuration is maintained within the application configuration module.

The frontend communicates with the backend using the `REACT_APP_API_URL` environment variable configured in the frontend application.

For local development:

```env
REACT_APP_API_URL=http://127.0.0.1:8000
```

For production:

```env
REACT_APP_API_URL=https://credit-ledger-80rn.onrender.com
```

### CORS Configuration

FastAPI uses `CORSMiddleware` to control which frontend origins can access the backend.

The production frontend origin is:

```text
https://lendrixa.vercel.app
```

For local frontend development, allow:

```text
(http://localhost:3000)
```

---

## Testing

The backend test suite uses Pytest.

Run the tests:

```bash
pytest -q
```

**Latest verified test result:**

```text
60 passed in 45.15s
```

The test suite validates backend functionality, API behaviour, model-related services, and application components covered by the tests.

---

## Deployment — Render

The backend is deployed on Render using the repository's `render.yaml` configuration.

### Deployment Configuration

| Setting | Value |
|---|---|
| Platform | Render |
| Runtime | Python |
| Root Directory | `lendrixa-backend` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| Health Check | `/health` |

### Production Links

- **Backend:** ([https://credit-ledger-80rn.onrender.com/](https://credit-ledger-80rn.onrender.com/))
- **API Documentation:** ([https://credit-ledger-80rn.onrender.com/docs](https://credit-ledger-80rn.onrender.com/docs))

---

## Limitations and Responsible Use

Lendrixa is an educational and portfolio demonstration prototype.

- Predictions depend on the model and training dataset.
- Loan amounts outside the observed training range of ₹500–₹35,000 trigger warnings and may produce unreliable predictions.
- Offline holdout evaluation does not guarantee future or real-world performance.
- Model outputs may reflect limitations or biases in the underlying dataset.
- SHAP explanations describe feature contributions and do not establish causation.
- The backend is not designed for actual loan approval or rejection decisions.

Predictions must not be used as the sole basis for real-world lending decisions.

---

## Related Resources

- **Main Repository:** ([Lendrixa GitHub](https://github.com/Shobhan-04/lendrixa-credit-risk-assessment))
- **Frontend Application:** ([Lendrixa — Vercel](https://lendrixa.vercel.app/))
- **Backend API:** ([Lendrixa — Render](https://credit-ledger-80rn.onrender.com/))
- **API Documentation:** ([Swagger UI](https://credit-ledger-80rn.onrender.com/docs))

---

**Lendrixa — Making Credit Risk Modelling More Explainable.**
