import { useCallback, useEffect, useState } from 'react';
import { Sidebar, type ActiveTab } from './components/Sidebar.tsx';
import { ChannelOverview } from './components/ChannelOverview.tsx';
import { EpisodeStudio } from './components/EpisodeStudio.tsx';
import { BacklogBoard } from './components/BacklogBoard.tsx';
import { VocabTracker } from './components/VocabTracker.tsx';
import { DocsViewer } from './components/DocsViewer.tsx';
import type {
  ChannelDetail,
  ChannelSummary,
  DocEntry,
  EpisodeDetail,
  VocabRow,
} from './types.ts';

export function App() {
  const [channels, setChannels] = useState<ChannelSummary[]>([]);
  const [selectedSlug, setSelectedSlug] = useState<string>('');
  const [channelDetail, setChannelDetail] = useState<ChannelDetail | null>(null);
  const [episodeDetail, setEpisodeDetail] = useState<EpisodeDetail | null>(null);
  const [vocabWords, setVocabWords] = useState<VocabRow[]>([]);
  const [vocabLoading, setVocabLoading] = useState(false);
  const [docs, setDocs] = useState<DocEntry[]>([]);
  const [activeTab, setActiveTab] = useState<ActiveTab>('overview');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      fetch('/api/workspace/summary').then((r) => r.json()) as Promise<{
        channels: ChannelSummary[];
      }>,
      fetch('/api/docs').then((r) => r.json()) as Promise<{ docs: DocEntry[] }>,
    ])
      .then(([summaryData, docsData]) => {
        setChannels(summaryData.channels);
        setDocs(docsData.docs);
        const preferred =
          summaryData.channels.find((c) => c.slug === 'LumaDreamLearnSpanish') ??
          summaryData.channels[0];
        if (preferred) {
          setSelectedSlug(preferred.slug);
        }
      })
      .finally(() => setLoading(false));
  }, []);

  const loadChannel = useCallback(async (slug: string) => {
    if (!slug) return;
    const res = await fetch(`/api/channels/${encodeURIComponent(slug)}`);
    if (res.ok) {
      const data = (await res.json()) as ChannelDetail;
      setChannelDetail(data);
    }
  }, []);

  useEffect(() => {
    if (!selectedSlug) return;
    setEpisodeDetail(null);
    setVocabWords([]);
    setActiveTab('overview');
    void loadChannel(selectedSlug);
  }, [selectedSlug, loadChannel]);

  useEffect(() => {
    if (activeTab !== 'vocab' || !selectedSlug || vocabWords.length > 0) return;
    setVocabLoading(true);
    fetch(`/api/channels/${encodeURIComponent(selectedSlug)}/vocab`)
      .then((r) => r.json() as Promise<{ words: VocabRow[] }>)
      .then((data) => setVocabWords(data.words ?? []))
      .finally(() => setVocabLoading(false));
  }, [activeTab, selectedSlug, vocabWords.length]);

  const loadEpisode = useCallback(async (epPath: string) => {
    const res = await fetch(`/api/episode?path=${encodeURIComponent(epPath)}`);
    if (res.ok) {
      const data = (await res.json()) as EpisodeDetail;
      setEpisodeDetail(data);
      setActiveTab('episode');
    }
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-[#0b0e14] flex items-center justify-center text-sm text-slate-400">
        Loading LumaDream workspace...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#0b0e14] text-slate-100 flex">
      <Sidebar
        channels={channels}
        selectedSlug={selectedSlug}
        onSelectChannel={setSelectedSlug}
        activeTab={activeTab}
        onSelectTab={setActiveTab}
        hasSelectedEpisode={episodeDetail !== null}
      />

      <main className="flex-1 min-w-0 p-6 lg:p-8 overflow-y-auto">
        <div className="max-w-7xl mx-auto">
          {activeTab === 'overview' && channelDetail && (
            <ChannelOverview
              channel={channelDetail}
              onOpenEpisode={loadEpisode}
            />
          )}

          {activeTab === 'episode' && episodeDetail && (
            <EpisodeStudio
              episode={episodeDetail}
              targetLang={channelDetail?.summary.targetLang ?? 'es'}
              onBack={() => setActiveTab('overview')}
              onReloadEpisode={loadEpisode}
            />
          )}

          {activeTab === 'backlog' && channelDetail && (
            <BacklogBoard
              channelSlug={channelDetail.summary.slug}
              backlog={channelDetail.backlog}
              published={channelDetail.published}
              onRefreshChannel={() => loadChannel(channelDetail.summary.slug)}
            />
          )}

          {activeTab === 'vocab' && (
            <VocabTracker words={vocabWords} loading={vocabLoading} />
          )}

          {activeTab === 'docs' && <DocsViewer docs={docs} />}
        </div>
      </main>
    </div>
  );
}
export default App;
