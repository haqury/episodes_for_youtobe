import { useState } from 'react';
import {
  BookMarked,
  CheckCircle2,
  ChevronRight,
  FileText,
  Image as ImageIcon,
  Mic,
  Settings2,
  Sparkles,
} from 'lucide-react';
import type { ChannelDetail, EpisodeSummary, PlaylistInfo } from '../types.ts';

interface ChannelOverviewProps {
  channel: ChannelDetail;
  onOpenEpisode: (episodePath: string) => void;
}

export function ChannelOverview({ channel, onOpenEpisode }: ChannelOverviewProps) {
  const [selectedPlaylistId, setSelectedPlaylistId] = useState<string | null>(
    channel.playlists[0]?.id ?? null,
  );
  const [showConfigModal, setShowConfigModal] = useState(false);

  const activePlaylist: PlaylistInfo | null =
    channel.playlists.find((p) => p.id === selectedPlaylistId) ??
    channel.playlists[0] ??
    null;

  const { summary } = channel;
  const audio = summary.settings?.audio;
  const branding = summary.settings?.branding;

  return (
    <div className="space-y-6">
      {/* Header Banner */}
      <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <div className="flex items-center gap-2.5">
              <span className="text-xs font-mono px-2 py-0.5 rounded bg-amber-500/15 text-amber-300 border border-amber-500/25">
                {summary.handle}
              </span>
              <span className="text-xs text-slate-400">
                {summary.nativeLang.toUpperCase()} → {summary.targetLang.toUpperCase()}
              </span>
            </div>
            <h2 className="text-2xl font-semibold text-slate-100 mt-2">
              {summary.name}
            </h2>
          </div>

          <button
            type="button"
            onClick={() => setShowConfigModal((v) => !v)}
            className="inline-flex items-center gap-2 px-3.5 py-2 rounded-lg text-xs font-medium bg-slate-800/80 hover:bg-slate-800 text-slate-200 border border-slate-700/80 transition-colors"
          >
            <Settings2 className="w-3.5 h-3.5 text-amber-400" />
            {showConfigModal ? 'Hide Channel Config' : 'View channel_config.md'}
          </button>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mt-5">
          <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
            <div className="text-xs text-slate-400">Playlists / Series</div>
            <div className="text-xl font-semibold text-slate-100 mt-1">
              {summary.playlistCount}
            </div>
          </div>
          <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
            <div className="text-xs text-slate-400">Episodes on Disk</div>
            <div className="text-xl font-semibold text-slate-100 mt-1">
              {summary.episodeCount}
            </div>
          </div>
          <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
            <div className="text-xs text-slate-400">Scene Images</div>
            <div className="text-xl font-semibold text-amber-300 mt-1">
              {summary.imageCount}
            </div>
          </div>
          <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
            <div className="text-xs text-slate-400">Backlog Ideas</div>
            <div className="text-xl font-semibold text-slate-100 mt-1">
              {summary.backlogCount}
            </div>
          </div>
        </div>

        {(audio || branding) && (
          <div className="mt-4 pt-4 border-t border-slate-800/70 flex flex-wrap gap-4 text-xs text-slate-400">
            {audio?.voice_en && (
              <span className="inline-flex items-center gap-1.5">
                <Mic className="w-3.5 h-3.5 text-amber-400" />
                Voice EN: <strong className="text-slate-200 font-normal">{audio.voice_en}</strong>
              </span>
            )}
            {audio?.speech_rate && (
              <span>
                Rate: <strong className="text-slate-200 font-normal">{audio.speech_rate}</strong>
              </span>
            )}
            {audio?.ambient_volume !== undefined && (
              <span>
                Ambient: <strong className="text-slate-200 font-normal">{Math.round(audio.ambient_volume * 100)}%</strong>
              </span>
            )}
            {summary.settings?.visual?.default_animation_method && (
              <span>
                Render: <strong className="text-slate-200 font-normal">{summary.settings.visual.default_animation_method}</strong>
              </span>
            )}
          </div>
        )}

        {showConfigModal && channel.channelConfigMd && (
          <div className="mt-5 rounded-lg bg-[#0b0e14] border border-slate-800 p-4 max-h-96 overflow-y-auto">
            <pre className="text-xs text-slate-300 whitespace-pre-wrap font-mono leading-relaxed">
              {channel.channelConfigMd}
            </pre>
          </div>
        )}
      </div>

      {/* Playlists & Series Bible */}
      {channel.playlists.length > 0 && (
        <div className="space-y-4">
          <div className="flex flex-wrap items-center gap-2">
            {channel.playlists.map((pl) => {
              const active = activePlaylist?.id === pl.id;
              return (
                <button
                  key={pl.id}
                  type="button"
                  onClick={() => setSelectedPlaylistId(pl.id)}
                  className={`px-3.5 py-2 rounded-lg text-xs font-medium transition-colors border ${
                    active
                      ? 'bg-amber-500/15 text-amber-200 border-amber-500/40'
                      : 'bg-[#111622] text-slate-300 border-slate-800 hover:border-slate-700'
                  }`}
                >
                  <span className="font-mono text-amber-400 mr-1.5">{pl.id}</span>
                  {pl.title_en.split('|')[0].trim()}
                  <span className="ml-2 text-slate-500">({pl.episodes.length})</span>
                </button>
              );
            })}
          </div>

          {activePlaylist && (
            <div className="space-y-5">
              {activePlaylist.seriesBible && (
                <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5">
                  <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-amber-400 mb-3">
                    <BookMarked className="w-4 h-4" />
                    Series Bible · {activePlaylist.id}
                  </div>
                  <h3 className="text-base font-semibold text-slate-100">
                    {activePlaylist.title_en}
                  </h3>
                  {activePlaylist.title_ru && (
                    <p className="text-xs text-slate-400 mt-0.5">{activePlaylist.title_ru}</p>
                  )}
                  <div className="grid md:grid-cols-3 gap-4 mt-4 text-xs">
                    {activePlaylist.seriesBible.world_and_atmosphere?.en && (
                      <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
                        <div className="text-slate-400 font-medium mb-1">World &amp; Atmosphere</div>
                        <p className="text-slate-300 leading-relaxed">
                          {activePlaylist.seriesBible.world_and_atmosphere.en}
                        </p>
                      </div>
                    )}
                    {activePlaylist.seriesBible.characters_visual_lock?.en && (
                      <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
                        <div className="text-slate-400 font-medium mb-1">Visual Lock</div>
                        <p className="text-slate-300 leading-relaxed">
                          {activePlaylist.seriesBible.characters_visual_lock.en}
                        </p>
                      </div>
                    )}
                    {activePlaylist.seriesBible.lore_and_rules?.en && (
                      <div className="rounded-lg bg-[#0b0e14] border border-slate-800/80 p-3.5">
                        <div className="text-slate-400 font-medium mb-1">Lore &amp; Rules</div>
                        <p className="text-slate-300 leading-relaxed">
                          {activePlaylist.seriesBible.lore_and_rules.en}
                        </p>
                      </div>
                    )}
                  </div>
                </div>
              )}

              <EpisodeGrid
                episodes={activePlaylist.episodes}
                onOpenEpisode={onOpenEpisode}
              />
            </div>
          )}
        </div>
      )}

      {/* Standalone Episodes */}
      {channel.standaloneEpisodes.length > 0 && (
        <div className="space-y-3">
          <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-amber-400" />
            Channel Episodes ({channel.standaloneEpisodes.length})
          </h3>
          <EpisodeGrid
            episodes={channel.standaloneEpisodes}
            onOpenEpisode={onOpenEpisode}
          />
        </div>
      )}
    </div>
  );
}

