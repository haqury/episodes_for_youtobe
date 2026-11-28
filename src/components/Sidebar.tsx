import {
  BookOpen,
  Film,
  KanbanSquare,
  Languages,
  Layers,
  MoonStar,
  Radio,
} from 'lucide-react';
import type { ChannelSummary } from '../types.ts';

export type ActiveTab =
  | 'overview'
  | 'episode'
  | 'backlog'
  | 'vocab'
  | 'docs';

interface SidebarProps {
  channels: ChannelSummary[];
  selectedSlug: string;
  onSelectChannel: (slug: string) => void;
  activeTab: ActiveTab;
  onSelectTab: (tab: ActiveTab) => void;
  hasSelectedEpisode: boolean;
}

export function Sidebar({
  channels,
  selectedSlug,
  onSelectChannel,
  activeTab,
  onSelectTab,
  hasSelectedEpisode,
}: SidebarProps) {
  const activeChannel = channels.find((c) => c.slug === selectedSlug);

  const navItems: Array<{
    id: ActiveTab;
    label: string;
    icon: typeof Layers;
    badge?: string | number;
    disabled?: boolean;
  }> = [
    {
      id: 'overview',
      label: 'Playlists & Channel',
      icon: Layers,
      badge: activeChannel ? activeChannel.episodeCount : undefined,
    },
    {
      id: 'episode',
      label: 'Episode Studio',
      icon: Film,
      disabled: !hasSelectedEpisode,
    },
    {
      id: 'backlog',
      label: 'Production Backlog',
      icon: KanbanSquare,
      badge: activeChannel ? activeChannel.backlogCount : undefined,
    },
    {
      id: 'vocab',
      label: 'Vocab A1–B2',
      icon: Languages,
      disabled: !activeChannel?.hasVocab,
    },
    {
      id: 'docs',
      label: 'Docs & Rules',
      icon: BookOpen,
    },
  ];

  return (
    <aside className="w-72 shrink-0 border-r border-slate-800/80 bg-[#0d1119] flex flex-col h-screen sticky top-0">
      <div className="px-5 py-5 border-b border-slate-800/80 flex items-center gap-3">
        <div className="w-9 h-9 rounded-lg bg-amber-500/15 border border-amber-500/30 flex items-center justify-center text-amber-400">
          <MoonStar className="w-5 h-5" />
        </div>
        <div className="min-w-0">
          <h1 className="text-sm font-semibold tracking-tight text-slate-100 truncate">
            LumaDream Studio
          </h1>
          <p className="text-xs text-slate-400 truncate">
            Sleep Stories &amp; Language Lab
          </p>
        </div>
      </div>

      <div className="px-4 py-4 border-b border-slate-800/80">
        <div className="text-[11px] font-medium uppercase tracking-wider text-slate-500 px-1 mb-2">
          Channels ({channels.length})
        </div>
        <div className="space-y-1">
          {channels.map((ch) => {
            const selected = ch.slug === selectedSlug;
            return (
              <button
                key={ch.slug}
                type="button"
                onClick={() => onSelectChannel(ch.slug)}
                className={`w-full text-left px-3 py-2 rounded-lg transition-colors flex items-center justify-between gap-2 ${
                  selected
                    ? 'bg-amber-500/15 text-amber-200 border border-amber-500/30'
                    : 'text-slate-300 hover:bg-slate-800/60 border border-transparent'
                }`}
              >
                <div className="min-w-0 flex items-center gap-2">
                  <Radio
                    className={`w-3.5 h-3.5 shrink-0 ${
                      selected ? 'text-amber-400' : 'text-slate-500'
                    }`}
                  />
                  <div className="min-w-0">
                    <div className="text-xs font-medium truncate">{ch.name}</div>
                    <div className="text-[11px] text-slate-500 truncate">
                      {ch.nativeLang.toUpperCase()} → {ch.targetLang.toUpperCase()} · {ch.episodeCount} ep
                    </div>
                  </div>
                </div>
                {ch.imageCount > 0 && (
                  <span className="text-[10px] px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 shrink-0">
                    {ch.imageCount} img
                  </span>
                )}
              </button>
            );
          })}
        </div>
      </div>

      <nav className="p-4 space-y-1 flex-1 overflow-y-auto">
        <div className="text-[11px] font-medium uppercase tracking-wider text-slate-500 px-1 mb-2">
          Workspace
        </div>
        {navItems.map((item) => {
          const Icon = item.icon;
          const active = activeTab === item.id;
          return (
            <button
              key={item.id}
              type="button"
              disabled={item.disabled}
              onClick={() => onSelectTab(item.id)}
              className={`w-full flex items-center justify-between px-3 py-2.5 rounded-lg text-sm transition-colors ${
                item.disabled
                  ? 'text-slate-600 cursor-not-allowed'
                  : active
                    ? 'bg-slate-800 text-slate-100 font-medium border border-slate-700/80'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/40'
              }`}
            >
              <span className="flex items-center gap-2.5">
                <Icon className={`w-4 h-4 ${active ? 'text-amber-400' : ''}`} />
                {item.label}
              </span>
              {item.badge !== undefined && (
                <span className="text-xs px-2 py-0.5 rounded-md bg-slate-900/90 text-slate-400 border border-slate-800">
                  {item.badge}
                </span>
              )}
            </button>
          );
        })}
      </nav>
    </aside>
  );
}
