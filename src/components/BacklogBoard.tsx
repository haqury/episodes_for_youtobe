import { useMemo, useState } from 'react';
import { Search } from 'lucide-react';
import type { BacklogRow, PublishedRow } from '../types.ts';

interface BacklogBoardProps {
  channelSlug: string;
  backlog: BacklogRow[];
  published: PublishedRow[];
  onRefreshChannel: () => Promise<void>;
}

const STATUS_OPTIONS = [
  'idea',
  'Idea',
  'research',
  'skeleton_ready',
  'scripted',
  'ready',
  'published',
  'dropped',
];

export function BacklogBoard({
  channelSlug,
  backlog,
  published,
  onRefreshChannel,
}: BacklogBoardProps) {
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [priorityFilter, setPriorityFilter] = useState('ALL');
  const [updatingId, setUpdatingId] = useState<string | null>(null);

  const statuses = useMemo(
    () => Array.from(new Set(backlog.map((r) => r.Status).filter(Boolean))),
    [backlog],
  );
  const priorities = useMemo(
    () => Array.from(new Set(backlog.map((r) => r.Priority).filter(Boolean))),
    [backlog],
  );

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return backlog.filter((row) => {
      if (statusFilter !== 'ALL' && row.Status !== statusFilter) return false;
      if (priorityFilter !== 'ALL' && row.Priority !== priorityFilter) return false;
      if (!q) return true;
      return (
        row.ID?.toLowerCase().includes(q) ||
        row.Topic?.toLowerCase().includes(q) ||
        row.Topic_RU?.toLowerCase().includes(q) ||
        row.Angle?.toLowerCase().includes(q)
      );
    });
  }, [backlog, search, statusFilter, priorityFilter]);

  const handleStatusChange = async (id: string, nextStatus: string) => {
    setUpdatingId(id);
    try {
      await fetch(`/api/channels/${encodeURIComponent(channelSlug)}/backlog/status`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id, status: nextStatus }),
      });
      await onRefreshChannel();
    } finally {
      setUpdatingId(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h2 className="text-lg font-semibold text-slate-100">
              Production Backlog ({filtered.length} / {backlog.length})
            </h2>
            <p className="text-xs text-slate-400 mt-0.5">
              Backed by channels/{channelSlug}/backlog.csv
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5">
            <div className="relative">
              <Search className="w-3.5 h-3.5 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search ID, topic, words..."
                className="pl-8 pr-3 py-1.5 rounded-lg bg-[#0b0e14] border border-slate-800 text-xs text-slate-200 focus:outline-none focus:border-amber-500/50 w-56"
              />
            </div>

            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="px-3 py-1.5 rounded-lg bg-[#0b0e14] border border-slate-800 text-xs text-slate-200 focus:outline-none"
            >
              <option value="ALL">All Statuses</option>
              {statuses.map((s) => (
                <option key={s} value={s}>
                  {s}
                </option>
              ))}
            </select>

            <select
              value={priorityFilter}
              onChange={(e) => setPriorityFilter(e.target.value)}
              className="px-3 py-1.5 rounded-lg bg-[#0b0e14] border border-slate-800 text-xs text-slate-200 focus:outline-none"
            >
              <option value="ALL">All Priorities</option>
              {priorities.map((p) => (
                <option key={p} value={p}>
                  {p}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="mt-5 overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-800 text-slate-400">
                <th className="py-2.5 px-3 font-medium">ID</th>
                <th className="py-2.5 px-3 font-medium">Priority</th>
                <th className="py-2.5 px-3 font-medium">Topic &amp; Angle</th>
                <th className="py-2.5 px-3 font-medium">Expected</th>
                <th className="py-2.5 px-3 font-medium">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60">
              {filtered.map((row, idx) => (
                <tr key={`${row.ID}-${idx}`} className="hover:bg-slate-800/25">
                  <td className="py-3 px-3 font-mono text-amber-300 align-top whitespace-nowrap">
                    {row.ID}
                  </td>
                  <td className="py-3 px-3 align-top">
                    <span
                      className={`px-2 py-0.5 rounded font-mono text-[11px] ${
                        row.Priority === 'P0'
                          ? 'bg-rose-500/15 text-rose-300 border border-rose-500/25'
                          : 'bg-slate-800 text-slate-300'
                      }`}
                    >
                      {row.Priority || '—'}
                    </span>
                  </td>
                  <td className="py-3 px-3 align-top max-w-xl">
                    <div className="font-medium text-slate-100">{row.Topic}</div>
                    {row.Topic_RU && (
                      <div className="text-slate-400 mt-0.5">{row.Topic_RU}</div>
                    )}
                    {row.Angle && (
                      <div className="text-slate-500 mt-1 leading-relaxed line-clamp-2">
                        {row.Angle}
                      </div>
                    )}
                  </td>
                  <td className="py-3 px-3 align-top text-slate-400 whitespace-nowrap">
                    {row.Expected_Views || '—'}
                  </td>
                  <td className="py-3 px-3 align-top">
                    <select
                      value={row.Status}
                      disabled={updatingId === row.ID}
                      onChange={(e) => handleStatusChange(row.ID, e.target.value)}
                      className="px-2.5 py-1 rounded bg-[#0b0e14] border border-slate-700 text-xs text-slate-200 focus:outline-none focus:border-amber-500/50"
                    >
                      {Array.from(new Set([...STATUS_OPTIONS, row.Status])).map((opt) => (
                        <option key={opt} value={opt}>
                          {opt}
                        </option>
                      ))}
                    </select>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {filtered.length === 0 && (
            <div className="py-10 text-center text-xs text-slate-500">
              No backlog items match the current filters.
            </div>
          )}
        </div>
      </div>

      {published.length > 0 && (
        <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5">
          <h3 className="text-sm font-semibold text-slate-100 mb-3">
            Published Episodes ({published.length})
          </h3>
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse text-xs">
              <thead>
                <tr className="border-b border-slate-800 text-slate-400">
                  <th className="py-2 px-3">ID</th>
                  <th className="py-2 px-3">Topic</th>
                  <th className="py-2 px-3">Published</th>
                  <th className="py-2 px-3">Views 7d</th>
                  <th className="py-2 px-3">CTR</th>
                  <th className="py-2 px-3">AVD</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60">
                {published.map((pub, idx) => (
                  <tr key={`${pub.ID}-${idx}`}>
                    <td className="py-2.5 px-3 font-mono text-amber-300">{pub.ID}</td>
                    <td className="py-2.5 px-3 text-slate-200">{pub.Topic}</td>
                    <td className="py-2.5 px-3 text-slate-400">{pub.Publish_Date || '—'}</td>
                    <td className="py-2.5 px-3 text-slate-300">{pub.Views_7d || '—'}</td>
                    <td className="py-2.5 px-3 text-slate-300">{pub.CTR_Percent || '—'}</td>
                    <td className="py-2.5 px-3 text-slate-300">{pub.AVD_Percent || '—'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
