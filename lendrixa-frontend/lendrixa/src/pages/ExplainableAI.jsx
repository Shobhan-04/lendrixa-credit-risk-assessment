import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { BarChart, Bar, XAxis, YAxis, Tooltip, Cell, ResponsiveContainer } from 'recharts';
import { post, message } from '../services/api';
import Result from '../components/Result';

// Map your SHAP response to [{ feature, value }] here once its shape is confirmed.
const toContributions = () => null;

export default function ExplainableAI({ contract, session }) {
  const [data, setData] = useState(null);
  const [error, setError] = useState('');
  const path = contract?.paths.explain;
  useEffect(() => {
    if (path && session.payload) post(path, session.payload).then(setData).catch((e) => setError(message(e)));
  }, [path, session.payload]);
  if (!path) return <p className="panel">SHAP data is unavailable from the backend.</p>;
  if (!session.payload) return <p className="panel">No assessment yet. <Link className="text-cyan2 underline" to="/assessment">Assess an applicant</Link> to see the explanation.</p>;
  if (error) return <p role="alert" className="panel text-red-400">{error}</p>;
  if (!data) return <p className="panel">Loading explanation…</p>;
  const rows = toContributions(data);
  return (<section className="panel">
    <p className="mb-3 text-sm text-slate-400">SHAP output units are unverified. Do not read these values as percentage points of default probability.</p>
    {rows ? <ResponsiveContainer width="100%" height={Math.max(240, rows.length * 32)}>
      <BarChart data={rows} layout="vertical"><XAxis type="number" /><YAxis type="category" dataKey="feature" width={140} /><Tooltip />
        <Bar dataKey="value">{rows.map((r) => <Cell key={r.feature} fill={r.value > 0 ? '#f87171' : '#4ade80'} />)}</Bar></BarChart>
    </ResponsiveContainer> : <Result data={data} />}
  </section>);
}
