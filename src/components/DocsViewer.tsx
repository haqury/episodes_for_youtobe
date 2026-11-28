import { useState } from 'react';
import { BookOpen, FileCode } from 'lucide-react';
import type { DocEntry } from '../types.ts';

interface DocsViewerProps {
  docs: DocEntry[];
}

export function DocsViewer({ docs }: DocsViewerProps) {
  const [selectedPath, setSelectedPath] = useState<string>(docs[0]?.path ?? '');
  const activeDoc = docs.find((d) => d.path === selectedPath) ?? docs[0] ?? null;

  return (
    <div className="grid lg:grid-cols-12 gap-5">
      <div className="lg:col-span-4 rounded-xl border border-slate-800/80 bg-[#111622] p-4 space-y-2 h-fit">
        <div className="text-xs font-medium uppercase tracking-wider text-slate-400 px-1 mb-2">
          Production Docs &amp; Rules ({docs.length})
        </div>
        {docs.map((doc) => {
          const active = activeDoc?.path === doc.path;
          return (
            <button
              key={doc.path}
              type="button"
              onClick={() => setSelectedPath(doc.path)}
              className={`w-full text-left px-3 py-2 rounded-lg text-xs transition-colors flex items-center gap-2 ${
                active
                  ? 'bg-amber-500/15 text-amber-200 border border-amber-500/35'
                  : 'text-slate-300 hover:bg-slate-800/60 border border-transparent'
              }`}
            >
              {doc.category === 'rules' ? (
                <FileCode className="w-3.5 h-3.5 text-sky-400 shrink-0" />
              ) : (
                <BookOpen className="w-3.5 h-3.5 text-amber-400 shrink-0" />
              )}
              <div className="min-w-0">
                <div className="font-medium truncate">{doc.name}</div>
                <div className="text-[10px] text-slate-500 truncate">{doc.path}</div>
              </div>
            </button>
          );
        })}
      </div>

      <div className="lg:col-span-8 rounded-xl border border-slate-800/80 bg-[#111622] p-5">
        {activeDoc ? (
          <div>
            <div className="pb-3 mb-4 border-b border-slate-800/80 flex items-center justify-between">
              <div>
                <h2 className="text-base font-semibold text-slate-100">
                  {activeDoc.name}
                </h2>
                <p className="text-xs font-mono text-slate-500">{activeDoc.path}</p>
              </div>
            </div>
            <pre className="text-xs text-slate-300 whitespace-pre-wrap font-mono leading-relaxed max-h-[72vh] overflow-y-auto">
              {activeDoc.content}
            </pre>
          </div>
        ) : (
          <div className="py-12 text-center text-sm text-slate-500">
            No documentation files found.
          </div>
        )}
      </div>
    </div>
  );
}
