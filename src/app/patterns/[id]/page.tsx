import React from 'react';
import { notFound } from 'next/navigation';
import {
  getAllPatternSlugs,
  getLibraryPatternBySlug,
  readTemplateFileCode,
} from '@/lib/library';
import { highlightWithAnnotations, Annotation } from '@/lib/shiki';
import PatternPageClient from '@/components/PatternPageClient';

interface PatternPageProps {
  params: {
    id: string;
  };
}

export interface HighlightedResult {
  html: string;
  annotations: Annotation[];
}

export async function generateStaticParams() {
  return getAllPatternSlugs().map((id) => ({ id }));
}

const PatternPage = async ({ params }: PatternPageProps) => {
  const pattern = getLibraryPatternBySlug(params.id);

  if (!pattern) {
    notFound();
  }

  // Highlight all template variants once (keyed by relative file path)
  const highlightedTemplates: Record<string, HighlightedResult> = {};

  for (const variant of pattern.variants) {
    if (variant.code) {
      highlightedTemplates[variant.file] = await highlightWithAnnotations(variant.code, 'python');
    }
  }

  // Also ensure any referenced templateVariant from combined/cross-pattern solutions is highlighted
  for (const sol of pattern.solutions) {
    const tvList = Array.isArray(sol.templateVariant)
      ? sol.templateVariant
      : sol.templateVariant
        ? [sol.templateVariant]
        : [];
    for (const relFile of tvList) {
      if (relFile && !highlightedTemplates[relFile]) {
        const code = readTemplateFileCode(relFile);
        if (code) {
          highlightedTemplates[relFile] = await highlightWithAnnotations(code, 'python');
        }
      }
    }
  }

  // Highlight each solution's annotatedCode
  const highlightedSolutions: Record<string, HighlightedResult> = {};
  for (const sol of pattern.solutions) {
    highlightedSolutions[sol.id] = await highlightWithAnnotations(sol.annotatedCode, 'python');
  }

  return (
    <PatternPageClient
      pattern={pattern}
      highlightedTemplates={highlightedTemplates}
      highlightedSolutions={highlightedSolutions}
    />
  );
};

export default PatternPage;
export const dynamic = 'force-static';
export const dynamicParams = false;
