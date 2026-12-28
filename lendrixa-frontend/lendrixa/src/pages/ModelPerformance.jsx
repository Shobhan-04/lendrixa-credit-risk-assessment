import { useEffect, useState } from 'react';
import { get, message } from '../services/api';
import Result from '../components/Result';
export default function ModelPerformance({ contract }) {
  const [data, setData] = useState(null);
  const [error, setError] = useState('');
  const path = contract?.paths.metrics;
  useEffect(() => { if (path) get(path).then(setData).catch((e) => setError(message(e))); }, [path]);
  return (<section className="panel">
    <p className="mb-3">Configured threshold: 0.990 (not verified by the backend)</p>
    {data ? <Result data={data} /> : <p>{error || (path ? 'Loading…' : 'Performance data unavailable from backend.')}</p>}
  </section>);
}
