// Shows backend fields exactly as returned, with no renaming or rescaling.
export default function Result({ data }) {
  return (
    <dl className="divide-y divide-slate-700">
      {Object.entries(data && typeof data === 'object' ? data : { response: data }).map(([k, v]) => (
        <div key={k} className="grid sm:grid-cols-3 gap-2 py-2">
          <dt className="text-slate-400">{k}</dt>
          <dd className="sm:col-span-2 break-words">{v && typeof v === 'object' ? <pre className="overflow-x-auto text-sm">{JSON.stringify(v, null, 2)}</pre> : String(v)}</dd>
        </div>))}
    </dl>
  );
}
