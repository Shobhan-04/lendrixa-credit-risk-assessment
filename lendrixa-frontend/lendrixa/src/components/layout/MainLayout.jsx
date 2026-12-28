import { useState } from 'react';
import { NavLink, useLocation } from 'react-router-dom';
import { LayoutDashboard, ClipboardCheck, BarChart3, Gauge, Info, Menu } from 'lucide-react';
export const NAV = [['/', 'Overview', LayoutDashboard], ['/assessment', 'Credit assessment', ClipboardCheck], ['/explain', 'Explainable AI', BarChart3], ['/performance', 'Model performance', Gauge], ['/about', 'About Lendrixa', Info]];
export default function MainLayout({ status, children }) {
  const [open, setOpen] = useState(() => window.innerWidth >= 768);
  const title = NAV.find(([p]) => p === useLocation().pathname)?.[1] || 'Overview';
  return (
    <div className="min-h-screen md:flex">
      {open && <aside className="bg-slate2 border-r border-slate-700 md:w-60 p-4 shrink-0">
        <p className="text-xl font-bold tracking-wide">LENDRIXA</p>
        <p className="text-xs text-slate-400 mb-6">Intelligent Credit Risk Assessment</p>
        <nav>{NAV.map(([to, label, Icon]) => (
          <NavLink key={to} to={to} end onClick={() => window.innerWidth < 768 && setOpen(false)}
            className={({ isActive }) => `flex gap-3 items-center px-3 py-2 rounded border-l-2 ${isActive ? 'border-cyan2 bg-navy text-cyan2' : 'border-transparent text-slate-300 hover:bg-navy'}`}>
            <Icon size={18} />{label}</NavLink>))}</nav>
      </aside>}
      <div className="flex-1 min-w-0">
        <header className="flex flex-wrap items-center gap-3 border-b border-slate-700 px-5 py-3">
          <button aria-label="Toggle navigation" onClick={() => setOpen(!open)}><Menu /></button>
          <div><h1 className="font-semibold">{title}</h1><p className="text-xs text-slate-400">Lendrixa / {title}</p></div>
          <span role="status" className="ml-auto text-sm">API: {status}</span>
          <span className="text-sm text-slate-400">Demo user</span>
        </header>
        <main className="p-5 max-w-5xl">{children}</main>
      </div>
    </div>
  );
}
