import express from 'express';
import fs from 'node:fs';
import path from 'node:path';
import { parse } from 'csv-parse/sync';
import type {
  BacklogRow,
  ChannelDetail,
  ChannelSettings,
  ChannelSummary,
  DocEntry,
  EpisodeDetail,
  EpisodeSummary,
  PlaylistInfo,
  PublishedRow,
  SeriesBible,
  VocabRow,
} from './src/types.ts';

const ROOT_DIR = process.cwd();
const CHANNELS_DIR = path.join(ROOT_DIR, 'channels');
const DOCS_DIR = path.join(ROOT_DIR, 'docs');
const CURSOR_RULES_DIR = path.join(ROOT_DIR, '.cursor', 'rules');
const DIST_DIR = path.join(ROOT_DIR, 'dist');
const PORT = Number(process.env.PORT) || 3000;

function safeReadText(filePath: string): string {
  try {
    if (fs.existsSync(filePath) && fs.statSync(filePath).isFile()) {
      return fs.readFileSync(filePath, 'utf-8');
    }
  } catch {
    // ignore unreadable file
  }
  return '';
}

function safeReadJson<T>(filePath: string): T | null {
  const raw = safeReadText(filePath);
  if (!raw.trim()) return null;
  try {
    return JSON.parse(raw) as T;
  } catch {
    return null;
  }
}

function safeReadCsv<T>(filePath: string): T[] {
  const raw = safeReadText(filePath);
  if (!raw.trim()) return [];
  try {
    return parse(raw, {
      columns: true,
      skip_empty_lines: true,
      relax_column_count: true,
      bom: true,
    }) as T[];
  } catch {
    return [];
  }
}

function resolveInside(baseDir: string, relativePath: string): string | null {
  const cleanRel = relativePath.replace(/^\/+/, '');
  const resolved = path.resolve(baseDir, cleanRel);
  if (resolved === baseDir || resolved.startsWith(baseDir + path.sep)) {
    return resolved;
  }
  return null;
}

function parseChannelConfigKeyValues(md: string): Record<string, string> {
  const result: Record<string, string> = {};
  for (const line of md.split(/\r?\n/)) {
    const match = line.match(/^([A-Za-z0-9_ ]+):\s*(.+)$/);
    if (match) {
      result[match[1].trim()] = match[2].trim();
    }
  }
  return result;
}

function scanEpisodeSummary(
  epDir: string,
  channelSlug: string,
  playlistFolder: string | null,
  playlistId: string | null,
): EpisodeSummary {
  const folder = path.basename(epDir);
  const relPath = path.relative(CHANNELS_DIR, epDir).split(path.sep).join('/');
  const idea = safeReadJson<Record<string, unknown>>(path.join(epDir, 'episode_idea.json'));
  const imagesDir = path.join(epDir, 'images');
  let imageFiles: string[] = [];
  if (fs.existsSync(imagesDir) && fs.statSync(imagesDir).isDirectory()) {
    imageFiles = fs
      .readdirSync(imagesDir)
      .filter((f) => /\.(jpe?g|png|webp)$/i.test(f))
      .sort();
  }
  const hasThumbnail = fs.existsSync(path.join(epDir, 'thumbnail.jpg'));
  const thumbnailUrl = hasThumbnail
    ? `/api/media?path=${encodeURIComponent(`${relPath}/thumbnail.jpg`)}`
    : imageFiles.length > 0
      ? `/api/media?path=${encodeURIComponent(`${relPath}/images/${imageFiles[0]}`)}`
      : null;

  const title =
    (typeof idea?.topic === 'string' && idea.topic) ||
    folder.replace(/^[A-Z]+\d+_/, '').replace(/_/g, ' ');
  const titleRu = (typeof idea?.topic_ru === 'string' && idea.topic_ru) || '';

  return {
    id: (typeof idea?.id === 'string' && idea.id) || folder.split('_')[0] || folder,
    folder,
    path: relPath,
    channelSlug,
    playlistFolder,
    playlistId,
    title,
    titleRu,
    hasScript: fs.existsSync(path.join(epDir, 'script.md')),
    hasScriptRu: fs.existsSync(path.join(epDir, 'script_ru.md')),
    hasVisualPrompts: fs.existsSync(path.join(epDir, 'visual_prompts.md')),
    hasMetadata: fs.existsSync(path.join(epDir, 'metadata.md')),
    hasConfig: fs.existsSync(path.join(epDir, 'episode_config.json')),
    hasReview: fs.existsSync(path.join(epDir, 'review.json')),
    hasThumbnail,
    imageCount: imageFiles.length,
    thumbnailUrl,
  };
}