function EpisodeGrid({
  episodes,
  onOpenEpisode,
}: {
  episodes: EpisodeSummary[];
  onOpenEpisode: (path: string) => void;
}) {
  if (episodes.length === 0) {
    return (
      <div className="rounded-xl border border-dashed border-slate-800 p-8 text-center text-sm text-slate-500">
        No episode directories found in this section yet.
      </div>
    );
  }

  return (
    <div className="grid sm:grid-cols-2 xl:grid-cols-3 gap-4">
      {episodes.map((ep) => (
        <button
          key={ep.path}
          type="button"
          onClick={() => onOpenEpisode(ep.path)}
          className="group text-left rounded-xl border border-slate-800/80 bg-[#111622] hover:border-amber-500/40 hover:bg-[#141b29] transition-all overflow-hidden flex flex-col"
        >
          {ep.thumbnailUrl ? (
            <div className="aspect-video w-full bg-slate-950 overflow-hidden relative">
              <img
                src={ep.thumbnailUrl}
                alt={ep.title}
                className="w-full h-full object-cover group-hover:scale-[1.02] transition-transform duration-300"
                loading="lazy"
              />
              <span className="absolute top-2.5 left-2.5 text-[11px] font-mono px-2 py-0.5 rounded bg-black/70 text-amber-300 border border-amber-500/30">
                {ep.id}
              </span>
              {ep.imageCount > 0 && (
                <span className="absolute bottom-2.5 right-2.5 text-[11px] px-2 py-0.5 rounded bg-black/70 text-slate-200 inline-flex items-center gap-1">
                  <ImageIcon className="w-3 h-3 text-amber-400" />
                  {ep.imageCount}
                </span>
              )}
            </div>
          ) : (
            <div className="px-4 pt-4 flex items-center justify-between">
              <span className="text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 text-amber-300">
                {ep.id}
              </span>
              <ChevronRight className="w-4 h-4 text-slate-600 group-hover:text-amber-400 transition-colors" />
            </div>
          )}

          <div className="p-4 flex-1 flex flex-col justify-between gap-3">
            <div>
              <h4 className="text-sm font-semibold text-slate-100 group-hover:text-amber-200 transition-colors line-clamp-2">
                {ep.title}
              </h4>
              {ep.titleRu && (
                <p className="text-xs text-slate-400 mt-1 line-clamp-2">{ep.titleRu}</p>
              )}
            </div>

            <div className="flex flex-wrap gap-1.5 text-[11px]">
              {ep.hasScript && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-300 border border-emerald-500/20">
                  <CheckCircle2 className="w-3 h-3" />
                  script.md
                </span>
              )}
              {ep.hasScriptRu && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-sky-500/10 text-sky-300 border border-sky-500/20">
                  <FileText className="w-3 h-3" />
                  RU
                </span>
              )}
              {ep.hasVisualPrompts && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-amber-500/10 text-amber-300 border border-amber-500/20">
                  Prompts
                </span>
              )}
              {ep.hasMetadata && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                  SEO
                </span>
              )}
            </div>
          </div>
        </button>
      ))}
    </div>
  );
}
