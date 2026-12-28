import { useEffect, useState } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import MainLayout from './components/layout/MainLayout';
import Overview from './pages/Overview';
import CreditAssessment from './pages/CreditAssessment';
import ExplainableAI from './pages/ExplainableAI';
import ModelPerformance from './pages/ModelPerformance';
import About from './pages/About';
import { loadContract, message } from './services/api';
export default function App() {
  const [contract, setContract] = useState(null);
  const [status, setStatus] = useState('connecting…');
  const [session, setSession] = useState({});
  useEffect(() => {
    loadContract().then((c) => { setContract(c); setStatus('connected'); })
      .catch((e) => setStatus(`unavailable. ${message(e)}`));
  }, []);
  return (<MainLayout status={status}><Routes>
    <Route path="/" element={<Overview contract={contract} />} />
    <Route path="/assessment" element={<CreditAssessment contract={contract} session={session} setSession={setSession} />} />
    <Route path="/explain" element={<ExplainableAI contract={contract} session={session} />} />
    <Route path="/performance" element={<ModelPerformance contract={contract} />} />
    <Route path="/about" element={<About />} />
    <Route path="*" element={<Navigate to="/" />} />
  </Routes></MainLayout>);
}
