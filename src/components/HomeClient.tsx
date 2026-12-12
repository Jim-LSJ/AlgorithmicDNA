"use client";

import React, { useMemo, useState } from 'react';
import Link from 'next/link';
import { useLanguage } from '@/components/LanguageContext';
import LanguageSelector from '@/components/LanguageSelector';
import PatternCard from '@/components/PatternCard';
import { Dna, Sparkles, BookOpen, Layers, Search, ArrowRight, X } from 'lucide-react';
import { LibraryPatternSummary, SearchableProblem } from '@/types';
import { getCategoryTranslationKey } from '@/lib/categories';

interface HomeClientProps {
  patterns: LibraryPatternSummary[];
  searchableProblems: SearchableProblem[];
  totalCanonicalPatterns: number;
  totalVariants: number;
  totalUniqueProblems: number;
}

export default function HomeClient({
  patterns,
  searchableProblems,
  totalCanonicalPatterns,
  totalVariants,
  totalUniqueProblems,
}: HomeClientProps) {
  const { t, language } = useLanguage();
  const [query, setQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');

  const categories = useMemo(
    () => Array.from(new Set(patterns.map((p) => p.category))),
    [patterns]
  );

  const searchResults = useMemo(() => {
    const q = query.trim().toLowerCase().replace(/^#/, '');
    if (!q) return { matchedProblems: [] as SearchableProblem[], matchedPatterns: [] as LibraryPatternSummary[] };

    const matchedProblems = searchableProblems
      .filter(
        (p) =>
          String(p.problemId) === q ||
          String(p.problemId).includes(q) ||
          p.title.toLowerCase().includes(q) ||
          (p.titleZh && p.titleZh.toLowerCase().includes(q)) ||
          p.patternIds.some((pid) => pid.toLowerCase().includes(q))
      )
      .slice(0, 12);

    const matchedPatterns = patterns
      .filter(
        (p) =>
          p.name.toLowerCase().includes(q) ||
          p.id.toLowerCase().includes(q) ||
          p.category.toLowerCase().includes(q)
      )
      .slice(0, 6);

    return { matchedProblems, matchedPatterns };
  }, [query, searchableProblems, patterns]);

  const visibleCategories =
    selectedCategory === 'ALL' ? categories : categories.filter((c) => c === selectedCategory);

  const difficultyColor = (diff: string) => {
    if (diff === 'Easy') return 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30';
    if (diff === 'Medium') return 'bg-amber-500/15 text-amber-300 border-amber-500/30';
    return 'bg-rose-500/15 text-rose-300 border-rose-500/30';
  };

  return (
    <main className="min-h-screen bg-slate-50 antialiased selection:bg-blue-100 selection:text-blue-900">
      <header className="bg-slate-900 relative pt-10 pb-36 overflow-hidden">
        <nav className="container mx-auto px-6 h-16 flex items-center justify-between relative z-50">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-blue-600 flex items-center justify-center">
              <Dna className="w-5 h-5 text-white" />
            </div>
            <span className="text-white font-black tracking-tighter text-lg">{t('title')}</span>
          </div>
          <LanguageSelector />
        </nav>

        <div className="absolute top-0 left-0 w-full h-full pointer-events-none">
          <div className="absolute top-[-10%] left-[-5%] w-[40%] h-[60%] bg-blue-600/20 blur-[120px] rounded-full animate-pulse" />
          <div
            className="absolute bottom-[-10%] right-[-5%] w-[40%] h-[60%] bg-indigo-600/10 blur-[120px] rounded-full animate-pulse"
            style={{ animationDelay: '1s' }}
          />
        </div>

        <div className="container mx-auto px-6 relative z-20 text-center py-8">
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-blue-500/10 border border-blue-500/20 mb-6 backdrop-blur-md">
            <Sparkles className="w-4 h-4 text-blue-400" />
            <span className="text-blue-400 text-xs font-bold uppercase tracking-widest leading-none">
              {t('hero_badge')}
            </span>
          </div>

          <h1 className="text-5xl md:text-7xl font-black text-white mb-6 tracking-tighter">
            {t('title').split(' ')[0]}{' '}
            <span className="bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-indigo-400">
              {t('title').split(' ').slice(1).join(' ')}
            </span>
          </h1>

          <p className="text-slate-400 text-lg md:text-xl max-w-2xl mx-auto leading-relaxed mb-10 font-medium">
            {t('tagline')}
          </p>

          {/* Live Stats */}
          <div className="flex flex-wrap items-center justify-center gap-4 mb-10">
            <div className="flex items-center gap-3 px-5 py-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xl">
              <BookOpen className="w-5 h-5 text-blue-400" />
              <div className="text-left">
                <div className="text-white font-bold leading-none text-lg">{totalCanonicalPatterns}</div>
                <div className="text-slate-400 text-[10px] font-bold uppercase tracking-wider mt-1">
                  {t('core_patterns')}
                </div>
              </div>
            </div>
            <div className="flex items-center gap-3 px-5 py-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xl">
              <Layers className="w-5 h-5 text-emerald-400" />
              <div className="text-left">
                <div className="text-white font-bold leading-none text-lg">{totalVariants}</div>
                <div className="text-slate-400 text-[10px] font-bold uppercase tracking-wider mt-1">
                  {t('template_variants')}
                </div>
              </div>
            </div>
            <div className="flex items-center gap-3 px-5 py-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xl">
              <Dna className="w-5 h-5 text-indigo-400" />
              <div className="text-left">
                <div className="text-white font-bold leading-none text-lg">{totalUniqueProblems}</div>
                <div className="text-slate-400 text-[10px] font-bold uppercase tracking-wider mt-1">
                  {t('solved_problems')}
                </div>
              </div>
            </div>
          </div>

          {/* Global Search Bar */}
          <div className="max-w-2xl mx-auto relative">
            <div className="relative">
              <Search className="w-5 h-5 text-slate-400 absolute left-4 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder={t('search_placeholder')}
                className="w-full pl-12 pr-10 py-4 rounded-2xl bg-white/10 border border-white/15 text-white placeholder-slate-400 backdrop-blur-xl focus:outline-none focus:ring-2 focus:ring-blue-500/60 focus:bg-white/15 transition-all text-sm"
              />
              {query && (
                <button
                  onClick={() => setQuery('')}
                  className="absolute right-3.5 top-1/2 -translate-y-1/2 p-1 rounded-full text-slate-400 hover:text-white hover:bg-white/10"
                >
                  <X className="w-4 h-4" />
                </button>
              )}
            </div>

            {query.trim() && (
              <div className="mt-3 bg-slate-900/95 border border-white/15 rounded-2xl shadow-2xl backdrop-blur-xl text-left overflow-hidden max-h-[420px] overflow-y-auto">
                {searchResults.matchedPatterns.length === 0 && searchResults.matchedProblems.length === 0 ? (
                  <div className="p-6 text-center text-slate-400 text-sm">{t('no_matching_problems')}</div>
                ) : (
                  <div className="divide-y divide-white/10">
                    {searchResults.matchedPatterns.map((pat) => (
                      <Link
                        key={pat.slug}
                        href={`/patterns/${pat.slug}`}
                        className="flex items-center justify-between px-5 py-3 hover:bg-white/5 transition-colors"
                      >
                        <div>
                          <span className="text-[10px] font-black uppercase tracking-wider text-blue-400 mr-2">
                            PATTERN
                          </span>
                          <span className="text-white font-semibold text-sm">{pat.name}</span>
                          <span className="text-slate-400 text-xs ml-2">({pat.stats.total})</span>
                        </div>
                        <ArrowRight className="w-4 h-4 text-slate-500" />
                      </Link>
                    ))}
                    {searchResults.matchedProblems.map((prob) => (
                      <Link
                        key={prob.problemId}
                        href={`/patterns/${prob.primarySlug}?problem=${prob.problemId}`}
                        className="flex items-center justify-between px-5 py-3 hover:bg-white/5 transition-colors gap-3"
                      >
                        <div className="min-w-0">
                          <div className="flex items-center gap-2 flex-wrap">
                            <span className="font-mono text-xs font-bold text-blue-400">#{prob.problemId}</span>
                            <span className="text-white font-medium text-sm truncate">
                              {language === 'zh' && prob.titleZh ? `${prob.titleZh} (${prob.title})` : prob.title}
                            </span>
                          </div>
                          <div className="text-[11px] text-slate-400 mt-0.5">
                            {prob.patternIds.join(' + ')}
                          </div>
                        </div>
                        <div className="flex items-center gap-2 shrink-0">
                          {prob.rating !== null && (
                            <span className="text-[11px] font-mono font-bold text-amber-300 bg-amber-500/10 px-2 py-0.5 rounded-md border border-amber-500/20">
                              {prob.rating}
                            </span>
                          )}
                          <span
                            className={`text-[10px] font-bold px-2 py-0.5 rounded-md border ${difficultyColor(prob.difficulty)}`}
                          >
                            {prob.difficulty}
                          </span>
                        </div>
                      </Link>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        <div className="absolute bottom-0 left-0 w-full h-24 bg-gradient-to-t from-slate-50 to-transparent pointer-events-none" />
      </header>

      {/* Category Filter Pills */}
      <div className="container mx-auto px-6 -mt-12 relative z-20 mb-10">
        <div className="bg-white/90 backdrop-blur-md border border-slate-200 rounded-2xl p-3 shadow-sm flex flex-wrap gap-2">
          <button
            onClick={() => setSelectedCategory('ALL')}
            className={`px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all ${
              selectedCategory === 'ALL'
                ? 'bg-slate-900 text-white shadow-sm'
                : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
            }`}
          >
            {t('all_categories')} ({patterns.length})
          </button>
          {categories.map((category) => {
            const key = getCategoryTranslationKey(category);
            const label = key ? t(key) : category;
            return (
              <button
                key={category}
                onClick={() => setSelectedCategory(category)}
                className={`px-3.5 py-1.5 rounded-xl text-xs font-bold transition-all ${
                  selectedCategory === category
                    ? 'bg-blue-600 text-white shadow-sm'
                    : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                }`}
              >
                {label}
              </button>
            );
          })}
        </div>
      </div>

      {/* Pattern Cards Grid */}
      <div className="container mx-auto px-6 pb-20 relative z-10">
        {visibleCategories.map((category) => {
          const categoryPatterns = patterns.filter((p) => p.category === category);
          const translationKey = getCategoryTranslationKey(category);
          const translatedCategory = translationKey ? t(translationKey) : category;

          return (
            <div key={category} className="mb-14">
              <div className="flex items-center gap-4 mb-6">
                <h2 className="text-2xl font-black text-slate-800 tracking-tight flex items-center gap-2">
                  <span className="w-2 h-7 bg-blue-600 rounded-full" />
                  {translatedCategory}
                </h2>
                <div className="h-px flex-1 bg-slate-200" />
                <span className="text-slate-400 text-xs font-bold uppercase tracking-widest">
                  {categoryPatterns.length} {t('core_patterns')}
                </span>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {categoryPatterns.map((pattern) => (
                  <PatternCard key={pattern.slug} pattern={pattern} />
                ))}
              </div>
            </div>
          );
        })}
      </div>
    </main>
  );
}
