export interface CodeSegment {
  code: string;
  type: 'core' | 'variation';
  explanation?: string;
}

export interface VariationProblem {
  id: string;
  title: string;
  title_zh?: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  leetcodeUrl?: string;
  description: string;
  description_zh?: string;
  coreLogic: string;
  coreLogicCpp?: string;
  adaptationLogic: string;
  adaptationLogicCpp?: string;
  explanation: string;
  explanation_zh?: string;
  fullCode: string;
  fullCodeCpp?: string;
}

export interface AlgorithmPattern {
  id: string;
  name: string;
  name_zh?: string;
  category: string;
  description: string;
  description_zh?: string;
  imageUrl?: string;
  complexity: {
    time: string;
    space: string;
  };
  coreTemplate: string;
  coreTemplateCpp?: string;
  variations: VariationProblem[];
}

export interface TemplateVariantItem {
  id: string;
  file: string;
  summary: string;
  origin: string;
  code: string;
}

export interface LibrarySolution {
  id: string;
  problemId: number;
  titleSlug: string;
  title: string;
  titleZh?: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  rating: number | null;
  contest?: string | null;
  leetcodeUrl: string;
  officialTags: string[];
  patternIds: string[];
  templateVariant: string | string[] | null;
  variableMapping: Record<string, string>;
  complexity: {
    time: string;
    space: string;
  };
  summary: string;
  annotatedCode: string;
  sourceFile: string;
}

export interface PatternStats {
  total: number;
  easy: number;
  medium: number;
  hard: number;
  avgRating: number | null;
  minRating: number | null;
  maxRating: number | null;
}

export interface LibraryPatternSummary {
  id: string;
  slug: string;
  category: string;
  name: string;
  origin: string;
  devNote?: string;
  variantCount: number;
  variantSummaries: string[];
  stats: PatternStats;
}

export interface LibraryPattern extends LibraryPatternSummary {
  variants: TemplateVariantItem[];
  solutions: LibrarySolution[];
}

export interface SearchableProblem {
  problemId: number;
  title: string;
  titleZh?: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  rating: number | null;
  primarySlug: string;
  patternIds: string[];
}
