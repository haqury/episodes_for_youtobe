export interface ChannelSummary {
  slug: string;
  name: string;
  handle: string;
  targetLang: string;
  nativeLang: string;
  playlistCount: number;
  episodeCount: number;
  imageCount: number;
  backlogCount: number;
  publishedCount: number;
  hasVocab: boolean;
  settings: ChannelSettings | null;
}

export interface ChannelSettings {
  branding?: {
    use_intro?: boolean;
    use_outro?: boolean;
    crossfade_sec?: number;
    use_watermark?: boolean;
    watermark_opacity?: number;
    intro_text?: string;
    intro_text_style?: string;
  };
  audio?: {
    voice_en?: string;
    voice_ru?: string;
    speech_rate?: string;
    ambient_volume?: number;
  };
  visual?: {
    style_suffix?: string;
    default_animation_method?: string;
  };
  seo?: {
    default_tags?: string[];
    default_publish_time_est?: string;
  };
}

export interface PlaylistInfo {
  id: string;
  folder: string;
  title_en: string;
  title_ru: string;
  slug: string;
  seriesBible: SeriesBible | null;
  seriesBibleMd: string;
  episodes: EpisodeSummary[];
}

export interface SeriesBible {
  version?: number;
  title_en?: string;
  title_ru?: string;
  world_and_atmosphere?: { ru?: string; en?: string };
  characters_visual_lock?: { ru?: string; en?: string };
  lore_and_rules?: { ru?: string; en?: string };
  recaps?: unknown[];
}

export interface EpisodeSummary {
  id: string;
  folder: string;
  path: string;
  channelSlug: string;
  playlistFolder: string | null;
  playlistId: string | null;
  title: string;
  titleRu: string;
  hasScript: boolean;
  hasScriptRu: boolean;
  hasVisualPrompts: boolean;
  hasMetadata: boolean;
  hasConfig: boolean;
  hasReview: boolean;
  hasThumbnail: boolean;
  imageCount: number;
  thumbnailUrl: string | null;
}

export interface EpisodeDetail {
  summary: EpisodeSummary;
  idea: Record<string, unknown> | null;
  config: Record<string, unknown> | null;
  review: Record<string, unknown> | null;
  script: string;
  scriptRu: string;
  visualPrompts: string;
  metadata: string;
  images: { name: string; url: string }[];
  thumbnailUrl: string | null;
}

export interface BacklogRow {
  ID: string;
  Topic: string;
  Topic_RU: string;
  Series_ID: string;
  Episode_Num: string;
  Series: string;
  Series_RU: string;
  Angle: string;
  Competitor_Ref: string;
  Competitor_Views: string;
  Outlier_Score: string;
  Expected_Views: string;
  Status: string;
  Priority: string;
}

export interface PublishedRow {
  ID: string;
  Topic: string;
  Publish_Date: string;
  URL: string;
  Views_7d: string;
  CTR_Percent: string;
  AVD_Percent: string;
  RPM_USD: string;
  Notes: string;
}

export interface VocabRow {
  ID: string;
  Word_ES: string;
  Translation_EN: string;
  Translation_RU: string;
  CEFR: string;
  POS: string;
  Category: string;
  Suggested_Playlists: string;
  Status: string;
  Playlist_IDs: string;
  Episode_IDs: string;
  Occurrences: string;
  Notes: string;
}

export interface ChannelDetail {
  summary: ChannelSummary;
  channelConfigMd: string;
  playlists: PlaylistInfo[];
  standaloneEpisodes: EpisodeSummary[];
  backlog: BacklogRow[];
  published: PublishedRow[];
}

export interface DocEntry {
  name: string;
  category: 'docs' | 'rules';
  path: string;
  content?: string;
}
