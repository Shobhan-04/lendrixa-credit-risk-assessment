import { Link } from 'react-router-dom';
import ModelPerformance from './ModelPerformance';
const STEPS = ['Applicant data', 'Data processing', 'ML model', 'Calibrated probability', 'Threshold classification', 'SHAP explanation'];
export default function Overview({ contract }) {
  return (<div className="space-y-5">
    <div><h2 className="text-3xl font-bold">Welcome to Lendrixa</h2><p className="text-slate-300 mb-4">Intelligent credit risk evaluation powered by machine learning and explainable AI.</p><Link className="btn inline-block" to="/assessment">Assess credit risk</Link></div>
    <ol className="panel grid sm:grid-cols-3 gap-3 list-decimal list-inside">{STEPS.map((s) => <li key={s}>{s}</li>)}</ol>
    <ModelPerformance contract={contract} />
    <p className="panel">Recent assessments: none stored.</p>
  </div>);
}
