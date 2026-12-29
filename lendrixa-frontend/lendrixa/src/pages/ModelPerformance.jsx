import { useEffect, useState } from 'react';
import { get, message } from '../services/api';

const percent = (value) => `${(value * 100).toFixed(2)}%`;

function MetricCard({ label, value, description }) {
  return (
    <div className="rounded-lg border border-slate-700 bg-slate-900/60 p-4">
      <p className="text-sm text-slate-400">{label}</p>
      <p className="mt-2 text-2xl font-semibold text-cyan-300">{value}</p>
      {description && <p className="mt-1 text-xs text-slate-500">{description}</p>}
    </div>
  );
}

function Interval({ label, interval }) {
  return (
    <div className="flex justify-between gap-4 border-b border-slate-700 py-3">
      <span className="text-slate-400">{label}</span>
      <span className="font-medium">
        {percent(interval.lower)} – {percent(interval.upper)}
      </span>
    </div>
  );
}

export default function ModelPerformance({ contract }) {
  const [data, setData] = useState(null);
  const [error, setError] = useState('');
  const path = contract?.paths.metrics;

  useEffect(() => {
    if (!path) return;
    get(path).then(setData).catch((e) => setError(message(e)));
  }, [path]);

  if (!path) {
    return <section className="panel">Performance data unavailable from backend.</section>;
  }

  if (error) {
    return <section className="panel text-red-400" role="alert">{error}</section>;
  }

  if (!data) {
    return <section className="panel">Loading model performance…</section>;
  }

  const metrics = [
    ['Accuracy', data.accuracy],
    ['Precision', data.precision],
    ['Recall', data.recall],
    ['F1 Score', data.f1],
    ['Specificity', data.specificity],
    ['Balanced Accuracy', data.balanced_accuracy],
  ];

  const matrix = data.confusion_matrix;

  return (
    <section className="space-y-6">
      <div className="panel space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h2 className="text-lg font-semibold">Offline Holdout Evaluation</h2>
          <span className="rounded-full border border-cyan-700 px-3 py-1 text-xs text-cyan-300">
            Historical test results
          </span>
        </div>
        <p className="text-sm text-slate-400">
          {data.intended_use}
        </p>
        <div className="grid gap-3 sm:grid-cols-3">
          <div>
            <p className="text-xs text-slate-500">Dataset</p>
            <p className="text-sm">{data.dataset}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Test samples</p>
            <p className="text-sm">{data.test_samples.toLocaleString()}</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Classification threshold</p>
            <p className="text-sm">{data.threshold.toFixed(4)}</p>
          </div>
        </div>
        <p className="break-all text-xs text-slate-500">
          Dataset SHA-256: {data.dataset_sha256}
        </p>
      </div>

      <div>
        <h2 className="mb-3 text-lg font-semibold">Performance metrics</h2>
        <div className="grid grid-cols-2 gap-3 lg:grid-cols-3">
          {metrics.map(([label, value]) => (
            <MetricCard key={label} label={label} value={percent(value)} />
          ))}
        </div>
      </div>

      <div className="panel space-y-4">
        <h2 className="text-lg font-semibold">Confusion matrix</h2>
        <p className="text-sm text-slate-400">
          Actual outcomes compared with model predictions.
        </p>
        <div className="grid grid-cols-2 gap-3">
          <MetricCard label="True negatives (TN)" value={matrix.true_negative.toLocaleString()} />
          <MetricCard label="False positives (FP)" value={matrix.false_positive.toLocaleString()} />
          <MetricCard label="False negatives (FN)" value={matrix.false_negative.toLocaleString()} />
          <MetricCard label="True positives (TP)" value={matrix.true_positive.toLocaleString()} />
        </div>
      </div>

      <div className="panel space-y-2">
        <h2 className="text-lg font-semibold">95% Bootstrap confidence intervals</h2>
        <Interval label="F1 Score" interval={data.f1_confidence_interval_95} />
        <Interval label="Recall" interval={data.recall_confidence_interval_95} />
      </div>

      <div className="panel space-y-3">
        <h2 className="text-lg font-semibold">Evaluation limitations</h2>
        <ul className="list-disc space-y-2 pl-5 text-sm text-slate-400">
          {data.limitations.map((item, index) => <li key={index}>{item}</li>)}
        </ul>
      </div>
    </section>
  );
}