function scanChannel(channelSlug: string): ChannelDetail | null {
  const channelDir = resolveInside(CHANNELS_DIR, channelSlug);
  if (!channelDir || !fs.existsSync(channelDir) || !fs.statSync(channelDir).isDirectory()) {
    return null;
  }

  const settings = safeReadJson<ChannelSettings>(path.join(channelDir, 'channel_settings.json'));
  const channelConfigMd = safeReadText(path.join(channelDir, 'channel_config.md'));
  const kv = parseChannelConfigKeyValues(channelConfigMd);
  const playlistsJson = safeReadJson<{ playlists?: Array<{ id: string; title_en: string; title_ru: string; slug: string }> }>(
    path.join(channelDir, 'playlists.json'),
  );
  const playlistMetaById = new Map(
    (playlistsJson?.playlists ?? []).map((p) => [p.id, p]),
  );

  const playlistsDir = path.join(channelDir, 'playlists');
  const playlists: PlaylistInfo[] = [];
  if (fs.existsSync(playlistsDir) && fs.statSync(playlistsDir).isDirectory()) {
    const folders = fs
      .readdirSync(playlistsDir)
      .filter((f) => fs.statSync(path.join(playlistsDir, f)).isDirectory())
      .sort();

    for (const folder of folders) {
      const pDir = path.join(playlistsDir, folder);
      const id = folder.split('_')[0] || folder;
      const meta = playlistMetaById.get(id);
      const seriesBible = safeReadJson<SeriesBible>(path.join(pDir, 'series_bible.json'));
      const seriesBibleMd = safeReadText(path.join(pDir, 'series_bible.md'));

      const episodesDir = path.join(pDir, 'episodes');
      const episodes: EpisodeSummary[] = [];
      if (fs.existsSync(episodesDir) && fs.statSync(episodesDir).isDirectory()) {
        for (const epFolder of fs.readdirSync(episodesDir).sort()) {
          const epDir = path.join(episodesDir, epFolder);
          if (fs.statSync(epDir).isDirectory()) {
            episodes.push(scanEpisodeSummary(epDir, channelSlug, folder, id));
          }
        }
      }

      playlists.push({
        id,
        folder,
        title_en: meta?.title_en || seriesBible?.title_en || folder,
        title_ru: meta?.title_ru || seriesBible?.title_ru || '',
        slug: meta?.slug || folder,
        seriesBible,
        seriesBibleMd,
        episodes,
      });
    }
  }

  const standaloneEpisodes: EpisodeSummary[] = [];
  const rootEpisodesDir = path.join(channelDir, 'episodes');
  if (fs.existsSync(rootEpisodesDir) && fs.statSync(rootEpisodesDir).isDirectory()) {
    for (const epFolder of fs.readdirSync(rootEpisodesDir).sort()) {
      const epDir = path.join(rootEpisodesDir, epFolder);
      if (fs.statSync(epDir).isDirectory()) {
        standaloneEpisodes.push(scanEpisodeSummary(epDir, channelSlug, null, null));
      }
    }
  }

  const backlog = safeReadCsv<BacklogRow>(path.join(channelDir, 'backlog.csv'));
  const published = safeReadCsv<PublishedRow>(path.join(channelDir, 'published.csv'));
  const hasVocab = fs.existsSync(path.join(channelDir, 'vocab_master_a1_b2.csv'));

  const allEpisodes = [
    ...playlists.flatMap((p) => p.episodes),
    ...standaloneEpisodes,
  ];

  const summary: ChannelSummary = {
    slug: channelSlug,
    name: kv['Channel Name'] || settings?.branding?.intro_text || channelSlug,
    handle: kv['Handle'] || `@${channelSlug}`,
    targetLang: kv['TARGET_LANG'] || 'en',
    nativeLang: kv['NATIVE_LANG'] || 'en',
    playlistCount: playlists.length,
    episodeCount: allEpisodes.length,
    imageCount: allEpisodes.reduce((acc, ep) => acc + ep.imageCount, 0),
    backlogCount: backlog.length,
    publishedCount: published.length,
    hasVocab,
    settings,
  };

  return {
    summary,
    channelConfigMd,
    playlists,
    standaloneEpisodes,
    backlog,
    published,
  };
}

