import { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  ArrowLeft,
  CheckCircle2,
  Clock,
  FileCode2,
  Image as ImageIcon,
  Pause,
  Play,
  Save,
  ShieldCheck,
  Sparkles,
  Volume2,
  XCircle,
} from 'lucide-react';
import type { EpisodeDetail } from '../types.ts';
import {
  analyzeScript,
  parseVisualPrompts,
  type ScriptSegment,
} from '../utils/scriptAnalyzer.ts';

interface EpisodeStudioProps {
  episode: EpisodeDetail;
  targetLang: string;
  onBack: () => void;
  onReloadEpisode: (path: string) => Promise<void>;
}

type StudioSubTab = 'reader' | 'editor' | 'storyboard' | 'audit';
type EditableFileName =
  | 'script.md'
  | 'script_ru.md'
  | 'visual_prompts.md'
  | 'metadata.md'
  | 'episode_config.json'
  | 'review.json';

export function EpisodeStudio({
  episode,
  targetLang,
  onBack,
  onReloadEpisode,
}: EpisodeStudioProps) {
  const [subTab, setSubTab] = useState<StudioSubTab>('reader');
  const [activeBlockIdx, setActiveBlockIdx] = useState(0);
  const [speakingLine, setSpeakingLine] = useState<number | null>(null);

  const [editFile, setEditFile] = useState<EditableFileName>('script.md');
  const [drafts, setDrafts] = useState<Record<EditableFileName, string>>({
    'script.md': episode.script,
    'script_ru.md': episode.scriptRu,
    'visual_prompts.md': episode.visualPrompts,
    'metadata.md': episode.metadata,
    'episode_config.json': episode.config ? JSON.stringify(episode.config, null, 2) : '',
    'review.json': episode.review ? JSON.stringify(episode.review, null, 2) : '',
  });
  const [saving, setSaving] = useState(false);
  const [saveFeedback, setSaveFeedback] = useState<string | null>(null);

  useEffect(() => {
    setDrafts({
      'script.md': episode.script,
      'script_ru.md': episode.scriptRu,
      'visual_prompts.md': episode.visualPrompts,
      'metadata.md': episode.metadata,
      'episode_config.json': episode.config ? JSON.stringify(episode.config, null, 2) : '',
      'review.json': episode.review ? JSON.stringify(episode.review, null, 2) : '',
    });
    setActiveBlockIdx(0);
    setSaveFeedback(null);
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    setSpeakingLine(null);
  }, [episode]);

  const analysis = useMemo(
    () => analyzeScript(drafts['script.md'], drafts['visual_prompts.md'], targetLang),
    [drafts, targetLang],
  );

  const prompts = useMemo(
    () => parseVisualPrompts(drafts['visual_prompts.md']),
    [drafts],
  );

  const activeBlock = analysis.blocks[activeBlockIdx] ?? analysis.blocks[0] ?? null;

  const speakSegment = (seg: ScriptSegment) => {
    if (typeof window === 'undefined' || !('speechSynthesis' in window) || !seg.text) {
      return;
    }
    if (speakingLine === seg.lineNumber) {
      window.speechSynthesis.cancel();
      setSpeakingLine(null);
      return;
    }
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(seg.text);
    if (seg.lang === 'target') {
      utter.lang = targetLang === 'es' ? 'es-ES' : targetLang === 'en' ? 'en-US' : targetLang;
    } else {
      utter.lang = 'en-US';
    }
    utter.rate = seg.speed ? Math.max(0.65, Math.min(1.1, seg.speed)) : 0.85;
    utter.onend = () => setSpeakingLine(null);
    utter.onerror = () => setSpeakingLine(null);
    setSpeakingLine(seg.lineNumber);
    window.speechSynthesis.speak(utter);
  };

  const handleSave = async () => {
    setSaving(true);
    setSaveFeedback(null);
    try {
      const res = await fetch('/api/episode/save', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          episodePath: episode.summary.path,
          fileName: editFile,
          content: drafts[editFile],
        }),
      });
      const data = (await res.json()) as { ok?: boolean; error?: string };
      if (!res.ok) {
        setSaveFeedback(data.error || 'Failed to save file');
      } else {
        setSaveFeedback(`Saved ${editFile}`);
        await onReloadEpisode(episode.summary.path);
      }
    } catch {
      setSaveFeedback('Network error while saving');
    } finally {
      setSaving(false);
    }
  };

  const errorCount = analysis.issues.filter((i) => i.severity === 'error').length;
  const warnCount = analysis.issues.filter((i) => i.severity === 'warning').length;

  return (
    <div className="space-y-5">
      {/* Episode Top Bar */}
      <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="space-y-1.5">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 text-xs text-slate-400 hover:text-amber-300 transition-colors"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Back to Channel
            </button>
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="text-xs font-mono px-2 py-0.5 rounded bg-amber-500/15 text-amber-300 border border-amber-500/30">
                {episode.summary.id}
              </span>
              {episode.summary.playlistId && (
                <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                  {episode.summary.playlistId}
                </span>
              )}
              <h2 className="text-xl font-semibold text-slate-100">
                {episode.summary.title}
              </h2>
            </div>
            {episode.summary.titleRu && (
              <p className="text-xs text-slate-400">{episode.summary.titleRu}</p>
            )}
            {typeof episode.idea?.angle === 'string' && (
              <p className="text-xs text-slate-300/90 max-w-4xl pt-1 leading-relaxed">
                {episode.idea.angle}
              </p>
            )}
          </div>

          <div className="flex flex-wrap gap-2 text-xs">
            <div className="px-3 py-2 rounded-lg bg-[#0b0e14] border border-slate-800">
              <div className="text-slate-500">Words</div>
              <div className="font-semibold text-slate-100">
                {analysis.totalWords.toLocaleString()}
              </div>
            </div>
            <div className="px-3 py-2 rounded-lg bg-[#0b0e14] border border-slate-800">
              <div className="text-slate-500">Unique Speech</div>
              <div className="font-semibold text-slate-100">
                ~{analysis.estimatedMinutes} min
              </div>
            </div>
            <div className="px-3 py-2 rounded-lg bg-[#0b0e14] border border-slate-800">
              <div className="text-slate-500">Images</div>
              <div className="font-semibold text-amber-300">
                {episode.images.length} / {prompts.length || episode.images.length}
              </div>
            </div>
          </div>
        </div>

        {/* Sub-navigation */}
        <div className="flex flex-wrap items-center gap-2 mt-5 pt-4 border-t border-slate-800/80">
          <button
            type="button"
            onClick={() => setSubTab('reader')}
            className={`inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-medium transition-colors ${
              subTab === 'reader'
                ? 'bg-amber-500/15 text-amber-200 border border-amber-500/35'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent'
            }`}
          >
            <Volume2 className="w-3.5 h-3.5" />
            Script Reader &amp; Audio Preview
          </button>
          <button
            type="button"
            onClick={() => setSubTab('editor')}
            className={`inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-medium transition-colors ${
              subTab === 'editor'
                ? 'bg-amber-500/15 text-amber-200 border border-amber-500/35'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent'
            }`}
          >
            <FileCode2 className="w-3.5 h-3.5" />
            Markdown &amp; JSON Editor
          </button>
          <button
            type="button"
            onClick={() => setSubTab('storyboard')}
            className={`inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-medium transition-colors ${
              subTab === 'storyboard'
                ? 'bg-amber-500/15 text-amber-200 border border-amber-500/35'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent'
            }`}
          >
            <ImageIcon className="w-3.5 h-3.5" />
            Storyboard ({episode.images.length})
          </button>
          <button
            type="button"
            onClick={() => setSubTab('audit')}
            className={`inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-medium transition-colors ${
              subTab === 'audit'
                ? 'bg-amber-500/15 text-amber-200 border border-amber-500/35'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent'
            }`}
          >
            <ShieldCheck className="w-3.5 h-3.5" />
            Quality Audit
            {(errorCount > 0 || warnCount > 0) && (
              <span className="ml-1 px-1.5 py-0.2 rounded bg-amber-500/20 text-amber-300 text-[10px]">
                {errorCount + warnCount}
              </span>
            )}
          </button>
        </div>
      </div>

      {/* TAB 1: Script Reader & Voice Preview */}
      {subTab === 'reader' && (
        <div className="grid lg:grid-cols-12 gap-5">
          {/* Block Selector */}
          <div className="lg:col-span-3 space-y-3">
            <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-4">
              <div className="text-xs font-medium uppercase tracking-wider text-slate-400 mb-3">
                Script Blocks ({analysis.blocks.length})
              </div>
              {analysis.blocks.length === 0 ? (
                <p className="text-xs text-slate-500">No blocks parsed.</p>
              ) : (
                <div className="space-y-1 max-h-[60vh] overflow-y-auto pr-1">
                  {analysis.blocks.map((block, idx) => {
                    const active = idx === activeBlockIdx;
                    const targetCount = block.segments.filter((s) => s.lang === 'target').length;
                    return (
                      <button
                        key={`${block.name}-${idx}`}
                        type="button"
                        onClick={() => setActiveBlockIdx(idx)}
                        className={`w-full text-left px-3 py-2 rounded-lg text-xs transition-colors flex items-center justify-between gap-2 ${
                          active
                            ? 'bg-amber-500/15 text-amber-200 border border-amber-500/30'
                            : 'text-slate-300 hover:bg-slate-800/60 border border-transparent'
                        }`}
                      >
                        <span className="truncate font-mono">{block.name}</span>
                        {targetCount > 0 && (
                          <span className="text-[10px] px-1.5 py-0.5 rounded bg-sky-500/15 text-sky-300 shrink-0">
                            {targetCount} {targetLang.toUpperCase()}
                          </span>
                        )}
                      </button>
                    );
                  })}
                </div>
              )}

              {analysis.playlistSequence.length > 0 && (
                <div className="mt-4 pt-4 border-t border-slate-800/80">
                  <div className="text-[11px] font-medium uppercase tracking-wider text-amber-400 mb-2">
                    Playlist Sequence
                  </div>
                  <div className="space-y-1.5">
                    {analysis.playlistSequence.map((line, i) => (
                      <div
                        key={i}
                        className="text-[11px] font-mono text-slate-400 bg-[#0b0e14] border border-slate-800/80 rounded p-2 break-words"
                      >
                        {line}
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Segments Stream */}
          <div className="lg:col-span-9">
            <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5 space-y-3">
              <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
                <div>
                  <h3 className="text-sm font-semibold text-slate-100 font-mono">
                    {activeBlock ? activeBlock.name : 'Script Content'}
                  </h3>
                  <p className="text-xs text-slate-400 mt-0.5">
                    Click the play icon on any line to audition pacing via browser speech synthesis.
                  </p>
                </div>
                <div className="flex gap-2 text-xs text-slate-400">
                  <span>Native: {analysis.nativeSegments}</span>
                  <span>·</span>
                  <span className="text-sky-300">
                    Target ({targetLang.toUpperCase()}): {analysis.targetSegments}
                  </span>
                </div>
              </div>

              {!activeBlock ? (
                <div className="py-12 text-center text-sm text-slate-500">
                  No script content available for this episode.
                </div>
              ) : (
                <div className="space-y-2.5 max-h-[68vh] overflow-y-auto pr-1">
                  {activeBlock.segments.map((seg, i) => {
                    if (seg.type === 'pause') {
                      return (
                        <div
                          key={`pause-${i}`}
                          className="flex items-center gap-2 py-1 px-3 text-[11px] font-mono text-slate-500"
                        >
                          <Clock className="w-3 h-3" />
                          <span>PAUSE {seg.pauseSec}s</span>
                          <div className="flex-1 h-px bg-slate-800/70" />
                        </div>
                      );
                    }

                    const isSpeaking = speakingLine === seg.lineNumber;
                    const badgeColor =
                      seg.lang === 'target'
                        ? 'bg-sky-500/15 text-sky-300 border-sky-500/30'
                        : seg.lang === 'translate'
                          ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30'
                          : 'bg-slate-800 text-slate-300 border-slate-700';

                    return (
                      <div
                        key={`seg-${seg.lineNumber}-${i}`}
                        className={`rounded-lg border p-3.5 transition-colors flex items-start justify-between gap-3 ${
                          seg.lang === 'target'
                            ? 'bg-sky-950/20 border-sky-500/25'
                            : seg.lang === 'translate'
                              ? 'bg-emerald-950/15 border-emerald-500/20'
                              : 'bg-[#0b0e14] border-slate-800/80'
                        }`}
                      >
                        <div className="space-y-1.5 min-w-0 flex-1">
                          {(seg.id || seg.slot) && (
                            <div className="flex flex-wrap items-center gap-1.5 text-[11px] font-mono">
                              {seg.id && (
                                <span className="px-1.5 py-0.5 rounded bg-slate-900 text-amber-300 border border-slate-800">
                                  #{seg.id}
                                </span>
                              )}
                              {seg.slot && (
                                <span className={`px-1.5 py-0.5 rounded border ${badgeColor}`}>
                                  {seg.slot}
                                </span>
                              )}
                              {seg.speed !== undefined && (
                                <span className="text-slate-500">{seg.speed}x</span>
                              )}
                            </div>
                          )}
                          <p
                            className={`text-sm leading-relaxed ${
                              seg.lang === 'target'
                                ? 'text-sky-100 font-medium'
                                : seg.lang === 'translate'
                                  ? 'text-emerald-200/90 italic'
                                  : 'text-slate-200'
                            }`}
                          >
                            {seg.text}
                          </p>
                        </div>

                        <button
                          type="button"
                          onClick={() => speakSegment(seg)}
                          title={isSpeaking ? 'Stop audio' : 'Audition line'}
                          className={`p-2 rounded-lg border shrink-0 transition-colors ${
                            isSpeaking
                              ? 'bg-amber-500/20 text-amber-300 border-amber-500/40'
                              : 'bg-slate-900/80 text-slate-400 hover:text-amber-300 border-slate-800'
                          }`}
                        >
                          {isSpeaking ? (
                            <Pause className="w-3.5 h-3.5" />
                          ) : (
                            <Play className="w-3.5 h-3.5" />
                          )}
                        </button>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: Markdown & JSON Editor */}
      {subTab === 'editor' && (
        <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap gap-1.5">
              {(
                [
                  'script.md',
                  'script_ru.md',
                  'visual_prompts.md',
                  'metadata.md',
                  'episode_config.json',
                  'review.json',
                ] as EditableFileName[]
              ).map((file) => (
                <button
                  key={file}
                  type="button"
                  onClick={() => {
                    setEditFile(file);
                    setSaveFeedback(null);
                  }}
                  className={`px-3 py-1.5 rounded-lg text-xs font-mono transition-colors border ${
                    editFile === file
                      ? 'bg-amber-500/15 text-amber-200 border-amber-500/40'
                      : 'bg-[#0b0e14] text-slate-400 border-slate-800 hover:text-slate-200'
                  }`}
                >
                  {file}
                </button>
              ))}
            </div>

            <div className="flex items-center gap-3">
              {saveFeedback && (
                <span className="text-xs text-emerald-300">{saveFeedback}</span>
              )}
              <button
                type="button"
                onClick={handleSave}
                disabled={saving}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs font-medium bg-amber-500 hover:bg-amber-400 text-slate-950 transition-colors disabled:opacity-50"
              >
                <Save className="w-3.5 h-3.5" />
                {saving ? 'Saving...' : `Save ${editFile}`}
              </button>
            </div>
          </div>

          <textarea
            value={drafts[editFile]}
            onChange={(e) =>
              setDrafts((prev) => ({ ...prev, [editFile]: e.target.value }))
            }
            spellCheck={false}
            placeholder={`No content yet for ${editFile}...`}
            className="w-full h-[64vh] rounded-lg bg-[#0b0e14] border border-slate-800 p-4 text-xs font-mono text-slate-200 leading-relaxed focus:outline-none focus:border-amber-500/50 resize-none"
          />
        </div>
      )}

      {/* TAB 3: Storyboard & Review */}
      {subTab === 'storyboard' && (
        <div className="space-y-5">
          {episode.review && (
            <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5">
              <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-amber-400 mb-3">
                <Sparkles className="w-4 h-4" />
                Render &amp; Animation Config (review.json)
              </div>
              <pre className="text-xs font-mono text-slate-300 bg-[#0b0e14] border border-slate-800 rounded-lg p-3.5 overflow-x-auto">
                {JSON.stringify(episode.review, null, 2)}
              </pre>
            </div>
          )}

          {episode.images.length === 0 && prompts.length === 0 ? (
            <div className="rounded-xl border border-dashed border-slate-800 p-12 text-center text-sm text-slate-500">
              No scene images or visual prompts generated for this episode yet.
            </div>
          ) : (
            <div className="grid sm:grid-cols-2 xl:grid-cols-3 gap-4">
              {Array.from({
                length: Math.max(episode.images.length, prompts.length),
              }).map((_, idx) => {
                const img = episode.images[idx];
                const prompt = prompts[idx];
                return (
                  <div
                    key={idx}
                    className="rounded-xl border border-slate-800/80 bg-[#111622] overflow-hidden flex flex-col"
                  >
                    {img ? (
                      <div className="aspect-video bg-slate-950 relative">
                        <img
                          src={img.url}
                          alt={img.name}
                          className="w-full h-full object-cover"
                          loading="lazy"
                        />
                        <span className="absolute top-2 left-2 text-[11px] font-mono px-2 py-0.5 rounded bg-black/75 text-amber-300">
                          {img.name}
                        </span>
                      </div>
                    ) : (
                      <div className="aspect-video bg-[#0b0e14] border-b border-slate-800 flex items-center justify-center text-xs text-slate-500">
                        Frame #{String(idx + 1).padStart(2, '0')} not rendered
                      </div>
                    )}
                    <div className="p-3.5 text-xs text-slate-300 leading-relaxed flex-1">
                      <span className="text-[10px] font-mono uppercase text-amber-400 block mb-1">
                        Prompt #{String(idx + 1).padStart(2, '0')}
                      </span>
                      {prompt || <span className="text-slate-500">No matching PROMPT line</span>}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* TAB 4: Quality Audit */}
      {subTab === 'audit' && (
        <div className="rounded-xl border border-slate-800/80 bg-[#111622] p-5 space-y-4">
          <div>
            <h3 className="text-sm font-semibold text-slate-100">
              Editorial &amp; TTS Markup Quality Checks
            </h3>
            <p className="text-xs text-slate-400 mt-0.5">
              Automated checks derived from docs/context_for_google.md and channel_config.md.
            </p>
          </div>

          <div className="space-y-2.5">
            {analysis.issues.map((issue, idx) => (
              <div
                key={idx}
                className={`rounded-lg border p-4 flex items-start gap-3 ${
                  issue.severity === 'error'
                    ? 'bg-rose-950/20 border-rose-500/30'
                    : issue.severity === 'warning'
                      ? 'bg-amber-950/20 border-amber-500/30'
                      : 'bg-emerald-950/15 border-emerald-500/25'
                }`}
              >
                {issue.severity === 'error' ? (
                  <XCircle className="w-4 h-4 text-rose-400 shrink-0 mt-0.5" />
                ) : issue.severity === 'warning' ? (
                  <AlertTriangle className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" />
                ) : (
                  <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                )}
                <div>
                  <div className="text-sm font-medium text-slate-100">
                    {issue.title}
                  </div>
                  <div className="text-xs text-slate-300 mt-0.5">{issue.detail}</div>
                </div>
              </div>
            ))}
          </div>

          {Object.keys(analysis.headers).length > 0 && (
            <div className="pt-3 border-t border-slate-800/80">
              <div className="text-xs font-medium uppercase tracking-wider text-slate-400 mb-2">
                Parsed Script Headers
              </div>
              <div className="grid sm:grid-cols-2 gap-2">
                {Object.entries(analysis.headers).map(([k, v]) => (
                  <div
                    key={k}
                    className="rounded-lg bg-[#0b0e14] border border-slate-800 p-3 text-xs"
                  >
                    <span className="font-mono text-amber-400">{k}:</span>{' '}
                    <span className="text-slate-300">{v}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
