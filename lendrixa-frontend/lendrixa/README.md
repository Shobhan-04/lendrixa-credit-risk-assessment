# Lendrixa — Frontend

The frontend application for **Lendrixa**, an explainable machine learning prototype for credit risk assessment.

Built with React.js and Tailwind CSS, the application provides an interactive interface for applicant data entry, credit risk predictions, model explanations, and performance evaluation.

**Live Application:** ([https://lendrixa.vercel.app/](https://lendrixa.vercel.app/))

**Backend API:** ([https://credit-ledger-80rn.onrender.com/](https://credit-ledger-80rn.onrender.com/))

**API Documentation:** ([Swagger UI](https://credit-ledger-80rn.onrender.com/docs))

---

## Features

- **Credit Assessment:** Interactive form for entering applicant, loan, and credit bureau information.
- **Model Predictions:** Displays predicted default probability, risk classification, and applied decision threshold.
- **SHAP Explainability:** Presents feature contributions to help interpret individual model predictions.
- **Model Performance:** Displays offline holdout evaluation metrics and model performance information.
- **API Integration:** Communicates with the FastAPI backend through REST API requests.
- **Responsive Interface:** React-based user interface styled with Tailwind CSS.
- **Demo Mode:** Access the educational application without requiring user registration.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| React.js | Frontend application |
| JavaScript | Application logic |
| Tailwind CSS | Styling and responsive UI |
| Axios | HTTP requests and API integration |
| Vercel | Frontend deployment |

---

## Project Structure

```text
lendrixa/
├── public/
├── src/
│   ├── components/
│   ├── pages/
│   │   ├── CreditAssessment.jsx
│   │   └── ModelPerformance.jsx
│   ├── services/
│   │   └── api.js
│   ├── App.js
│   └── index.js
├── .env.example
├── .gitignore
├── package.json
├── tailwind.config.js
└── README.md
```

*The structure above highlights the main application files; additional components and configuration files may be present.*

---

## Getting Started

### Prerequisites

- Node.js
- npm
- Git
- A running Lendrixa FastAPI backend

### 1. Clone the Repository

```bash
git clone https://github.com/Shobhan-04/lendrixa-credit-risk-assessment.git

cd lendrixa-credit-risk-assessment/lendrixa-frontend/lendrixa
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Configure Environment Variables

Create a local environment file using the provided example:

```bash
cp .env.example .env.local
```

Set the backend API URL inside `.env.local`:

```env
REACT_APP_API_URL=http://127.0.0.1:8000
```

For production, the frontend uses the deployed backend:

```env
REACT_APP_API_URL=https://credit-ledger-80rn.onrender.com
```

**Note:** React environment variables are embedded during the build process. Restart the development server after changing environment variables.

Never commit private environment files or credentials.

### 4. Start the Development Server

```bash
npm start
```

Open the application:

([http://localhost:3000](http://localhost:3000))

### 5. Create a Production Build

```bash
npm run build
```

The optimized production build is generated in the `build/` directory.

---

## Backend Integration

The frontend communicates with the Lendrixa FastAPI backend using REST API requests.

**Backend URL:** ([https://credit-ledger-80rn.onrender.com/](https://credit-ledger-80rn.onrender.com/))

### API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check backend and model availability |
| POST | `/predict` | Generate credit risk predictions |
| POST | `/explain` | Retrieve SHAP-based explanations |
| GET | `/metrics` | Retrieve offline holdout evaluation metrics |

### Credit Assessment Form

The credit assessment interface (`src/pages/CreditAssessment.jsx`) contains 11 fixed input fields covering:

- Applicant information
- Loan request information
- Credit bureau information

The form fields are aligned with the backend API schema.

### API Configuration

The API service is implemented in:

`src/services/api.js`

The frontend detects available API endpoints using the backend's `/openapi.json` specification.

Endpoint overrides can be configured through the `OVERRIDES` object in `src/services/api.js` when required.

### CORS Configuration

The FastAPI backend must allow requests from the frontend origins through its `CORSMiddleware` configuration.

For local development, allow:

```text
http://localhost:3000
```

For production, allow:

```text
https://lendrixa.vercel.app
```

---

## Deployment — Vercel

The frontend is deployed on Vercel and connected to the GitHub repository.

### Deployment Steps

1. Open ([Vercel](https://vercel.com/))
2. Import the Lendrixa GitHub repository.
3. Configure the frontend project root directory:

   ```text
   lendrixa-frontend/lendrixa
   ```

4. Configure the environment variable:

   ```env
   REACT_APP_API_URL=https://credit-ledger-80rn.onrender.com
   ```

5. Use the following build settings:

   | Setting | Value |
   |---|---|
   | Framework Preset | Create React App |
   | Build Command | `npm run build` |
   | Output Directory | `build` |
   | Install Command | `npm install` |

6. Deploy the application.

The project's `vercel.json` configuration handles client-side routing.

### Production URL

([https://lendrixa.vercel.app/](https://lendrixa.vercel.app/))

---

## Testing and Validation

The frontend can be checked locally using:

```bash
npm run build
```

Verify the following integration points:

- Frontend successfully connects to the backend.
- Credit assessment form submits valid applicant information.
- Prediction responses are displayed correctly.
- Out-of-range input warnings are visible.
- SHAP explanations are rendered when available.
- Model performance information loads from the API.
- Client-side navigation works correctly.

The backend has a separate automated Pytest suite.

---

## Limitations and Responsible Use

Lendrixa is an educational and portfolio demonstration prototype.

- The frontend displays predictions generated by the underlying machine learning model.
- Loan amounts outside the model's observed training range may trigger warnings and produce unreliable predictions.
- Offline holdout metrics do not guarantee future or real-world performance.
- Model explanations describe feature contributions and do not establish causation.
- The application is not a production lending or credit approval system.

Predictions must not be used as the sole basis for actual lending decisions.

---

## Related Resources

- **Main Repository:** ([Lendrixa — GitHub](https://github.com/Shobhan-04/lendrixa-credit-risk-assessment))
- **Live Application:** ([Lendrixa — Vercel](https://lendrixa.vercel.app/))
- **Backend API:** ([FastAPI — Render](https://credit-ledger-80rn.onrender.com/))
- **API Documentation:** ([Swagger UI](https://credit-ledger-80rn.onrender.com/docs))

---

**Lendrixa — Making Credit Risk Modelling More Explainable.**
