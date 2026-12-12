import fs from 'fs';
import path from 'path';
import {
  LibraryPattern,
  LibraryPatternSummary,
  LibrarySolution,
  PatternStats,
  SearchableProblem,
  TemplateVariantItem,
} from '@/types';

const ROOT_DIR = process.cwd();
const PATTERNS_DIR = path.join(ROOT_DIR, 'patterns');
const REGISTRY_PATH = path.join(PATTERNS_DIR, 'registry.json');
const SOLUTIONS_DIR = path.join(ROOT_DIR, 'solutions');

interface RawRegistryVariant {
  id: string;
  file: string;
  summary: string;
  origin?: string;
}

interface RawRegistryPattern {
  id: string;
  category: string;
  name: string;
  origin?: string;
  devNote?: string;
  variants: RawRegistryVariant[];
}

interface RawRegistry {
  patterns: RawRegistryPattern[];
}

export function patternIdToSlug(patternId: string): string {
  return patternId.replace(/\//g, '--');
}

function walkJsonFiles(dir: string): string[] {
  if (!fs.existsSync(dir)) return [];
  const results: string[] = [];
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      results.push(...walkJsonFiles(full));
    } else if (entry.isFile() && entry.name.endsWith('.json')) {
      results.push(full);
    }
  }
  return results;
}

function computeStats(solutions: LibrarySolution[]): PatternStats {
  let easy = 0;
  let medium = 0;
  let hard = 0;
  const ratings: number[] = [];

  for (const s of solutions) {
    if (s.difficulty === 'Easy') easy++;
    else if (s.difficulty === 'Medium') medium++;
    else if (s.difficulty === 'Hard') hard++;
    if (typeof s.rating === 'number' && !Number.isNaN(s.rating)) {
      ratings.push(s.rating);
    }
  }

  return {
    total: solutions.length,
    easy,
    medium,
    hard,
    avgRating: ratings.length > 0 ? Math.round((ratings.reduce((a, b) => a + b, 0) / ratings.length) * 10) / 10 : null,
    minRating: ratings.length > 0 ? Math.min(...ratings) : null,
    maxRating: ratings.length > 0 ? Math.max(...ratings) : null,
  };
}

let cachedPatterns: LibraryPattern[] | null = null;
let cachedAllSolutions: LibrarySolution[] | null = null;

function loadAllSolutions(): LibrarySolution[] {
  if (cachedAllSolutions) return cachedAllSolutions;

  const files = walkJsonFiles(SOLUTIONS_DIR);
  const solutions: LibrarySolution[] = [];

  for (const filePath of files) {
    try {
      const raw = JSON.parse(fs.readFileSync(filePath, 'utf-8'));
      const relPath = path.relative(ROOT_DIR, filePath).replace(/\\/g, '/');
      const pid = Number(raw.problemId);
      const patternIds: string[] = Array.isArray(raw.patternIds)
        ? raw.patternIds
        : raw.patternId
          ? [raw.patternId]
          : ['misc'];

      solutions.push({
        id: `${pid}-${relPath}`,
        problemId: pid,
        titleSlug: raw.titleSlug || '',
        title: raw.title || `Problem #${pid}`,
        titleZh: raw.titleZh || undefined,
        difficulty: raw.difficulty || 'Medium',
        rating: typeof raw.rating === 'number' ? raw.rating : null,
        contest: raw.contest || null,
        leetcodeUrl: raw.leetcodeUrl || `https://leetcode.com/problems/${raw.titleSlug}/`,
        officialTags: Array.isArray(raw.officialTags) ? raw.officialTags : [],
        patternIds,
        templateVariant: raw.templateVariant ?? null,
        variableMapping: raw.variableMapping && typeof raw.variableMapping === 'object' ? raw.variableMapping : {},
        complexity: {
          time: raw.complexity?.time || 'N/A',
          space: raw.complexity?.space || 'N/A',
        },
        summary: raw.summary || '',
        annotatedCode: raw.annotatedCode || '',
        sourceFile: relPath,
      });
    } catch {
      // Skip malformed files if any
    }
  }

  solutions.sort((a, b) => a.problemId - b.problemId || a.sourceFile.localeCompare(b.sourceFile));
  cachedAllSolutions = solutions;
  return solutions;
}

