import { TranslationKey } from './i18n';

/**
 * Maps every category name (from both `patterns/registry.json` and `src/data/patterns/`)
 * to its i18n translation key.
 */
export const CATEGORY_TRANSLATION_MAP: Record<string, TranslationKey> = {
  "Dynamic Programming": "cat_dp",
  "Graph": "cat_graph",
  "Binary Search": "cat_bs",
  "Interval": "cat_interval",
  "Sliding Window": "cat_sw",
  "Binary Tree": "cat_tree",
  "Priority Queue / Heap": "cat_heap",
  "Priority Queue (Heap)": "cat_heap",
  "Heap": "cat_heap",
  "Prefix Sum & Difference Array": "cat_prefix",
  "Prefix Sum": "cat_prefix",
  "Monotonic Stack & Queue": "cat_stack",
  "Monotonic Stack": "cat_monotonic_stack",
  "Monotonic Queue": "cat_monotonic_queue",
  "Stack": "cat_stack_basic",
  "Trie": "cat_trie",
  "Segment Tree & Fenwick Tree": "cat_segment",
  "Segment Tree": "cat_segment",
  "Design & Cache": "cat_cache",
  "Design": "cat_cache",
  "HashMap & Set Patterns": "cat_hash",
  "HashMap": "cat_hash",
  "Sorting & Searching": "cat_sorting",
  "Sorting": "cat_sorting",
  "Quick Select": "cat_quick_select",
  "Linked List": "cat_list",
  "Math & Strings": "cat_math",
  "Math": "cat_math",
  "Palindrome": "cat_palindrome",
  "Backtracking": "cat_bt",
  "Greedy": "cat_greedy",
  "Divide and Conquer": "cat_dc",
  "Bit Manipulation": "cat_bit",
  "Two Pointers": "cat_two_pointers",
  "Array": "cat_array",
  "Combined Patterns": "cat_combined",
  "Misc & Ad-hoc": "cat_misc",
};

/**
 * Default thumbnail asset path for each algorithm category.
 * Every path here corresponds to a real file in `public/patterns/`.
 */
export const CATEGORY_IMAGE_MAP: Record<string, string> = {
  "Dynamic Programming": "/patterns/dp.png",
  "Graph": "/patterns/graph.png",
  "Binary Search": "/patterns/binary-search.png",
  "Interval": "/patterns/interval.png",
  "Sliding Window": "/patterns/sliding-window.png",
  "Binary Tree": "/patterns/binary-tree.png",
  "Priority Queue / Heap": "/patterns/heap.png",
  "Priority Queue (Heap)": "/patterns/heap.png",
  "Heap": "/patterns/heap.png",
  "Prefix Sum & Difference Array": "/patterns/prefix-sum.png",
  "Prefix Sum": "/patterns/prefix-sum.png",
  "Monotonic Stack & Queue": "/patterns/monotonic-stack.png",
  "Monotonic Stack": "/patterns/monotonic-stack.png",
  "Monotonic Queue": "/patterns/monotonic-queue.svg",
  "Stack": "/patterns/stack.svg",
  "Trie": "/patterns/trie.png",
  "Segment Tree & Fenwick Tree": "/patterns/segment-tree.png",
  "Segment Tree": "/patterns/segment-tree.png",
  "Design & Cache": "/patterns/design.png",
  "Design": "/patterns/design.png",
  "HashMap & Set Patterns": "/patterns/hashmap.png",
  "HashMap": "/patterns/hashmap.png",
  "Sorting & Searching": "/patterns/sorting.png",
  "Sorting": "/patterns/sorting.png",
  "Quick Select": "/patterns/quick-select.png",
  "Linked List": "/patterns/linked-list.png",
  "Math & Strings": "/patterns/math.png",
  "Math": "/patterns/math.png",
  "Palindrome": "/patterns/palindrome.svg",
  "Backtracking": "/patterns/backtracking.png",
  "Greedy": "/patterns/greedy.png",
  "Divide and Conquer": "/patterns/divide-conquer.png",
  "Bit Manipulation": "/patterns/bit.svg",
  "Two Pointers": "/patterns/two-pointers.png",
  "Array": "/patterns/array.svg",
  "Combined Patterns": "/patterns/graph.png",
  "Misc & Ad-hoc": "/patterns/math.png",
};

const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH || '';

export function withBasePath(assetPath?: string): string | undefined {
  if (!assetPath) return undefined;
  if (assetPath.startsWith('http://') || assetPath.startsWith('https://')) return assetPath;
  if (BASE_PATH && assetPath.startsWith(BASE_PATH)) return assetPath;
  return `${BASE_PATH}${assetPath}`;
}

export function getCategoryTranslationKey(category: string): TranslationKey | undefined {
  return CATEGORY_TRANSLATION_MAP[category];
}

export function getCategoryImageUrl(category: string): string | undefined {
  return withBasePath(CATEGORY_IMAGE_MAP[category]);
}
