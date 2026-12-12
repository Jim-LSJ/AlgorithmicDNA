"use client";

import React, { useState } from 'react';
import Link from 'next/link';
import { LibraryPatternSummary } from '@/types';
import { ChevronRight, Boxes, Layers, TrendingUp } from 'lucide-react';
import { useLanguage } from './LanguageContext';
import { getCategoryImageUrl } from '@/lib/categories';

interface PatternCardProps {
  pattern: LibraryPatternSummary;
}

const PatternCard: React.FC<PatternCardProps> = ({ pattern }) => {
  const { t } = useLanguage();
  const [imgError, setImgError] = useState(false);
  const resolvedImageUrl = getCategoryImageUrl(pattern.category);

  const subtitle =
    pattern.variantSummaries.length > 0
      ? pattern.variantSummaries.slice(0, 2).join(' · ')
      : pattern.devNote || pattern.category;

  return (
    <Link href={`/patterns/${pattern.slug}`}>
      <div className="group bg-white rounded-3xl border border-slate-200 overflow-hidden hover:shadow-2xl hover:shadow-blue-500/10 hover:-translate-y-1.5 transition-all duration-300 flex flex-col h-full bg-gradient-to-b from-white to-slate-50/50">
        {/* Pattern Image Thumbnail */}
        <div className="relative h-36 w-full overflow-hidden bg-slate-100">
          {resolvedImageUrl && !imgError ? (
            <img
              src={resolvedImageUrl}
              alt={pattern.name}
              onError={() => setImgError(true)}
              className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-700"
            />
          ) : (
            <div className="w-full h-full flex items-center justify-center bg-slate-50">
              <Boxes className="w-10 h-10 text-slate-200" />
            </div>
          )}
          <div className="absolute inset-0 bg-gradient-to-t from-slate-900/70 via-slate-900/10 to-transparent" />

          <div className="absolute bottom-3 left-4 flex items-center gap-2">
            <span className="text-[10px] font-black uppercase tracking-wider text-white/95 bg-slate-900/60 backdrop-blur-md px-2.5 py-1 rounded-lg border border-white/15">
              {pattern.id}
            </span>
          </div>

          <div className="absolute top-3 right-3 translate-y-1 opacity-0 group-hover:translate-y-0 group-hover:opacity-100 transition-all">
            <div className="bg-white/90 backdrop-blur-md p-1.5 rounded-full shadow-lg">
              <ChevronRight className="w-4 h-4 text-blue-600" />
            </div>
          </div>
        </div>

        <div className="p-5 flex flex-col flex-grow">
          <h3 className="text-lg font-bold text-slate-900 group-hover:text-blue-600 transition-colors line-clamp-1 mb-1.5">
            {pattern.name}
          </h3>

          <p className="text-slate-500 text-xs mb-4 line-clamp-2 leading-relaxed min-h-[2.25rem]">
            {subtitle}
          </p>

          <div className="mt-auto space-y-2.5 pt-3 border-t border-slate-100">
            <div className="flex flex-wrap items-center gap-1.5 text-[11px] font-bold">
              <span className="px-2 py-0.5 rounded-md bg-blue-50 text-blue-700 border border-blue-100">
                {pattern.stats.total} {t('variations_count')}
              </span>
              {pattern.variantCount > 0 && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-slate-100 text-slate-600">
                  <Layers className="w-3 h-3" />
                  {pattern.variantCount} {t('variants_unit')}
                </span>
              )}
              {pattern.stats.avgRating !== null && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-amber-50 text-amber-700 border border-amber-100">
                  <TrendingUp className="w-3 h-3" />
                  {pattern.stats.avgRating}
                </span>
              )}
            </div>

            <div className="flex items-center gap-2 text-[10px] font-bold text-slate-400">
              <span className="text-emerald-600">E {pattern.stats.easy}</span>
              <span>·</span>
              <span className="text-amber-600">M {pattern.stats.medium}</span>
              <span>·</span>
              <span className="text-rose-600">H {pattern.stats.hard}</span>
            </div>
          </div>
        </div>
      </div>
    </Link>
  );
};

export default PatternCard;
