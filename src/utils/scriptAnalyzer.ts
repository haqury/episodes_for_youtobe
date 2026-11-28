export interface ScriptSegment {
  type: 'line' | 'pause';
  id?: string;
  slot?: string;
  speed?: number;
  text?: string;
  pauseSec?: number;
  lang: 'native' | 'target' | 'translate' | 'prose';
  lineNumber: number;
}

export interface ScriptBlock {
  name: string;
  segments: ScriptSegment[];
}

export interface QualityIssue {
  severity: 'error' | 'warning' | 'pass';
  title: string;
  detail: string;
}

export interface ScriptAnalysis {
  isMarkupFormat: boolean;
  headers: Record<string, string>;
  blocks: ScriptBlock[];
  playlistSequence: string[];
  totalWords: number;
  nativeSegments: number;
  targetSegments: number;
  translateSegments: number;
  totalPauseSec: number;
  estimatedMinutes: number;
  issues: QualityIssue[];
}

export function parseVisualPrompts(raw: string): string[] {
  return raw
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter((l) => l.startsWith('PROMPT:'))
    .map((l) => l.replace(/^PROMPT:\s*/, '').trim());
}

export function analyzeScript(
  scriptText: string,
  visualPromptsText: string,
  targetLang = 'es',
): ScriptAnalysis {
  const lines = scriptText.split(/\r?\n/);
  const headers: Record<string, string> = {};
  const blocks: ScriptBlock[] = [];
  const playlistSequence: string[] = [];

  let currentBlock: ScriptBlock = { name: 'OPENING', segments: [] };
  let inPlaylistSeq = false;
  let markupCount = 0;

  let nativeSegments = 0;
  let targetSegments = 0;
  let translateSegments = 0;
  let totalPauseSec = 0;
  let totalWords = 0;

  const targetTexts: string[] = [];
  const nativeTexts: string[] = [];

  lines.forEach((rawLine, idx) => {
    const line = rawLine.trim();
    if (!line) return;

    const headerMatch = line.match(/^#\s*([A-Z0-9_]+):\s*(.+)$/);
    if (headerMatch && blocks.length === 0 && currentBlock.segments.length === 0) {
      headers[headerMatch[1]] = headerMatch[2].trim();
      return;
    }

    if (line.startsWith('## PLAYLIST_SEQUENCE')) {
      if (currentBlock.segments.length > 0) {
        blocks.push(currentBlock);
      }
      inPlaylistSeq = true;
      return;
    }

    if (inPlaylistSeq) {
      playlistSequence.push(line);
      return;
    }

    const blockMatch = line.match(/^##+\s*(?:BLOCK:\s*)?(.+)$/);
    if (blockMatch) {
      if (currentBlock.segments.length > 0 || currentBlock.name !== 'OPENING') {
        blocks.push(currentBlock);
      }
      currentBlock = { name: blockMatch[1].trim(), segments: [] };
      return;
    }

    const pauseMatch = line.match(/^\[PAUSE\|([0-9.]+)\]$/);
    if (pauseMatch) {
      markupCount++;
      const sec = parseFloat(pauseMatch[1]) || 0;
      totalPauseSec += sec;
      currentBlock.segments.push({
        type: 'pause',
        pauseSec: sec,
        lang: 'native',
        lineNumber: idx + 1,
      });
      return;
    }

    const slotMatch = line.match(/^\[([^|\]]+)\|([^|\]]+)\|([0-9.]+)\]\s*(.+)$/);
    if (slotMatch) {
      markupCount++;
      const [, id, slot, speedStr, text] = slotMatch;
      const speed = parseFloat(speedStr) || 0.85;
      const words = text.split(/\s+/).filter(Boolean).length;
      totalWords += words;

      let lang: ScriptSegment['lang'] = 'native';
      if (slot.includes('_translate')) {
        lang = 'translate';
        translateSegments++;
        nativeTexts.push(text);
      } else if (slot.includes(`_${targetLang}`) || slot.includes('TARGET')) {
        lang = 'target';
        targetSegments++;
        targetTexts.push(text);
      } else {
        lang = 'native';
        nativeSegments++;
        nativeTexts.push(text);
      }

      currentBlock.segments.push({
        type: 'line',
        id,
        slot,
        speed,
        text,
        lang,
        lineNumber: idx + 1,
      });
      return;
    }

    // Plain prose line
    if (!line.startsWith('#')) {
      const words = line.split(/\s+/).filter(Boolean).length;
      totalWords += words;
      nativeTexts.push(line);
      currentBlock.segments.push({
        type: 'line',
        text: line,
        lang: 'prose',
        lineNumber: idx + 1,
      });
    }
  });

  if (!inPlaylistSeq && currentBlock.segments.length > 0) {
    blocks.push(currentBlock);
  }

  const isMarkupFormat = markupCount > 0;
  // Estimate spoken minutes at ~120 wpm for slow sleep delivery + pauses
  const estimatedMinutes = Math.round(((totalWords / 120) + totalPauseSec / 60) * 10) / 10;

  const issues: QualityIssue[] = [];

  if (!scriptText.trim()) {
    issues.push({
      severity: 'error',
      title: 'Missing script.md',
      detail: 'No script content found for this episode.',
    });
  } else {
    const allLower = scriptText.toLowerCase();
    const forbiddenWords = ['suddenly', 'insomnia cure', 'cure insomnia', 'guaranteed sleep'];
    const hits = forbiddenWords.filter((w) => allLower.includes(w));
    if (hits.length > 0) {
      issues.push({
        severity: 'error',
        title: 'Forbidden sleep-story phrasing detected',
        detail: `Found prohibited phrase(s): ${hits.join(', ')}`,
      });
    } else {
      issues.push({
        severity: 'pass',
        title: 'Tone & medical-claim guardrails clean',
        detail: 'No "suddenly" pacing shocks or prohibited medical sleep claims found.',
      });
    }

    if (isMarkupFormat) {
      if (playlistSequence.length === 0) {
        issues.push({
          severity: 'warning',
          title: 'Missing ## PLAYLIST_SEQUENCE',
          detail: 'Slot-marked scripts should end with ## PLAYLIST_SEQUENCE for long-play assembly.',
        });
      } else {
        issues.push({
          severity: 'pass',
          title: 'PLAYLIST_SEQUENCE present',
          detail: `${playlistSequence.length} playback directive(s) configured.`,
        });
      }

      if (targetLang === 'es' && targetTexts.length > 0) {
        const tuOpeners = targetTexts.filter((t) => /^t[uú]\b/i.test(t.trim())).length;
        const ratio = tuOpeners / targetTexts.length;
        if (ratio > 0.25) {
          issues.push({
            severity: 'warning',
            title: 'High "Tú" opener frequency',
            detail: `${tuOpeners} of ${targetTexts.length} Spanish lines start with "Tú" (${Math.round(ratio * 100)}%, target ≤25%).`,
          });
        } else {
          issues.push({
            severity: 'pass',
            title: 'Anti-"Tú" repetition filter passed',
            detail: `${tuOpeners} of ${targetTexts.length} Spanish lines start with "Tú".`,
          });
        }
      }
    }
  }

  const prompts = parseVisualPrompts(visualPromptsText);
  if (prompts.length > 0) {
    const missingSuffix = prompts.filter((p) => !p.endsWith('16:9, no text'));
    if (missingSuffix.length > 0) {
      issues.push({
        severity: 'warning',
        title: 'Visual prompt suffix mismatch',
        detail: `${missingSuffix.length} of ${prompts.length} PROMPT lines do not end with "16:9, no text".`,
      });
    } else {
      issues.push({
        severity: 'pass',
        title: 'Visual prompts formatted cleanly',
        detail: `All ${prompts.length} PROMPT lines end with "16:9, no text".`,
      });
    }
  }

  return {
    isMarkupFormat,
    headers,
    blocks,
    playlistSequence,
    totalWords,
    nativeSegments,
    targetSegments,
    translateSegments,
    totalPauseSec,
    estimatedMinutes,
    issues,
  };
}