export function getAllLibraryPatterns(): LibraryPattern[] {
  if (cachedPatterns) return cachedPatterns;

  const registry: RawRegistry = JSON.parse(fs.readFileSync(REGISTRY_PATH, 'utf-8'));
  const allSolutions = loadAllSolutions();

  const byPatternId = new Map<string, LibrarySolution[]>();
  const miscSolutions: LibrarySolution[] = [];
  const combinedSolutions: LibrarySolution[] = [];

  for (const sol of allSolutions) {
    const pids = sol.patternIds;
    if (pids.length === 1 && pids[0] === 'misc') {
      miscSolutions.push(sol);
      continue;
    }
    if (pids.length > 1) {
      combinedSolutions.push(sol);
    }
    for (const pid of pids) {
      if (!byPatternId.has(pid)) byPatternId.set(pid, []);
      byPatternId.get(pid)!.push(sol);
    }
  }

  const patterns: LibraryPattern[] = registry.patterns.map((p) => {
    const variants: TemplateVariantItem[] = (p.variants || []).map((v) => {
      const absFile = path.join(ROOT_DIR, v.file);
      let code = '';
      if (fs.existsSync(absFile)) {
        code = fs.readFileSync(absFile, 'utf-8');
      }
      return {
        id: v.id,
        file: v.file,
        summary: v.summary || v.id,
        origin: v.origin || 'user',
        code,
      };
    });

    const solutions = byPatternId.get(p.id) || [];
    return {
      id: p.id,
      slug: patternIdToSlug(p.id),
      category: p.category,
      name: p.name,
      origin: p.origin || 'user',
      devNote: p.devNote || '',
      variantCount: variants.length,
      variantSummaries: variants.map((v) => v.summary),
      stats: computeStats(solutions),
      variants,
      solutions,
    };
  });

  if (combinedSolutions.length > 0) {
    patterns.push({
      id: 'combined',
      slug: 'combined',
      category: 'Combined Patterns',
      name: 'Multi-Pattern Combinations',
      origin: 'user',
      devNote: 'Problems combining two or more canonical algorithm templates.',
      variantCount: 0,
      variantSummaries: ['Multi-template combinations'],
      stats: computeStats(combinedSolutions),
      variants: [],
      solutions: combinedSolutions,
    });
  }

  if (miscSolutions.length > 0) {
    patterns.push({
      id: 'misc',
      slug: 'misc',
      category: 'Misc & Ad-hoc',
      name: 'Ad-hoc, Math & Simulation',
      origin: 'user',
      devNote: 'Problems solved via math, greedy observation, simulation, or custom design without a single canonical template.',
      variantCount: 0,
      variantSummaries: ['Ad-hoc / Math / Greedy / Design'],
      stats: computeStats(miscSolutions),
      variants: [],
      solutions: miscSolutions,
    });
  }

  cachedPatterns = patterns;
  return patterns;
}

export function getLibraryDashboardData(): {
  patterns: LibraryPatternSummary[];
  searchableProblems: SearchableProblem[];
  totalCanonicalPatterns: number;
  totalVariants: number;
  totalUniqueProblems: number;
  totalSolutionEntries: number;
} {
  const all = getAllLibraryPatterns();
  const allSolutions = loadAllSolutions();

  const summaries: LibraryPatternSummary[] = all.map(({ variants: _v, solutions: _s, ...rest }) => rest);

  const uniqueProblemIds = new Set<number>();
  const searchableProblems: SearchableProblem[] = [];
  const seenSearchPid = new Set<number>();

  for (const sol of allSolutions) {
    uniqueProblemIds.add(sol.problemId);
    if (!seenSearchPid.has(sol.problemId)) {
      seenSearchPid.add(sol.problemId);
      const primaryPid = sol.patternIds[0] || 'misc';
      const primarySlug = sol.patternIds.length > 1 ? 'combined' : patternIdToSlug(primaryPid);
      searchableProblems.push({
        problemId: sol.problemId,
        title: sol.title,
        titleZh: sol.titleZh,
        difficulty: sol.difficulty,
        rating: sol.rating,
        primarySlug,
        patternIds: sol.patternIds,
      });
    }
  }

  const canonical = all.filter((p) => p.id !== 'misc' && p.id !== 'combined');
  const totalVariants = canonical.reduce((acc, p) => acc + p.variantCount, 0);

  return {
    patterns: summaries,
    searchableProblems,
    totalCanonicalPatterns: canonical.length,
    totalVariants,
    totalUniqueProblems: uniqueProblemIds.size,
    totalSolutionEntries: allSolutions.length,
  };
}

export function getAllPatternSlugs(): string[] {
  return getAllLibraryPatterns().map((p) => p.slug);
}

export function getLibraryPatternBySlug(slug: string): LibraryPattern | undefined {
  return getAllLibraryPatterns().find((p) => p.slug === slug);
}

export function readTemplateFileCode(relFile: string): string | null {
  const abs = path.join(ROOT_DIR, relFile);
  if (!fs.existsSync(abs)) return null;
  return fs.readFileSync(abs, 'utf-8');
}
