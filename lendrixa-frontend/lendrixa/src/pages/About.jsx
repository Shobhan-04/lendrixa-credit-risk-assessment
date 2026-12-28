export default function About() {
  return (<div className="panel space-y-3">
    <p>Lendrixa is an explainable machine learning prototype for credit risk assessment, comparing Logistic Regression, Random Forest and XGBoost.</p>
    <h2 className="font-semibold">ML pipeline</h2>
    <ol className="list-decimal list-inside">{['Data collection', 'Exploratory data analysis', 'Data preprocessing', 'Class imbalance analysis', 'Outlier analysis', 'Model training', 'Hyperparameter tuning', 'Model evaluation', 'Probability calibration', 'Threshold optimization', 'SHAP explainability', 'API-based prediction'].map((s) => <li key={s}>{s}</li>)}</ol>
    <p className="text-amber-300">Lendrixa is an educational machine learning prototype designed to demonstrate credit risk modelling and explainable AI. Its predictions are not financial advice and must not be used as the sole basis for real lending decisions.</p>
  </div>);
}
