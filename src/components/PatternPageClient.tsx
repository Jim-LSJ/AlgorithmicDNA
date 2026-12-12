"use client";

import React, { useEffect, useMemo, useState } from 'react';
import Link from 'next/link';
import * as Dialog from '@radix-ui/react-dialog';
import { useLanguage } from '@/components/LanguageContext';
import LanguageSelector from '@/components/LanguageSelector';
import ComplexityBadge from '@/components/ComplexityBadge';
import AnnotatedCode from '@/components/AnnotatedCode';
import {
  ChevronLeft,
  ExternalLink,
  Dna,
  Layers,
  Search,
  Maximize2,
  X,
  TrendingUp,
  Trophy,
  Variable,
} from 'lucide-react';
import { LibraryPattern, LibrarySolution } from '@/types';
import { Annotation } from '@/lib/shiki';
import { getCategoryTranslationKey } from '@/lib/categories';

interface CodeResult {
  html: string;
  annotations: Annotation[];
}

interface PatternPageClientProps {
  pattern: LibraryPattern;
  highlightedTemplates: Record<string, CodeResult>;
  highlightedSolutions: Record<string, CodeResult>;
}

const PatternPageClient: React.FC<PatternPageClientProps> = ({
  pattern,
  highlightedTemplates,
  highlightedSolutions,
}) => {
  const { t, language } = useLanguage();
  const isZh = language === 'zh';

  const [activeVariantIdx, setActiveVariantIdx] = useState(0);
  const [searchQuery, setSearchQuery] = useState('');
  const [difficultyFilter, setDifficultyFilter] = useState<'ALL' | 'Easy' | 'Medium' | 'Hard'>('ALL');
  const [sortBy, setSortBy] = useState<'id' | 'rating'>('id');
  const [selectedSolutionId, setSelectedSolutionId] = useState<string>(
    pattern.solutions[0]?.id || ''
  );
  const [focusModal, setFocusModal] = useState<{ title: string; code: CodeResult } | null>(null);

  // Sync ?problem=<id> from URL query string on client mount (static-export safe)
  useEffect(() => {
    if (typeof window === 'undefined') return;
    const params = new URLSearchParams(window.location.search);
    const probParam = params.get('problem');
    if (probParam) {
      const pid = Number(probParam);
      const match = pattern.solutions.find((s) => s.problemId === pid);
      if (match) {
        setSelectedSolutionId(match.id);
      }
    }
  }, [pattern.solutions]);

  const filteredSolutions = useMemo(() => {
    const q = searchQuery.trim().toLowerCase().replace(/^#/, '');
    const list = pattern.solutions.filter((sol) => {
      if (difficultyFilter !== 'ALL' && sol.difficulty !== difficultyFilter) return false;
      if (!q) return true;
      return (
        String(sol.problemId).includes(q) ||
        sol.title.toLowerCase().includes(q) ||
        (sol.titleZh && sol.titleZh.toLowerCase().includes(q)) ||
        sol.officialTags.some((tag) => tag.toLowerCase().includes(q))
      );
    });

    return [...list].sort((a, b) => {
      if (sortBy === 'rating') {
        const ra = a.rating ?? -1;
        const rb = b.rating ?? -1;
        if (rb !== ra) return rb - ra;
      }
      return a.problemId - b.problemId;
    });
  }, [pattern.solutions, searchQuery, difficultyFilter, sortBy]);

  const activeSolution: LibrarySolution | undefined = useMemo(() => {
    return (
      filteredSolutions.find((s) => s.id === selectedSolutionId) ||
      pattern.solutions.find((s) => s.id === selectedSolutionId) ||
      filteredSolutions[0]
    );
  }, [filteredSolutions, pattern.solutions, selectedSolutionId]);

  const activeTemplateFiles = useMemo(() => {
    if (!activeSolution) return [];
    if (Array.isArray(activeSolution.templateVariant)) {
      return activeSolution.templateVariant.filter((f) => Boolean(highlightedTemplates[f]));
    }
    if (activeSolution.templateVariant && highlightedTemplates[activeSolution.templateVariant]) {
      return [activeSolution.templateVariant];
    }
    if (pattern.variants[0] && highlightedTemplates[pattern.variants[0].file]) {
      return [pattern.variants[0].file];
    }
    return [];
  }, [activeSolution, highlightedTemplates, pattern.variants]);

  const catKey = getCategoryTranslationKey(pattern.category);
  const categoryLabel = catKey ? t(catKey) : pattern.category;

  const difficultyBadge = (diff: string) => {
    if (diff === 'Easy') return 'bg-emerald-50 text-emerald-700 border-emerald-200';
    if (diff === 'Medium') return 'bg-amber-50 text-amber-700 border-amber-200';
    return 'bg-rose-50 text-rose-700 border-rose-200';
  };

  return (
    <main className="min-h-screen bg-slate-50 antialiased selection:bg-blue-100 selection:text-blue-900 pb-20">
      {/* Header */}
      <div className="bg-slate-900 text-white pt-8 pb-24 relative overflow-hidden">
        <div className="absolute top-0 right-0 w-1/3 h-full bg-blue-500/10 blur-[100px] rounded-full -translate-y-1/2 translate-x-1/2 pointer-events-none" />
        <div className="container mx-auto px-6 relative">
          <div className="flex justify-between items-center mb-10">
            <Link
              href="/"
              className="inline-flex items-center text-slate-400 hover:text-white transition-all group"
            >
              <ChevronLeft className="w-4 h-4 mr-1 group-hover:-translate-x-1 transition-transform" />
              <span className="text-sm font-medium">{t('back_to_dashboard')}</span>
            </Link>
            <LanguageSelector />
          </div>

          <div className="max-w-4xl">
            <div className="flex items-center gap-3 mb-3 flex-wrap">
              <Dna className="w-6 h-6 text-blue-400" />
              <span className="text-blue-400 font-bold uppercase tracking-[0.2em] text-xs">
                {categoryLabel}
              </span>
              <span className="text-xs font-mono bg-white/10 px-2.5 py-0.5 rounded-md text-slate-300">
                {pattern.id}
              </span>
            </div>
            <h1 className="text-4xl md:text-5xl font-extrabold mb-4 tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-white to-slate-400">
              {pattern.name}
            </h1>
            {pattern.devNote && (
              <p className="text-slate-400 text-base mb-6 max-w-2xl">{pattern.devNote}</p>
            )}

            <div className="flex flex-wrap gap-3 text-xs font-bold">
              <span className="px-3.5 py-2 rounded-xl bg-white/10 border border-white/10">
                {pattern.stats.total} {t('solved_problems')}
              </span>
              {pattern.variantCount > 0 && (
                <span className="px-3.5 py-2 rounded-xl bg-white/10 border border-white/10 inline-flex items-center gap-1.5">
                  <Layers className="w-3.5 h-3.5 text-emerald-400" />
                  {pattern.variantCount} {t('variants_unit')}
                </span>
              )}
              {pattern.stats.avgRating !== null && (
                <span className="px-3.5 py-2 rounded-xl bg-amber-500/15 border border-amber-400/25 text-amber-300 inline-flex items-center gap-1.5">
                  <TrendingUp className="w-3.5 h-3.5" />
                  {t('avg_rating')}: {pattern.stats.avgRating} ({pattern.stats.minRating}–{pattern.stats.maxRating})
                </span>
              )}
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-6 -mt-12 space-y-8 relative z-10">
        {/* Canonical Template Variants Showcase */}
        {pattern.variants.length > 0 && (
          <section className="bg-white rounded-3xl shadow-xl shadow-slate-200/60 border border-slate-200 p-6 lg:p-8">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-5">
              <div className="flex items-center gap-3">
                <div className="w-1.5 h-7 bg-blue-600 rounded-full" />
                <h2 className="text-xl font-bold text-slate-900">{t('core_structural_dna')}</h2>
              </div>
              <div className="flex flex-wrap gap-2">
                {pattern.variants.map((v, idx) => (
                  <button
                    key={v.id}
                    onClick={() => setActiveVariantIdx(idx)}
                    className={`px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all border ${
                      activeVariantIdx === idx
                        ? 'bg-slate-900 text-white border-slate-900 shadow-sm'
                        : 'bg-slate-50 text-slate-600 border-slate-200 hover:bg-slate-100'
                    }`}
                  >
                    {v.id} · {v.summary}
                  </button>
                ))}
              </div>
            </div>

            {pattern.variants[activeVariantIdx] && highlightedTemplates[pattern.variants[activeVariantIdx].file] && (
              <div className="p-4 bg-slate-900 rounded-2xl overflow-x-auto text-sm leading-relaxed border border-slate-800">
                <AnnotatedCode
                  html={highlightedTemplates[pattern.variants[activeVariantIdx].file].html}
                  annotations={highlightedTemplates[pattern.variants[activeVariantIdx].file].annotations}
                />
              </div>
            )}
          </section>
        )}

        {/* Interactive Problem Browser & DNA Inspector */}
        <section className="bg-white rounded-3xl shadow-xl shadow-slate-200/60 border border-slate-200 p-6 lg:p-8">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6 pb-5 border-b border-slate-100">
            <div className="flex items-center gap-3">
              <div className="w-1.5 h-7 bg-emerald-500 rounded-full" />
              <h2 className="text-xl font-bold text-slate-900">
                {t('phenotypic_variations')} ({filteredSolutions.length})
              </h2>
            </div>

            {/* Filter & Sort Controls */}
            <div className="flex flex-wrap items-center gap-2.5">
              <div className="relative">
                <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="#ID / Title..."
                  className="pl-9 pr-3 py-1.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-800 focus:outline-none focus:ring-2 focus:ring-blue-500/40 w-44"
                />
              </div>

              {(['ALL', 'Easy', 'Medium', 'Hard'] as const).map((diff) => (
                <button
                  key={diff}
                  onClick={() => setDifficultyFilter(diff)}
                  className={`px-2.5 py-1.5 rounded-xl text-xs font-bold transition-all ${
                    difficultyFilter === diff
                      ? 'bg-slate-900 text-white'
                      : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                  }`}
                >
                  {diff === 'ALL' ? t('all_difficulties') : diff}
                </button>
              ))}

              <button
                onClick={() => setSortBy(sortBy === 'id' ? 'rating' : 'id')}
                className="px-3 py-1.5 rounded-xl text-xs font-bold bg-blue-50 text-blue-700 border border-blue-100 hover:bg-blue-100 transition-colors"
              >
                {sortBy === 'id' ? t('sort_by_id') : t('sort_by_rating')}
              </button>
            </div>
          </div>

          {filteredSolutions.length === 0 ? (
            <div className="py-16 text-center text-slate-400 text-sm">{t('no_matching_problems')}</div>
          ) : (
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
              {/* Left Problem List */}
              <div className="lg:col-span-4 xl:col-span-3 max-h-[680px] overflow-y-auto pr-1 space-y-2">
                {filteredSolutions.map((sol) => {
                  const isSelected = activeSolution?.id === sol.id;
                  return (
                    <button
                      key={sol.id}
                      onClick={() => setSelectedSolutionId(sol.id)}
                      className={`w-full text-left p-3.5 rounded-2xl border transition-all ${
                        isSelected
                          ? 'bg-slate-900 text-white border-slate-900 shadow-lg shadow-slate-900/15'
                          : 'bg-slate-50/70 text-slate-800 border-slate-200/80 hover:bg-white hover:border-blue-300'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2 mb-1">
                        <span
                          className={`font-mono text-xs font-bold ${
                            isSelected ? 'text-blue-400' : 'text-blue-600'
                          }`}
                        >
                          #{sol.problemId}
                        </span>
                        <div className="flex items-center gap-1.5">
                          {sol.rating !== null && (
                            <span
                              className={`font-mono text-[10px] font-bold px-1.5 py-0.5 rounded ${
                                isSelected
                                  ? 'bg-amber-500/20 text-amber-300'
                                  : 'bg-amber-50 text-amber-700'
                              }`}
                            >
                              {sol.rating}
                            </span>
                          )}
                          <span
                            className={`text-[10px] font-bold px-1.5 py-0.5 rounded border ${
                              isSelected
                                ? 'bg-white/10 text-white border-white/15'
                                : difficultyBadge(sol.difficulty)
                            }`}
                          >
                            {sol.difficulty}
                          </span>
                        </div>
                      </div>
                      <div className="text-xs font-semibold line-clamp-1">
                        {isZh && sol.titleZh ? sol.titleZh : sol.title}
                      </div>
                      {isZh && sol.titleZh && (
                        <div
                          className={`text-[11px] line-clamp-1 mt-0.5 ${
                            isSelected ? 'text-slate-400' : 'text-slate-500'
                          }`}
                        >
                          {sol.title}
                        </div>
                      )}
                    </button>
                  );
                })}
              </div>

              {/* Right Active Problem DNA Inspector */}
              {activeSolution && (
                <div className="lg:col-span-8 xl:col-span-9 space-y-6 min-w-0">
                  {/* Problem Header */}
                  <div className="bg-slate-50 rounded-2xl p-5 border border-slate-200/80">
                    <div className="flex flex-wrap items-start justify-between gap-4 mb-3">
                      <div>
                        <div className="flex items-center gap-2 flex-wrap mb-1.5">
                          <span className="font-mono text-sm font-black text-blue-600">
                            LC #{activeSolution.problemId}
                          </span>
                          <span
                            className={`text-xs font-bold px-2.5 py-0.5 rounded-lg border ${difficultyBadge(activeSolution.difficulty)}`}
                          >
                            {activeSolution.difficulty}
                          </span>
                          {activeSolution.rating !== null && (
                            <span className="inline-flex items-center gap-1 text-xs font-mono font-bold px-2.5 py-0.5 rounded-lg bg-amber-50 text-amber-700 border border-amber-200">
                              <TrendingUp className="w-3 h-3" />
                              {activeSolution.rating}
                            </span>
                          )}
                          {activeSolution.contest && (
                            <span className="inline-flex items-center gap-1 text-xs font-semibold px-2.5 py-0.5 rounded-lg bg-indigo-50 text-indigo-700 border border-indigo-200">
                              <Trophy className="w-3 h-3" />
                              {activeSolution.contest}
                            </span>
                          )}
                        </div>
                        <h3 className="text-2xl font-extrabold text-slate-900">
                          {isZh && activeSolution.titleZh
                            ? `${activeSolution.titleZh} — ${activeSolution.title}`
                            : activeSolution.title}
                        </h3>
                      </div>

                      <Link
                        href={activeSolution.leetcodeUrl}
                        target="_blank"
                        className="inline-flex items-center text-xs font-bold text-blue-600 hover:text-blue-700 bg-white px-3.5 py-2 rounded-xl border border-blue-200 shadow-sm transition-colors shrink-0"
                      >
                        {t('solve_on_leetcode')} <ExternalLink className="w-3.5 h-3.5 ml-1.5" />
                      </Link>
                    </div>

                    <div className="flex flex-wrap items-center gap-3 mt-3">
                      <ComplexityBadge label={t('complexity_t')} value={activeSolution.complexity.time} type="time" />
                      <ComplexityBadge label={t('complexity_s')} value={activeSolution.complexity.space} type="space" />
                      {activeSolution.templateVariant && (
                        <span className="text-[11px] font-mono font-semibold text-slate-600 bg-white px-2.5 py-1 rounded-lg border border-slate-200">
                          {Array.isArray(activeSolution.templateVariant)
                            ? activeSolution.templateVariant.join(' + ')
                            : activeSolution.templateVariant}
                        </span>
                      )}
                    </div>
                  </div>

                  {/* Annotation Legend */}
                  <div className="flex flex-wrap items-center justify-between gap-2 px-1 text-[11px] font-bold text-slate-500">
                    <span>Hover highlighted spans for English / 中文 variation notes</span>
                    <div className="flex items-center gap-4">
                      <span className="inline-flex items-center gap-1.5">
                        <span className="w-2.5 h-2.5 rounded-full bg-emerald-400" /> {t('new_label')}
                      </span>
                      <span className="inline-flex items-center gap-1.5">
                        <span className="w-2.5 h-2.5 rounded-full bg-rose-400" /> {t('mod_label')}
                      </span>
                    </div>
                  </div>

                  {/* Side-by-side Code Comparison */}
                  <div
                    className={`grid grid-cols-1 ${
                      activeTemplateFiles.length > 0 ? 'xl:grid-cols-2' : ''
                    } gap-4`}
                  >
                    {activeTemplateFiles.length > 0 && (
                      <div className="flex flex-col space-y-3 min-w-0">
                        {activeTemplateFiles.map((relFile) => {
                          const tmplRes = highlightedTemplates[relFile];
                          if (!tmplRes) return null;
                          return (
                            <div key={relFile} className="flex flex-col h-full">
                              <div
                                className="flex items-center justify-between mb-2 px-1 cursor-pointer group"
                                onClick={() => setFocusModal({ title: relFile, code: tmplRes })}
                              >
                                <span className="text-xs font-bold text-slate-500 uppercase tracking-wider group-hover:text-blue-600">
                                  {t('template_code')} · <span className="font-mono lowercase">{relFile}</span>
                                </span>
                                <Maximize2 className="w-3.5 h-3.5 text-slate-400 group-hover:text-blue-600" />
                              </div>
                              <div className="p-4 bg-slate-900 rounded-2xl overflow-x-auto text-xs sm:text-sm leading-relaxed border border-slate-800 flex-grow">
                                <AnnotatedCode html={tmplRes.html} annotations={tmplRes.annotations} />
                              </div>
                            </div>
                          );
                        })}
                      </div>
                    )}

                    {/* Annotated Solution */}
                    {highlightedSolutions[activeSolution.id] && (
                      <div className="flex flex-col min-w-0">
                        <div
                          className="flex items-center justify-between mb-2 px-1 cursor-pointer group"
                          onClick={() =>
                            setFocusModal({
                              title: `LC #${activeSolution.problemId} ${activeSolution.title}`,
                              code: highlightedSolutions[activeSolution.id],
                            })
                          }
                        >
                          <span className="text-xs font-bold text-slate-500 uppercase tracking-wider group-hover:text-rose-600">
                            {t('annotated_solution')}
                          </span>
                          <Maximize2 className="w-3.5 h-3.5 text-slate-400 group-hover:text-rose-600" />
                        </div>
                        <div className="p-4 bg-slate-900 rounded-2xl overflow-x-auto text-xs sm:text-sm leading-relaxed border border-slate-800 flex-grow">
                          <AnnotatedCode
                            html={highlightedSolutions[activeSolution.id].html}
                            annotations={highlightedSolutions[activeSolution.id].annotations}
                          />
                        </div>
                      </div>
                    )}
                  </div>

                  {/* Summary */}
                  {activeSolution.summary && (
                    <div className="bg-blue-50/50 border border-blue-100 rounded-2xl p-5">
                      <h4 className="text-xs font-black uppercase tracking-widest text-blue-700 mb-2">
                        {t('explanation')}
                      </h4>
                      <p className="text-sm text-slate-700 leading-relaxed">{activeSolution.summary}</p>
                    </div>
                  )}

                  {/* Variable Mapping Table */}
                  {Object.keys(activeSolution.variableMapping).length > 0 && (
                    <div className="bg-white border border-slate-200 rounded-2xl overflow-hidden">
                      <div className="px-5 py-3 bg-slate-50 border-b border-slate-200 flex items-center gap-2">
                        <Variable className="w-4 h-4 text-slate-500" />
                        <h4 className="text-xs font-black uppercase tracking-widest text-slate-700">
                          {t('variable_mapping')}
                        </h4>
                      </div>
                      <div className="divide-y divide-slate-100">
                        {Object.entries(activeSolution.variableMapping).map(([k, v]) => (
                          <div key={k} className="px-5 py-2.5 flex flex-col sm:flex-row sm:items-baseline gap-1 sm:gap-4 text-sm">
                            <code className="font-mono text-xs font-bold text-blue-700 bg-blue-50 px-2 py-0.5 rounded w-fit shrink-0">
                              {k}
                            </code>
                            <span className="text-slate-600 text-xs sm:text-sm">{v}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>
          )}
        </section>
      </div>

      {/* Focus Mode Modal */}
      <Dialog.Root open={!!focusModal} onOpenChange={(open: boolean) => !open && setFocusModal(null)}>
        <Dialog.Portal>
          <Dialog.Overlay className="fixed inset-0 bg-slate-950/90 backdrop-blur-md z-[200]" />
          <Dialog.Content className="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[95vw] max-w-[1400px] h-[90vh] bg-slate-900 rounded-3xl shadow-2xl border border-white/10 z-[201] flex flex-col overflow-hidden">
            <div className="p-6 border-b border-white/10 flex items-center justify-between bg-slate-900">
              <Dialog.Title className="text-white font-bold text-sm font-mono">
                {focusModal?.title}
              </Dialog.Title>
              <Dialog.Close asChild>
                <button className="p-2 rounded-xl hover:bg-white/10 text-slate-400 hover:text-white">
                  <X className="w-5 h-5" />
                </button>
              </Dialog.Close>
            </div>
            <div className="flex-grow overflow-auto p-8 lg:p-12">
              {focusModal && (
                <div className="text-sm sm:text-base leading-relaxed max-w-5xl mx-auto font-mono">
                  <AnnotatedCode html={focusModal.code.html} annotations={focusModal.code.annotations} />
                </div>
              )}
            </div>
          </Dialog.Content>
        </Dialog.Portal>
      </Dialog.Root>
    </main>
  );
};

export default PatternPageClient;
