# Lendrixa frontend
Educational prototype. Create React App, Tailwind.

## Run
    npm install
    cp .env.example .env.local   # set REACT_APP_API_URL
    npm start
    npm run build

## Backend
The form has 11 fixed fields (src/pages/CreditAssessment.jsx), checked against /openapi.json. Endpoints are detected from it; override in OVERRIDES (src/services/api.js).
Allow your frontend origins (http://localhost:3000 and the Vercel domain) in FastAPI CORSMiddleware.

## Vercel
Import the GitHub repo, set REACT_APP_API_URL, deploy. vercel.json handles client-side routes.
