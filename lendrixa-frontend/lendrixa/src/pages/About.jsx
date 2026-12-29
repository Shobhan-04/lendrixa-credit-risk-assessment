
export default function About() {
  const pipeline = [
    'Data Collection',
    'Exploratory Data Analysis (EDA)',
    'Data Preprocessing',
    'Class Imbalance Analysis',
    'Outlier Analysis',
    'Model Training',
    'Hyperparameter Tuning',
    'Model Evaluation',
    'Probability Calibration',
    'Decision Threshold Optimization',
    'SHAP-based Explainability',
    'API-based Prediction',
  ];

  return (
    <div className="panel space-y-6">
      <section className="space-y-2">
        <h1 className="text-xl font-semibold">About Lendrixa</h1>
        <p className="leading-relaxed">
          <strong>Lendrixa</strong> is an explainable machine learning
          prototype for credit risk assessment. It explores and compares
          three classification algorithms: Logistic Regression, Random
          Forest, and XGBoost.
        </p>
      </section>

      <section className="space-y-3">
        <h2 className="font-semibold text-lg">ML Pipeline</h2>
        <ol className="list-decimal list-inside space-y-2">
          {pipeline.map((step) => (
            <li key={step} className="leading-relaxed">
              {step}
            </li>
          ))}
        </ol>
      </section>

      <section className="space-y-3">
        <h2 className="font-semibold text-lg">
          Purpose and Limitations
        </h2>
        <p className="leading-relaxed">
          Lendrixa is an educational machine learning prototype designed
          to demonstrate credit risk modelling, model evaluation,
          probability calibration, and Explainable AI (XAI).
        </p>
        <p className="text-amber-300 leading-relaxed">
          It is intended for educational and portfolio demonstration
          purposes only. Its predictions do not constitute financial
          advice or actual credit decisions and must not be used as the
          sole basis for real-world lending decisions.
        </p>
      </section>

      <section className="border-t border-slate-700 pt-4">
        <p className="text-sm font-medium">
          Application Mode:{' '}
          <span className="text-emerald-400">
            Demo Mode — No account required
          </span>
        </p>
      </section>
    </div>
  );
}
