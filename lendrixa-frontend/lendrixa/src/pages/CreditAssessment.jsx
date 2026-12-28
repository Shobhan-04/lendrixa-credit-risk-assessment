import { useEffect, useState } from 'react';
import { useForm } from 'react-hook-form';
import { requestFields, post, message } from '../services/api';
import Result from '../components/Result';

// Keys and dropdown codes follow the public "credit risk dataset" naming.
// Confirm them against your backend schema.
const SECTIONS = [
  ['01 — Applicant', [
    { name: 'person_age', label: 'Age', unit: 'years', min: 18, integer: true },
    { name: 'person_income', label: 'Annual income', unit: '₹', min: 1 },
    { name: 'person_home_ownership', label: 'Home ownership', options: ['RENT', 'OWN', 'MORTGAGE', 'OTHER'] },
    { name: 'person_emp_length', label: 'Employment length', unit: 'years', min: 0 },
  ]],
  ['02 — Loan request', [
    { name: 'loan_intent', label: 'Purpose', options: ['PERSONAL', 'EDUCATION', 'MEDICAL', 'VENTURE', 'HOMEIMPROVEMENT', 'DEBTCONSOLIDATION'] },
    { name: 'loan_grade', label: 'Loan grade', options: ['A', 'B', 'C', 'D', 'E', 'F', 'G'] },
    { name: 'loan_amnt', label: 'Loan amount', unit: '₹', min: 1 },
    { name: 'loan_int_rate', label: 'Interest rate', unit: '%', min: 0 },
    { name: 'loan_percent_income', label: 'Loan as % of income', unit: 'ratio', min: 0, hint: 'Calculated from income and loan amount — edit if you need to override it.' },
  ]],
  ['03 — Credit bureau file', [
    { name: 'cb_person_default_on_file', label: 'Prior default on file', options: ['N', 'Y'] },
    { name: 'cb_person_cred_hist_length', label: 'Credit history length', unit: 'years', min: 0, integer: true },
  ]],
];
const FIELDS = SECTIONS.flatMap(([, f]) => f);

export default function CreditAssessment({ contract, session, setSession }) {
  const { register, handleSubmit, reset, watch, setValue, formState: { errors, isSubmitting } } = useForm();
  const [error, setError] = useState('');
  const [override, setOverride] = useState(false);
  const path = contract?.paths.predict;
  const schema = (path && requestFields(contract.spec, path)) || [];
  const unmatched = schema.length
    ? [...FIELDS.filter((f) => !schema.some((s) => s.name === f.name)), ...schema.filter((s) => s.required && !FIELDS.some((f) => f.name === s.name))].map((f) => f.name)
    : [];
  const income = watch('person_income');
  const amount = watch('loan_amnt');
  useEffect(() => {
    if (!override) setValue('loan_percent_income', Number(income) > 0 && Number(amount) > 0 ? (amount / income).toFixed(2) : '');
  }, [income, amount, override, setValue]);

  const submit = async (values) => {
    setError(''); setSession({});
    const payload = {};
    FIELDS.forEach((f) => { payload[f.name] = f.options ? values[f.name] : Number(values[f.name]); });
    try {
      const result = await post(path, payload);
      if (!result || typeof result !== 'object') throw new Error('Unexpected response from the backend.');
      setSession({ payload, result, time: new Date().toLocaleString() });
    } catch (e) { setError(message(e)); }
  };

  return (<div className="space-y-5">
    <form onSubmit={handleSubmit(submit)} className="space-y-5" noValidate>
      {SECTIONS.map(([title, fields]) => (
        <fieldset key={title} className="panel">
          <legend className="font-semibold px-1">{title}</legend>
          <div className="grid sm:grid-cols-2 gap-4">
            {fields.map((f) => {
              const options = schema.find((s) => s.name === f.name)?.enum || f.options;
              const rules = register(f.name, {
                required: 'Required',
                onChange: f.name === 'loan_percent_income' ? () => setOverride(true) : undefined,
                validate: (v) => {
                  if (f.options) return true;
                  if (Number(v) < f.min) return `Minimum is ${f.min}`;
                  return !f.integer || Number.isInteger(Number(v)) || 'Enter a whole number';
                },
              });
              return (<label key={f.name} className="block text-sm">{f.label}{f.unit && <span className="text-slate-400"> ({f.unit})</span>}
                {options ? <select className="field mt-1" {...rules}><option value="">Select</option>{options.map((o) => <option key={o} value={o}>{o}</option>)}</select>
                  : <input className="field mt-1" type="number" step="any" {...rules} />}
                {f.hint && <span className="block text-slate-400">{f.hint}</span>}
                {errors[f.name] && <span role="alert" className="block text-red-400">{errors[f.name].message}</span>}
              </label>);
            })}
          </div>
        </fieldset>))}
      {unmatched.length > 0 && <p role="alert" className="panel text-amber-300">Form and backend field names differ: {unmatched.join(', ')}</p>}
      {!path && <p className="text-amber-300">Assessment is disabled until the backend prediction endpoint is available.</p>}
      <div className="flex gap-3">
        <button className="btn" disabled={!path || unmatched.length > 0 || isSubmitting}>{isSubmitting ? 'Assessing…' : 'Assess credit risk'}</button>
        <button type="button" onClick={() => { reset(); setOverride(false); setSession({}); setError(''); }}>Reset</button>
      </div>
    </form>
    {error && <p role="alert" className="panel text-red-400">{error}</p>}
    {session.result && <section className="panel"><h2 className="font-semibold">Model output</h2>
      <p className="text-sm text-slate-400 mb-2">Received {session.time}. This is not a loan approval or rejection.</p><Result data={session.result} /></section>}
  </div>);
}
