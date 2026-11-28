import { useMemo, useState } from 'react';
import { Search } from 'lucide-react';
import type { VocabRow } from '../types.ts';

interface VocabTrackerProps {
  words: VocabRow[];
  loading: boolean;
}

export function VocabTracker({ words, loading }: VocabTrackerProps) {
  const [search, setSearch] = useState('');
  const [cefr, setCefr] = useState('ALL');
  const [status, setStatus] = useState('ALL');
  const [page, setPage] = useState(0);
  const pageSize = 50;

  const stats = useMemo(() => {
    const covered = words.filter((w) => w.Status === 'covered').length;
    const byCefr: Record<string, { total: number; covered: number }> = {};
    for (const w of words) {
      const lvl = w.CEFR || 'Other';
      if (!byCefr[lvl]) byCefr[lvl] = { total: 0, covered: 0 };
      byCefr[lvl].total++;
      if (w.Status === 'covered') byCefr[lvl].covered++;
    }
    return { covered, total: words.length, byCefr };
  }, [words]);

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return words.filter((w) => {
      if (cefr !== 'ALL' && w.CEFR !== cefr) return false;
      if (status !== 'ALL' && w.Status !== status) return false;
      if (!q) return true;
      return (
        w.Word_ES?.toLowerCase().includes(q) ||
        w.Translation_EN?.toLowerCase().includes(q) ||
        w.Translation_RU?.toLowerCase().includes(q) ||
        w.Category?.toLowerCase().includes(q)
      );
    });
  }, [words, search, cefr, status]);

  const paged = filtered.slice(page * pageSize, (page + 1) * pageSize);
  const totalPages = Math.max(1, Math.ceil(filtered.length / pageSize));

  if (loading) {
    return (
      <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-12 text-center text-sm text-slate-400">
        Loading vocabulary master table...
      </div>
    );
  }

  return (
    <div className="space-y-5">
      <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h2 className="text-lg font-semibold text-slate-100">
              Vocabulary Master (A1–B2)
            </h2>
            <p className="text-xs text-slate-400 mt-0.5">
              {stats.covered.toLocaleString()} of {stats.total.toLocaleString()} words covered in scripted episodes
            </p>
          </div>
          <div className="text-xs font-mono px-3 py-1.5 rounded-lg bg-amber-500/15 text-amber-300 border border-amber-500/30">
            {stats.total > 0 ? Math.round((stats.covered / stats.total) * 100) : 0}% Coverage
          </div>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
          {['A1', 'A2', 'B1', 'B2'].map((lvl) => {
            const info = stats.byCefr[lvl] ?? { total: 0, covered: 0 };
            return (
              <div
                key={lvl}
                className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3"
              >
                <div className="flex items-center justify-between text-xs">
                  <span className="font-mono font-semibold text-amber-300">{lvl}</span>
                  <span className="text-slate-400">
                    {info.covered} / {info.total}
                  </span>
                </div>
                <progress
                  max={info.total || 1}
                  value={info.covered}
                  className="mt-2 w-full h-1.5 rounded-full overflow-hidden [&::-webkit-progress-bar]:bg-slate-800 [&::-webkit-progress-value]:bg-amber-400 [&::-moz-progress-bar]:bg-amber-400"
                />
              </div>
            );
          })}
        </div>

        <div className="flex flex-wrap items-center gap-2.5 pt-2">
          <div className="relative">
            <Search className="w-3.5 h-3.5 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={search}
              onChange={(e) => {
                setSearch(e.target.value);
                setPage(0);
              }}
              placeholder="Search Spanish, EN, RU..."
              className="pl-8 pr-3 py-1.5 rounded-lg bg-[#0b0e14] border border-slate-800 text-xs text-slate-200 focus:outline-none focus:border-amber-500/50 w-60"
            />
          </div>

          <select
            value={cefr}
            onChange={(e) => {
              setCefr(e.target.value);
              setPage(0);
            }}
            className="px-3 py-1.5 rounded-lg bg-[#0b0e14] border border-slate-800 text-xs text-slate-200"
          >
            <option value="ALL">All CEFR Levels</option>
            <option value="A1">A1</option>
            <option value="A2">A2</option>
            <option value="B1">B1</option>
            <option value="B2">B2</option>
          </select>

          <select
            value={status}
            onChange={(e) => {
              setStatus(e.target.value);
              setPage(0);
            }}
            className="px-3 py-1.5 rounded-lg bg-[#0b0e14] border border-slate-800 text-xs text-slate-200"
          >
            <option value="ALL">All Statuses</option>
            <option value="covered">covered</option>
            <option value="todo">todo</option>
          </select>

          <span className="text-xs text-slate-500 ml-auto">
            Showing {filtered.length.toLocaleString()} results
          </span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-800 text-slate-400">
                <th className="py-2 px-3">Word (ES)</th>
                <th className="py-2 px-3">English</th>
                <th className="py-2 px-3">Russian</th>
                <th className="py-2 px-3">CEFR</th>
                <th className="py-2 px-3">POS / Category</th>
                <th className="py-2 px-3">Status</th>
                <th className="py-2 px-3">Episodes</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60">
              {paged.map((w) => (
                <tr key={w.ID} className="hover:bg-slate-800/25">
                  <td className="py-2.5 px-3 font-medium text-sky-200">
                    {w.Word_ES}
                  </td>
                  <td className="py-2.5 px-3 text-slate-200">{w.Translation_EN}</td>
                  <td className="py-2.5 px-3 text-slate-400">{w.Translation_RU}</td>
                  <td className="py-2.5 px-3 font-mono text-amber-300">{w.CEFR}</td>
                  <td className="py-2.5 px-3 text-slate-400">
                    {w.POS} · {w.Category}
                  </td>
                  <td className="py-2.5 px-3">
                    <span
                      className={`px-2 py-0.5 rounded text-[11px] ${
                        w.Status === 'covered'
                          ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/25'
                          : 'bg-slate-800 text-slate-400'
                      }`}
                    >
                      {w.Status}
                    </span>
                  </td>
                  <td className="py-2.5 px-3 font-mono text-[11px] text-slate-400 max-w-xs truncate">
                    {w.Episode_IDs || '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="flex items-center justify-between pt-2 border-t border-slate-800/80 text-xs text-slate-400">
          <span>
            Page {page + 1} of {totalPages}
          </span>
          <div className="flex gap-2">
            <button
              type="button"
              disabled={page === 0}
              onClick={() => setPage((p) => Math.max(0, p - 1))}
              className="px-3 py-1 rounded bg-slate-800 text-slate-200 disabled:opacity-40"
            >
              Previous
            </button>
            <button
              type="button"
              disabled={page + 1 >= totalPages}
              onClick={() => setPage((p) => Math.min(totalPages - 1, p + 1))}
              className="px-3 py-1 rounded bg-slate-800 text-slate-200 disabled:opacity-40"
            >
              Next
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