function getAllChannelSummaries(): ChannelSummary[] {
  if (!fs.existsSync(CHANNELS_DIR)) return [];
  const entries = fs
    .readdirSync(CHANNELS_DIR)
    .filter((f) => !f.startsWith('.') && fs.statSync(path.join(CHANNELS_DIR, f)).isDirectory())
    .sort();
  const summaries: ChannelSummary[] = [];
  for (const slug of entries) {
    const detail = scanChannel(slug);
    if (detail) summaries.push(detail.summary);
  }
  return summaries;
}

const EDITABLE_FILES = new Set([
  'script.md',
  'script_ru.md',
  'visual_prompts.md',
  'metadata.md',
  'episode_config.json',
  'review.json',
]);

async function createServer() {
  const app = express();
  app.use(express.json({ limit: '10mb' }));

  app.get('/api/workspace/summary', (_req, res) => {
    const channels = getAllChannelSummaries();
    res.json({ channels });
  });

  app.get('/api/channels/:slug', (req, res) => {
    const detail = scanChannel(req.params.slug);
    if (!detail) {
      return res.status(404).json({ error: 'Channel not found' });
    }
    res.json(detail);
  });

  app.get('/api/channels/:slug/vocab', (req, res) => {
    const channelDir = resolveInside(CHANNELS_DIR, req.params.slug);
    if (!channelDir) return res.status(400).json({ error: 'Invalid channel slug' });
    const vocabPath = path.join(channelDir, 'vocab_master_a1_b2.csv');
    if (!fs.existsSync(vocabPath)) {
      return res.json({ words: [], total: 0 });
    }
    const words = safeReadCsv<VocabRow>(vocabPath);
    res.json({ words, total: words.length });
  });

  app.post('/api/channels/:slug/backlog/status', (req, res) => {
    const { id, status } = req.body as { id?: string; status?: string };
    if (!id || !status) {
      return res.status(400).json({ error: 'Missing id or status' });
    }
    const channelDir = resolveInside(CHANNELS_DIR, req.params.slug);
    if (!channelDir) return res.status(400).json({ error: 'Invalid channel slug' });
    const backlogPath = path.join(channelDir, 'backlog.csv');
    if (!fs.existsSync(backlogPath)) {
      return res.status(404).json({ error: 'backlog.csv not found' });
    }
    const rows = safeReadCsv<BacklogRow>(backlogPath);
    let updated = false;
    const nextRows = rows.map((row) => {
      if (row.ID === id) {
        updated = true;
        return { ...row, Status: status };
      }
      return row;
    });
    if (!updated) {
      return res.status(404).json({ error: 'Backlog item not found' });
    }
    const columns = rows.length > 0 ? Object.keys(rows[0]) : [];
    const escapeCell = (val: unknown) => {
      const s = String(val ?? '');
      return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
    };
    const csvLines = [
      columns.map(escapeCell).join(','),
      ...nextRows.map((row) =>
        columns.map((col) => escapeCell((row as unknown as Record<string, unknown>)[col])).join(','),
      ),
    ];
    fs.writeFileSync(backlogPath, `${csvLines.join('\n')}\n`, 'utf-8');
    res.json({ ok: true, id, status });
  });

  app.get('/api/episode', (req, res) => {
    const relPath = typeof req.query.path === 'string' ? req.query.path : '';
    if (!relPath) return res.status(400).json({ error: 'Missing path query parameter' });
    const epDir = resolveInside(CHANNELS_DIR, relPath);
    if (!epDir || !fs.existsSync(epDir) || !fs.statSync(epDir).isDirectory()) {
      return res.status(404).json({ error: 'Episode directory not found' });
    }

    const parts = relPath.split('/');
    const channelSlug = parts[0] || '';
    const playlistFolder = parts[1] === 'playlists' ? parts[2] || null : null;
    const playlistId = playlistFolder ? playlistFolder.split('_')[0] || null : null;

    const summary = scanEpisodeSummary(epDir, channelSlug, playlistFolder, playlistId);
    const imagesDir = path.join(epDir, 'images');
    const images =
      fs.existsSync(imagesDir) && fs.statSync(imagesDir).isDirectory()
        ? fs
            .readdirSync(imagesDir)
            .filter((f) => /\.(jpe?g|png|webp)$/i.test(f))
            .sort()
            .map((name) => ({
              name,
              url: `/api/media?path=${encodeURIComponent(`${relPath}/images/${name}`)}`,
            }))
        : [];

    const detail: EpisodeDetail = {
      summary,
      idea: safeReadJson<Record<string, unknown>>(path.join(epDir, 'episode_idea.json')),
      config: safeReadJson<Record<string, unknown>>(path.join(epDir, 'episode_config.json')),
      review: safeReadJson<Record<string, unknown>>(path.join(epDir, 'review.json')),
      script: safeReadText(path.join(epDir, 'script.md')),
      scriptRu: safeReadText(path.join(epDir, 'script_ru.md')),
      visualPrompts: safeReadText(path.join(epDir, 'visual_prompts.md')),
      metadata: safeReadText(path.join(epDir, 'metadata.md')),
      images,
      thumbnailUrl: summary.thumbnailUrl,
    };

    res.json(detail);
  });

  app.post('/api/episode/save', (req, res) => {
    const { episodePath, fileName, content } = req.body as {
      episodePath?: string;
      fileName?: string;
      content?: string;
    };
    if (!episodePath || !fileName || typeof content !== 'string') {
      return res.status(400).json({ error: 'Missing episodePath, fileName, or content' });
    }
    if (!EDITABLE_FILES.has(fileName)) {
      return res.status(400).json({ error: `File ${fileName} is not editable` });
    }
    const epDir = resolveInside(CHANNELS_DIR, episodePath);
    if (!epDir || !fs.existsSync(epDir) || !fs.statSync(epDir).isDirectory()) {
      return res.status(404).json({ error: 'Episode directory not found' });
    }
    if (fileName.endsWith('.json')) {
      try {
        JSON.parse(content);
      } catch {
        return res.status(400).json({ error: 'Invalid JSON syntax' });
      }
    }
    const targetPath = resolveInside(epDir, fileName);
    if (!targetPath) {
      return res.status(400).json({ error: 'Invalid target file path' });
    }
    fs.writeFileSync(targetPath, content, 'utf-8');
    res.json({ ok: true, fileName });
  });

  app.get('/api/media', (req, res) => {
    const relPath = typeof req.query.path === 'string' ? req.query.path : '';
    if (!relPath) return res.status(400).send('Missing path');
    const filePath = resolveInside(CHANNELS_DIR, relPath);
    if (!filePath || !fs.existsSync(filePath) || !fs.statSync(filePath).isFile()) {
      return res.status(404).send('Not found');
    }
    if (!/\.(jpe?g|png|webp)$/i.test(filePath)) {
      return res.status(403).send('Unsupported media type');
    }
    res.sendFile(filePath);
  });

  app.get('/api/docs', (_req, res) => {
    const entries: DocEntry[] = [];
    if (fs.existsSync(DOCS_DIR)) {
      for (const name of fs.readdirSync(DOCS_DIR).sort()) {
        const full = path.join(DOCS_DIR, name);
        if (fs.statSync(full).isFile()) {
          entries.push({
            name,
            category: 'docs',
            path: `docs/${name}`,
            content: safeReadText(full),
          });
        }
      }
    }
    if (fs.existsSync(CURSOR_RULES_DIR)) {
      for (const name of fs.readdirSync(CURSOR_RULES_DIR).sort()) {
        const full = path.join(CURSOR_RULES_DIR, name);
        if (fs.statSync(full).isFile()) {
          entries.push({
            name,
            category: 'rules',
            path: `.cursor/rules/${name}`,
            content: safeReadText(full),
          });
        }
      }
    }
    res.json({ docs: entries });
  });

  if (process.env.NODE_ENV !== 'production') {
    const { createServer: createViteServer } = await import('vite');
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else if (fs.existsSync(DIST_DIR)) {
    app.use(express.static(DIST_DIR));
    app.get('/{*splat}', (_req, res) => {
      res.sendFile(path.join(DIST_DIR, 'index.html'));
    });
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`LumaDream Studio running on http://0.0.0.0:${PORT}`);
  });
}

createServer().catch((err) => {
  console.error('Failed to start server:', err);
  process.exit(1);
});
