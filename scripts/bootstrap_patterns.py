#!/usr/bin/env python3
"""One-time bootstrap script to generate patterns/ and patterns/registry.json from Code Interview Cheetsheet.md."""

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERNS_DIR = ROOT / "patterns"

TEMPLATES = [
    # ==================== Dynamic Programming ====================
    {
        "id": "dp/lis",
        "category": "Dynamic Programming",
        "name": "Longest Increasing Subsequence (LIS)",
        "variants": [
            {
                "id": "lis_1",
                "file": "patterns/dp/lis_1.py",
                "summary": "O(N^2) DP",
                "code": '''def lis_dp(nums):
    n = len(nums)
    dp = [1 for i in range(n)]

    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
''',
            },
            {
                "id": "lis_2",
                "file": "patterns/dp/lis_2.py",
                "summary": "O(N log N) Patience Sort with binary search",
                "code": '''import bisect


def lis_binary_search(nums):
    end_deck = []
    for num in nums:
        idx = bisect.bisect_left(end_deck, num)
        if idx == len(end_deck):
            end_deck.append(num)
        else:
            end_deck[idx] = num

    return len(end_deck)
''',
            },
        ],
    },
    {
        "id": "dp/number-of-lis",
        "category": "Dynamic Programming",
        "name": "Number of LIS",
        "variants": [
            {
                "id": "number-of-lis_1",
                "file": "patterns/dp/number-of-lis_1.py",
                "summary": "O(N^2) DP",
                "code": '''def number_of_lis_dp(nums):
    n = len(nums)
    dp = [1 for i in range(n)]  # dp[i] = longest length ending at nums[i]
    count = [1 for i in range(n)]

    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if dp[i] < dp[j] + 1:
                    dp[i] = dp[j] + 1
                    count[i] = count[j]
                elif dp[i] == dp[j] + 1:
                    count[i] += count[j]

    max_length = max(dp)
    total_count = sum(count[i] for i in range(len(count)) if dp[i] == max_length)
    return total_count
''',
            },
            {
                "id": "number-of-lis_2",
                "file": "patterns/dp/number-of-lis_2.py",
                "summary": "O(N log N) Binary Indexed Tree",
                "code": '''from typing import Tuple


class BIT:
    def __init__(self, size):
        self.size = size
        self.lengths = [0] * (size + 1)
        self.counts = [0] * (size + 1)

    def update(self, i, length, count):
        while i <= self.size:
            if self.lengths[i] < length:
                self.lengths[i] = length
                self.counts[i] = count
            elif self.lengths[i] == length:
                self.counts[i] += count
            i += i & (-i)

    def query(self, i) -> Tuple[int, int]:
        max_len, count = 0, 0
        while i > 0:
            if self.lengths[i] > max_len:
                max_len = self.lengths[i]
                count = self.counts[i]
            elif self.lengths[i] == max_len:
                count += self.counts[i]
            i -= i & (-i)
        return max_len, count


def numberOfLIS(nums):
    sorted_nums = sorted(set(nums))
    index = {num: idx + 1 for idx, num in enumerate(sorted_nums)}
    bit = BIT(len(index))
    for num in nums:
        idx = index[num]
        max_len, count = bit.query(idx - 1)
        bit.update(idx, max_len + 1, max(count, 1))

    return bit.query(len(index))
''',
            },
        ],
    },
    {
        "id": "dp/lcs",
        "category": "Dynamic Programming",
        "name": "Longest Common Subsequence (LCS)",
        "variants": [
            {
                "id": "lcs_1",
                "file": "patterns/dp/lcs_1.py",
                "summary": "2D DP",
                "code": '''def lcs_2d(s1, s2):
    dp = [[0 for j in range(len(s2) + 1)] for i in range(len(s1) + 1)]

    for i in range(1, len(s1) + 1):
        for j in range(1, len(s2) + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[len(s1)][len(s2)]
''',
            },
            {
                "id": "lcs_2",
                "file": "patterns/dp/lcs_2.py",
                "summary": "1D Rolling DP",
                "code": '''def lcs_1d(s1, s2):
    if len(s1) < len(s2):
        s1, s2 = s2, s1

    dp = [0 for j in range(len(s2) + 1)]
    for i in range(1, len(s1) + 1):
        pre_dp = dp[:]
        for j in range(1, len(s2) + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[j] = pre_dp[j - 1] + 1
            else:
                dp[j] = max(pre_dp[j], dp[j - 1])

    return dp[len(s2)]
''',
            },
        ],
    },
    {
        "id": "dp/bitmask",
        "category": "Dynamic Programming",
        "name": "Bitmask DP",
        "variants": [
            {
                "id": "bitmask_1",
                "file": "patterns/dp/bitmask_1.py",
                "summary": "Top-down memoized bitmask DP",
                "code": '''from functools import lru_cache
import math


def bitmask_dp(nums, compute_cost):
    n = len(nums)

    @lru_cache(None)
    def dp(used_mask, curr_idx):
        # termination condition
        if used_mask == ((1 << n) - 1):
            return 0

        curr_cost = compute_cost(curr_idx)
        min_cost = math.inf
        for i in range(curr_idx + 1, len(nums)):
            if used_mask & (1 << i) == 0:  # not used
                suffix_cost = dp(used_mask | (1 << i), i)
                min_cost = min(min_cost, suffix_cost)
        return min_cost + curr_cost

    return dp(0, -1)
''',
            },
        ],
    },
    # ==================== Graph ====================
    {
        "id": "graph/bfs",
        "category": "Graph",
        "name": "Breadth First Search (BFS)",
        "variants": [
            {
                "id": "bfs_1",
                "file": "patterns/graph/bfs_1.py",
                "summary": "Queue-based BFS",
                "code": '''from collections import deque


def bfs_queue(n, graph, src):
    visited = [False] * n
    visited[src] = True
    queue = deque([src])  # double-ended queue

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
''',
            },
            {
                "id": "bfs_2",
                "file": "patterns/graph/bfs_2.py",
                "summary": "Level-by-level BFS",
                "code": '''def bfs_level(n, graph, src):
    visited = [False] * n
    visited[src] = True
    level = [src]

    while level:
        next_level = []
        for node in level:
            for neighbor in graph[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    next_level.append(neighbor)
        level = next_level
''',
            },
        ],
    },
    {
        "id": "graph/union-find",
        "category": "Graph",
        "name": "Union Find (Disjoint Set)",
        "variants": [
            {
                "id": "union-find_1",
                "file": "patterns/graph/union-find_1.py",
                "summary": "Functional Union-Find",
                "code": '''def connected_components(n, edges):
    # Suppose node id is 0 to n-1
    parent = [i for i in range(n)]

    def find(i):
        if parent[i] != i:
            parent[i] = find(parent[i])
        return parent[i]

    def union(i, j):
        # make root of j become a child of root of i
        parent[find(j)] = find(i)

    for a, b in edges:
        union(a, b)

    unique_root = set()
    for p in parent:
        unique_root.add(find(p))

    return len(unique_root)
''',
            },
            {
                "id": "union-find_2",
                "file": "patterns/graph/union-find_2.py",
                "summary": "Class DSU",
                "code": '''class DSU:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        self.parent[self.find(i)] = self.find(j)
''',
            },
        ],
    },
    {
        "id": "graph/topo-sort",
        "category": "Graph",
        "name": "Topological Sort",
        "variants": [
            {
                "id": "topo-sort_1",
                "file": "patterns/graph/topo-sort_1.py",
                "summary": "BFS (Kahn's Algorithm)",
                "code": '''from collections import deque


def topo_sort_bfs(n, edges):
    graph = [[] for i in range(n)]
    in_degree = [0 for i in range(n)]  # [0] * n
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    order = []
    queue = deque([i for i in range(n) if in_degree[i] == 0])
    while queue:
        curr_node = queue.popleft()
        order.append(curr_node)
        for next_node in graph[curr_node]:
            in_degree[next_node] -= 1
            if in_degree[next_node] == 0:
                queue.append(next_node)

    return order if len(order) == len(graph) else []  # cycle detection
''',
            },
            {
                "id": "topo-sort_2",
                "file": "patterns/graph/topo-sort_2.py",
                "summary": "DFS 3-color cycle detection",
                "code": '''def topo_sort_dfs(n, edges):
    graph = [[] for i in range(n)]
    for u, v in edges:
        graph[u].append(v)

    has_cycle = False
    visited = [0] * n  # 0: not visited, 1: visiting, 2: visited
    results = []

    def dfs(node):
        nonlocal has_cycle
        if visited[node] == 2:
            return
        elif visited[node] == 1:
            has_cycle = True
            return

        visited[node] = 1
        for next_node in graph[node]:
            dfs(next_node)
        visited[node] = 2
        results.append(node)

    for node in range(n):
        dfs(node)

    return results[::-1] if has_cycle == False else []
''',
            },
        ],
    },
    {
        "id": "graph/dijkstra",
        "category": "Graph",
        "name": "Dijkstra Shortest Path",
        "variants": [
            {
                "id": "dijkstra_1",
                "file": "patterns/graph/dijkstra_1.py",
                "summary": "Standard Dijkstra O((V+E) log V)",
                "code": '''import heapq
import math


def dijkstra(n, graph, src):
    # Time complexity = O((V+E) log V), Space complexity = O(V+E)
    # Requires non-negative weights
    min_dist = [math.inf] * n
    min_dist[src] = 0
    heap = [(0, src)]

    while heap:
        prev_dist, node = heapq.heappop(heap)
        if min_dist[node] < prev_dist:
            continue
        min_dist[node] = prev_dist
        for next_node, dist in graph[node]:
            if min_dist[next_node] > prev_dist + dist:
                min_dist[next_node] = prev_dist + dist
                heapq.heappush(heap, (prev_dist + dist, next_node))

    return min_dist  # minimum distance from src to node = min_dist[node]
''',
            },
            {
                "id": "dijkstra_2",
                "file": "patterns/graph/dijkstra_2.py",
                "summary": "Dijkstra within k steps",
                "code": '''import heapq


def dijkstra_k_steps(graph, src, max_step):
    # Time complexity = O(k V log V + E), Space complexity = O(V+E)
    min_dist = dict()  # {(node, step): dist}
    heap = [(0, src, 0)]

    while heap:
        prev_dist, node, step = heapq.heappop(heap)
        if (node, step) in min_dist and min_dist[(node, step)] < prev_dist:
            continue

        min_dist[(node, step)] = prev_dist

        if step >= max_step:
            continue

        for next_node, dist in graph[node]:
            if (next_node, step + 1) not in min_dist or min_dist[(next_node, step + 1)] > prev_dist + dist:
                min_dist[(next_node, step + 1)] = prev_dist + dist
                heapq.heappush(heap, (prev_dist + dist, next_node, step + 1))

    return min_dist
''',
            },
        ],
    },
    {
        "id": "graph/mst",
        "category": "Graph",
        "name": "Minimum Spanning Tree (MST)",
        "variants": [
            {
                "id": "mst_1",
                "file": "patterns/graph/mst_1.py",
                "summary": "Kruskal's Algorithm (Union-Find)",
                "code": '''def mst_kruskal(n, edges):
    # Time complexity = O(E log E + alpha(V)), Space complexity = O(V + E)
    parent = [i for i in range(n)]

    def find(i):
        if parent[i] != i:
            parent[i] = find(parent[i])
        return parent[i]

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i == root_j:
            return False
        else:
            parent[root_j] = root_i
            return True

    edges.sort(key=lambda edge: edge[2])  # sort by cost

    edge_count = 0
    min_cost = 0
    for u, v, cost in edges:
        if union(u, v):
            min_cost += cost
            edge_count += 1

        if edge_count == n - 1:  # connected n nodes with n-1 edges
            break

    return min_cost if edge_count == n - 1 else -1
''',
            },
            {
                "id": "mst_2",
                "file": "patterns/graph/mst_2.py",
                "summary": "Prim's Algorithm (Heap + BFS)",
                "code": '''import heapq


def mst_prim(n, graph):
    # Time complexity = O(E log V), Space complexity = O(V + E)
    heap = [(0, 0)]  # (cost, node)
    min_cost = 0
    visited = [False] * n

    while heap:
        cost, node = heapq.heappop(heap)
        if visited[node]:
            continue

        visited[node] = True
        min_cost += cost

        for next_node, next_cost in graph[node]:
            if not visited[next_node]:
                heapq.heappush(heap, (next_cost, next_node))

    return min_cost if all(visited) else -1
''',
            },
        ],
    },
    {
        "id": "graph/bellman-ford",
        "category": "Graph",
        "name": "Bellman-Ford",
        "variants": [
            {
                "id": "bellman-ford_1",
                "file": "patterns/graph/bellman-ford_1.py",
                "summary": "Single-source shortest path with negative cycle detection",
                "code": '''import math


def bellman_ford(n, edges, src):
    # Time complexity = O(V * E), Space complexity = O(V)
    dist = [math.inf] * n
    dist[src] = 0

    for i in range(n - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            return -1  # negative cycle happens

    return dist
''',
            },
        ],
    },
    {
        "id": "graph/hierholzer",
        "category": "Graph",
        "name": "Hierholzer's Algorithm (Eulerian Path/Circuit)",
        "variants": [
            {
                "id": "hierholzer_1",
                "file": "patterns/graph/hierholzer_1.py",
                "summary": "Iterative Hierholzer O(V + E)",
                "code": '''from collections import defaultdict


def hierholzer(edges):
    # Time complexity = O(V + E), Space complexity = O(V + E)
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    out_degree = defaultdict(int)

    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1
        out_degree[u] += 1

    # find initial point
    start_node = edges[0][0]
    for node in in_degree:
        if out_degree[node] - in_degree[node] == 1:
            start_node = node
            break

    reverse_order = []
    stack = [start_node]
    while stack:
        node = stack[-1]
        if graph[node]:
            next_node = graph[node].pop()  # pop the path
            stack.append(next_node)
        else:  # reached the end for the current path
            reverse_order.append(stack.pop())

    order = reverse_order[::-1]
    return order
''',
            },
        ],
    },
    # ==================== Binary Search ====================
    {
        "id": "binary-search/standard",
        "category": "Binary Search",
        "name": "Standard Binary Search",
        "variants": [
            {
                "id": "standard_1",
                "file": "patterns/binary-search/standard_1.py",
                "summary": "Exact match [left, right]",
                "code": '''def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
''',
            },
        ],
    },
    {
        "id": "binary-search/bound",
        "category": "Binary Search",
        "name": "Lower / Upper Bound Binary Search",
        "variants": [
            {
                "id": "bound_1",
                "file": "patterns/binary-search/bound_1.py",
                "summary": "Lower Bound (bisect_left)",
                "code": '''def lower_bound(nums, target):
    left, right = 0, len(nums)  # ! boundary is different from regular BS
    while left < right:         # ! using '<', not '<='
        mid = left + (right - left) // 2
        if nums[mid] < target:  # finally nums[left] >= target
            left = mid + 1
        else:
            right = mid

    return left
''',
            },
            {
                "id": "bound_2",
                "file": "patterns/binary-search/bound_2.py",
                "summary": "Upper Bound (bisect_right)",
                "code": '''def upper_bound(nums, target):
    left, right = 0, len(nums)   # ! boundary is different from regular BS
    while left < right:          # ! using '<', not '<='
        mid = left + (right - left) // 2
        if nums[mid] <= target:  # finally nums[left] > target
            left = mid + 1
        else:
            right = mid

    return left
''',
            },
        ],
    },
    {
        "id": "binary-search/rotated-array",
        "category": "Binary Search",
        "name": "Binary Search on Rotated Array",
        "variants": [
            {
                "id": "rotated-array_1",
                "file": "patterns/binary-search/rotated-array_1.py",
                "summary": "Unique values",
                "code": '''def search_rotated_unique(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid

        # left side is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # right side is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
''',
            },
            {
                "id": "rotated-array_2",
                "file": "patterns/binary-search/rotated-array_2.py",
                "summary": "With duplicate values",
                "code": '''def search_rotated_dup(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid

        while left < mid and nums[left] == nums[mid]:
            left += 1

        if nums[left] <= nums[mid]:  # left side is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # right side is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
''',
            },
        ],
    },
    # ==================== Interval ====================
    {
        "id": "interval/merge",
        "category": "Interval",
        "name": "Merge Intervals",
        "variants": [
            {
                "id": "merge_1",
                "file": "patterns/interval/merge_1.py",
                "summary": "Sort by start and merge overlapping",
                "code": '''def merge(intervals):
    merge = []
    intervals.sort()
    for interval in intervals:
        if not merge or merge[-1][1] < interval[0]:
            merge.append(interval)
        else:
            merge[-1][1] = max(merge[-1][1], interval[1])
    return merge
''',
            },
        ],
    },
    {
        "id": "interval/max-non-overlapping",
        "category": "Interval",
        "name": "Max Non-overlapping Intervals",
        "variants": [
            {
                "id": "max-non-overlapping_1",
                "file": "patterns/interval/max-non-overlapping_1.py",
                "summary": "Greedy sort by end time",
                "code": '''def eraseOverlapIntervals(intervals):
    intervals.sort(key=lambda x: x[1])  # faster
    count = 0
    end = intervals[0][1]
    for interval in intervals[1:]:
        if end <= interval[0]:
            end = interval[1]
        else:
            count += 1
    return count
''',
            },
        ],
    },
    {
        "id": "interval/max-overlap",
        "category": "Interval",
        "name": "Number of Max Overlap Intervals",
        "variants": [
            {
                "id": "max-overlap_1",
                "file": "patterns/interval/max-overlap_1.py",
                "summary": "Line sweep O(N log N)",
                "code": '''def maxOverlapIntervals(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()

    count, max_count = 0, 0
    for _, val in events:
        count += val
        max_count = max(count, max_count)

    return max_count
''',
            },
            {
                "id": "max-overlap_2",
                "file": "patterns/interval/max-overlap_2.py",
                "summary": "Min-heap O(N log N)",
                "code": '''import heapq


def maxOverlapIntervals(intervals):
    intervals.sort()
    heap = []
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heappop(heap)
        heapq.heappush(heap, end)

    return len(heap)
''',
            },
        ],
    },
    {
        "id": "interval/min-cover",
        "category": "Interval",
        "name": "Min Intervals to Cover Range",
        "variants": [
            {
                "id": "min-cover_1",
                "file": "patterns/interval/min-cover_1.py",
                "summary": "Greedy interval covering O(N log N)",
                "code": '''def intervalCovering(intervals, time) -> int:
    intervals.sort()  # O(N log N)
    num_intervals = 0
    end = 0
    i = 0
    while end < time:
        max_end = end
        while i < len(intervals) and intervals[i][0] <= end:
            max_end = max(max_end, intervals[i][1])
            i += 1

        if max_end == end:
            return -1
        end = max_end
        num_intervals += 1

    return num_intervals
''',
            },
        ],
    },
    # ==================== Sliding Window ====================
    {
        "id": "sliding-window/variable",
        "category": "Sliding Window",
        "name": "Non-fixed Size Sliding Window",
        "variants": [
            {
                "id": "variable_1",
                "file": "patterns/sliding-window/variable_1.py",
                "summary": "Expand right, shrink left while invalid, update answer",
                "code": '''def sliding_window_variable(nums, target):
    left = 0
    total = 0
    count = 0

    for right in range(len(nums)):
        # expand
        total += nums[right]

        # shrink
        while total > target:
            total -= nums[left]
            left += 1

        # update
        count += (right + 1 - left)

    return count
''',
            },
        ],
    },
    {
        "id": "sliding-window/rolling-hash",
        "category": "Sliding Window",
        "name": "Rolling Hash (Rabin-Karp)",
        "variants": [
            {
                "id": "rolling-hash_1",
                "file": "patterns/sliding-window/rolling-hash_1.py",
                "summary": "Fixed window k polynomial rolling hash",
                "code": '''from collections import Counter


def has_unique_subarray(nums, k):
    base = 131313     # better to be a prime
    mod = 10**9 + 7   # must be a prime
    power = pow(base, k - 1, mod)

    # initialize the hash value for the first subarray
    h = 0
    for i in range(k):
        h = (h * base + nums[i]) % mod  # shift, add right

    counts = Counter()
    counts[h] = 1
    for i in range(k, len(nums)):
        h = ((h - nums[i - k] * power) * base + nums[i]) % mod  # remove left, shift, add right
        counts[h] += 1

    return any(c == 1 for c in counts.values())
''',
            },
        ],
    },
    # ==================== Binary Tree ====================
    {
        "id": "binary-tree/bfs",
        "category": "Binary Tree",
        "name": "Binary Tree BFS",
        "variants": [
            {
                "id": "bfs_1",
                "file": "patterns/binary-tree/bfs_1.py",
                "summary": "Queue traversal",
                "code": '''from collections import deque


def tree_bfs_queue(root):
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
''',
            },
            {
                "id": "bfs_2",
                "file": "patterns/binary-tree/bfs_2.py",
                "summary": "Level-order structure",
                "code": '''def tree_bfs_levels(root):
    levels = []
    level = [root]
    while level:
        levels.append(level)
        next_level = []
        for node in level:
            if node.left:
                next_level.append(node.left)
            if node.right:
                next_level.append(node.right)
        level = next_level

    return levels
''',
            },
        ],
    },
    {
        "id": "binary-tree/dfs",
        "category": "Binary Tree",
        "name": "Binary Tree DFS Traversals",
        "variants": [
            {
                "id": "dfs_1",
                "file": "patterns/binary-tree/dfs_1.py",
                "summary": "Inorder (recursive & iterative)",
                "code": '''def inorder(node):
    if not node:
        return
    inorder(node.left)
    print(node.val)
    inorder(node.right)


def inorder_iterative(node):
    if not node:
        return
    stack = []
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        print(node.val)
        node = node.right
''',
            },
            {
                "id": "dfs_2",
                "file": "patterns/binary-tree/dfs_2.py",
                "summary": "Preorder (recursive & iterative)",
                "code": '''def preorder(node):
    if not node:
        return
    print(node.val)
    preorder(node.left)
    preorder(node.right)


def preorder_iterative(node):
    if not node:
        return
    stack = [node]
    while stack:
        node = stack.pop()
        print(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
''',
            },
            {
                "id": "dfs_3",
                "file": "patterns/binary-tree/dfs_3.py",
                "summary": "Postorder (recursive & iterative)",
                "code": '''def postorder(node):
    if not node:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.val)


def postorder_iterative(node):
    if not node:
        return

    stack1 = [node]
    stack2 = []
    while stack1:
        curr = stack1.pop()
        stack2.append(curr)
        if curr.left:
            stack1.append(curr.left)
        if curr.right:
            stack1.append(curr.right)
    while stack2:
        print(stack2.pop().val)
''',
            },
        ],
    },
    {
        "id": "binary-tree/preorder-bst",
        "category": "Binary Tree",
        "name": "Preorder Constructs BST",
        "variants": [
            {
                "id": "preorder-bst_1",
                "file": "patterns/binary-tree/preorder-bst_1.py",
                "summary": "Divide & conquer with bisect_right",
                "code": '''import bisect


def build_bst_from_preorder(preorder, TreeNode):
    def dfs(preorder, left, right):
        if left == right:
            return None

        node = TreeNode(preorder[left])
        gt_idx = bisect.bisect_right(preorder, node.val, lo=left + 1, hi=right)
        node.left = dfs(preorder, left + 1, gt_idx)
        node.right = dfs(preorder, gt_idx, right)
        return node

    return dfs(preorder, 0, len(preorder))
''',
            },
        ],
    },
    {
        "id": "binary-tree/lca",
        "category": "Binary Tree",
        "name": "Lowest Common Ancestor (LCA)",
        "variants": [
            {
                "id": "lca_1",
                "file": "patterns/binary-tree/lca_1.py",
                "summary": "Standard LCA of two nodes p and q",
                "code": '''def lowestCommonAncestor(node, p, q):
    if not node or node == p or node == q:
        return node

    left = lowestCommonAncestor(node.left, p, q)
    right = lowestCommonAncestor(node.right, p, q)

    if left and right:
        return node
    return left if left else right
''',
            },
            {
                "id": "lca_2",
                "file": "patterns/binary-tree/lca_2.py",
                "summary": "LCA of deepest leaves",
                "code": '''def lca_deepest(root):
    def lcaDeepestLeaves(node):  # return (depth, node)
        if not node:
            return 0, None

        left = lcaDeepestLeaves(node.left)
        right = lcaDeepestLeaves(node.right)

        if left[0] > right[0]:
            return left[0] + 1, left[1]
        elif left[0] < right[0]:
            return right[0] + 1, right[1]
        else:
            return left[0] + 1, node

    return lcaDeepestLeaves(root)[1]
''',
            },
        ],
    },
    {
        "id": "binary-tree/path-sum",
        "category": "Binary Tree",
        "name": "Binary Tree Path Sum",
        "variants": [
            {
                "id": "path-sum_1",
                "file": "patterns/binary-tree/path-sum_1.py",
                "summary": "Root-to-leaf existence check",
                "code": '''def has_path_sum(root, target):
    def dfs(node, target):
        if not node:
            return False
        if not node.left and not node.right:
            return node.val == target

        left = dfs(node.left, target - node.val)
        right = dfs(node.right, target - node.val)
        return left or right

    return dfs(root, target)
''',
            },
            {
                "id": "path-sum_2",
                "file": "patterns/binary-tree/path-sum_2.py",
                "summary": "All root-to-leaf paths (backtracking)",
                "code": '''def all_path_sums(root, target):
    paths = []

    def dfs(node, prev_path, target):  # backtracking DFS
        if not node:
            return

        if not node.left and not node.right:
            if node.val == target:
                paths.append(prev_path + [node.val])
            return

        prev_path.append(node.val)
        dfs(node.left, prev_path, target - node.val)
        dfs(node.right, prev_path, target - node.val)
        prev_path.pop()

    dfs(root, [], target)
    return paths
''',
            },
            {
                "id": "path-sum_3",
                "file": "patterns/binary-tree/path-sum_3.py",
                "summary": "Any downward path with prefix sum",
                "code": '''from collections import defaultdict


def path_sum_prefix(root, target):
    count = 0
    prefix_sum_freq = defaultdict(int)

    def dfs(node, prev_sum, target):
        nonlocal count
        if not node:
            return
        curr_sum = prev_sum + node.val
        if curr_sum == target:
            count += 1
        count += prefix_sum_freq[curr_sum - target]
        prefix_sum_freq[curr_sum] += 1
        dfs(node.left, curr_sum, target)
        dfs(node.right, curr_sum, target)
        prefix_sum_freq[curr_sum] -= 1

    dfs(root, 0, target)
    return count
''',
            },
            {
                "id": "path-sum_4",
                "file": "patterns/binary-tree/path-sum_4.py",
                "summary": "Arbitrary Max Path Sum",
                "code": '''import math


def max_path_sum(root):
    max_sum = -math.inf

    def dfs(node) -> int:  # return max_path_sum involving node and at most one child's path
        nonlocal max_sum
        if not node:
            return 0

        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)

        max_sum = max(max_sum, node.val + left + right)
        return node.val + max(left, right)

    dfs(root)
    return max_sum
''',
            },
        ],
    },
    # ==================== Prefix Sum ====================
    {
        "id": "prefix-sum/subarray-sum",
        "category": "Prefix Sum",
        "name": "Subarray Sum to Target",
        "variants": [
            {
                "id": "subarray-sum_1",
                "file": "patterns/prefix-sum/subarray-sum_1.py",
                "summary": "Prefix sum + HashMap frequency",
                "code": '''from collections import defaultdict


def subarray_sum(nums, target):
    count = 0
    curr_sum = 0
    prefix_sum_freq = defaultdict(int)
    for num in nums:
        curr_sum += num
        if curr_sum == target:
            count += 1

        count += prefix_sum_freq[curr_sum - target]
        prefix_sum_freq[curr_sum] += 1

    return count
''',
            },
        ],
    },
    # ==================== Quick Select ====================
    {
        "id": "quick-select/partition",
        "category": "Quick Select",
        "name": "Quick Select (k-th element)",
        "variants": [
            {
                "id": "partition_1",
                "file": "patterns/quick-select/partition_1.py",
                "summary": "Two-part Lomuto partition (unique values)",
                "code": '''import random


def quick_select_two_part(nums, k):
    def swap(i, j):
        nums[i], nums[j] = nums[j], nums[i]

    def partition(left, right):
        random_idx = random.randint(left, right)
        swap(random_idx, right)  # move to rightmost

        pivot_value = nums[right]
        pivot_idx = left
        for i in range(left, right):
            if nums[i] < pivot_value:
                swap(i, pivot_idx)
                pivot_idx += 1

        swap(pivot_idx, right)
        return pivot_idx  # pivot_value = nums[pivot_idx]

    target = k - 1
    left, right = 0, len(nums) - 1
    while left <= right:
        pivot_idx = partition(left, right)
        if pivot_idx == target:
            return nums[pivot_idx]
        elif pivot_idx < target:
            left = pivot_idx + 1
        else:
            right = pivot_idx - 1
''',
            },
            {
                "id": "partition_2",
                "file": "patterns/quick-select/partition_2.py",
                "summary": "Three-part Dutch National Flag partition (duplicates)",
                "code": '''import random


def quick_select_three_part(nums, k):
    def swap(i, j):
        nums[i], nums[j] = nums[j], nums[i]

    def partition(left, right):
        random_idx = random.randint(left, right)
        swap(random_idx, right)  # move to rightmost

        pivot_value = nums[right]
        lt_idx, i, gt_idx = left, left, right
        while i <= gt_idx:
            if nums[i] < pivot_value:
                swap(i, lt_idx)
                i, lt_idx = i + 1, lt_idx + 1
            elif nums[i] > pivot_value:
                swap(i, gt_idx)
                gt_idx -= 1
            else:
                i += 1

        return lt_idx, gt_idx

    target = k - 1
    left, right = 0, len(nums) - 1
    while left <= right:
        lt_idx, gt_idx = partition(left, right)
        if lt_idx > target:
            right = lt_idx - 1
        elif gt_idx < target:
            left = gt_idx + 1
        else:
            return nums[lt_idx]
''',
            },
        ],
    },
    # ==================== Linked List ====================
    {
        "id": "linked-list/basic",
        "category": "Linked List",
        "name": "Traverse / Delete / Merge",
        "variants": [
            {
                "id": "basic_1",
                "file": "patterns/linked-list/basic_1.py",
                "summary": "Traverse and delete node with dummy head",
                "code": '''def traverse(head):
    node = head
    while node:
        node = node.next


def delete_node(head, val, ListNode):
    dummy = ListNode(0, next=head)
    node = head
    prev = dummy
    while node:
        if node.val == val:
            prev.next = node.next
            node = node.next
        else:
            prev, node = prev.next, node.next

    return dummy.next
''',
            },
            {
                "id": "basic_2",
                "file": "patterns/linked-list/basic_2.py",
                "summary": "Merge two sorted linked lists",
                "code": '''def merge(head1, head2, ListNode):
    dummy = ListNode()
    node = dummy
    while head1 and head2:
        if head1.val < head2.val:
            node.next = head1
            head1 = head1.next
        else:
            node.next = head2
            head2 = head2.next
        node = node.next

    node.next = head1 if head1 else head2
    return dummy.next
''',
            },
        ],
    },
    {
        "id": "linked-list/reverse",
        "category": "Linked List",
        "name": "Reverse Linked List",
        "variants": [
            {
                "id": "reverse_1",
                "file": "patterns/linked-list/reverse_1.py",
                "summary": "Reverse entire list",
                "code": '''def reverse(head):
    prev = None
    while head:
        next_node = head.next
        head.next = prev
        prev = head
        head = next_node
    return prev
''',
            },
            {
                "id": "reverse_2",
                "file": "patterns/linked-list/reverse_2.py",
                "summary": "Reverse sublist [m, n]",
                "code": '''def reverse_between(head, m, n, ListNode):
    dummy = ListNode(0, next=head)
    prev = dummy

    # find reversed start
    for _ in range(m - 1):
        prev = prev.next

    curr = prev.next  # curr is the start point
    for _ in range(n - m):
        next_node = curr.next
        curr.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node

    return dummy.next
''',
            },
        ],
    },
    {
        "id": "linked-list/slow-fast",
        "category": "Linked List",
        "name": "Slow & Fast Pointers / Cycle Detection",
        "variants": [
            {
                "id": "slow-fast_1",
                "file": "patterns/linked-list/slow-fast_1.py",
                "summary": "Find middle & k-th node from back",
                "code": '''def find_middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def find_k_node_from_back(head, k):
    slow = fast = head
    for _ in range(k):
        if not fast:
            return None
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    return slow
''',
            },
            {
                "id": "slow-fast_2",
                "file": "patterns/linked-list/slow-fast_2.py",
                "summary": "Hare & Tortoise cycle detection & entry point",
                "code": '''def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


def detectCycleStart(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break

    if not fast or not fast.next:  # no cycle
        return None

    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow
''',
            },
        ],
    },
    # ==================== Palindrome ====================
    {
        "id": "palindrome/standard",
        "category": "Palindrome",
        "name": "Palindrome Check / Expand / Subsequence",
        "variants": [
            {
                "id": "standard_1",
                "file": "patterns/palindrome/standard_1.py",
                "summary": "Two-pointer palindrome check",
                "code": '''def is_palindrome(s) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
''',
            },
            {
                "id": "standard_2",
                "file": "patterns/palindrome/standard_2.py",
                "summary": "Expand from center (longest palindromic substring)",
                "code": '''def longest_substring_palindrome_len(s) -> int:
    def expand_from_center(left, right):  # O(N) for one time
        while left >= 0 and right < len(s):
            if s[left] != s[right]:
                break
            left, right = left - 1, right + 1
        return left + 1, right - 1

    max_len = 0
    for i in range(len(s)):
        left_odd, right_odd = expand_from_center(i, i)
        max_len = max(max_len, right_odd - left_odd + 1)
        if i + 1 < len(s):
            left_even, right_even = expand_from_center(i, i + 1)
            max_len = max(max_len, right_even - left_even + 1)

    return max_len
''',
            },
            {
                "id": "standard_3",
                "file": "patterns/palindrome/standard_3.py",
                "summary": "Longest palindromic subsequence via LCS",
                "code": '''def longest_subsequence_palindrome_len(s) -> int:
    # LCS with O(N^2) Time and O(N) Space
    dp = [0 for i in range(len(s) + 1)]
    reversed_s = s[::-1]
    for i in range(1, len(s) + 1):
        pre_dp = dp[:]
        for j in range(1, len(s) + 1):
            if s[i - 1] == reversed_s[j - 1]:
                dp[j] = pre_dp[j - 1] + 1
            else:
                dp[j] = max(dp[j - 1], pre_dp[j])

    return dp[len(s)]
''',
            },
        ],
    },
    # ==================== Math ====================
    {
        "id": "math/prime-gcd",
        "category": "Math",
        "name": "Prime / Sieve / Factors / GCD & LCM",
        "variants": [
            {
                "id": "prime-gcd_1",
                "file": "patterns/math/prime-gcd_1.py",
                "summary": "Prime check, Sieve of Eratosthenes, prime factors",
                "code": '''from typing import List


def is_prime(n) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def sieve(n) -> List[int]:
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False]
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    return [i for i, val in enumerate(is_prime) if val]


def prime_factors(n) -> List[int]:
    factors = []
    i = 2
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 1
    if n > 1:
        factors.append(n)
    return factors
''',
            },
            {
                "id": "prime-gcd_2",
                "file": "patterns/math/prime-gcd_2.py",
                "summary": "GCD / LCM",
                "code": '''def gcd(a, b) -> int:
    return a if b == 0 else gcd(b, a % b)


def lcm(a, b) -> int:
    return a * b // gcd(a, b)
''',
            },
        ],
    },
    # ==================== Backtracking ====================
    {
        "id": "backtracking/permutation",
        "category": "Backtracking",
        "name": "Permutation",
        "variants": [
            {
                "id": "permutation_1",
                "file": "patterns/backtracking/permutation_1.py",
                "summary": "Unique elements",
                "code": '''def permute_unique(nums):
    results = []
    visited = [False] * len(nums)

    def backtrack(path):
        if len(path) == len(nums):
            results.append(path[:])
            return
        for i in range(len(nums)):
            if not visited[i]:
                visited[i] = True
                path.append(nums[i])
                backtrack(path)
                path.pop()
                visited[i] = False

    backtrack([])
    return results
''',
            },
            {
                "id": "permutation_2",
                "file": "patterns/backtracking/permutation_2.py",
                "summary": "With duplicate elements",
                "code": '''def permute_dup(nums):
    nums.sort()
    results = []
    visited = [False] * len(nums)

    def backtrack(path):
        if len(path) == len(nums):
            results.append(path[:])
            return
        for i in range(len(nums)):
            if visited[i]:
                continue
            if i > 0 and nums[i - 1] == nums[i] and not visited[i - 1]:
                continue
            visited[i] = True
            path.append(nums[i])
            backtrack(path)
            path.pop()
            visited[i] = False

    backtrack([])
    return results
''',
            },
        ],
    },
    {
        "id": "backtracking/combination",
        "category": "Backtracking",
        "name": "Combination",
        "variants": [
            {
                "id": "combination_1",
                "file": "patterns/backtracking/combination_1.py",
                "summary": "Unique 1..n choose k",
                "code": '''def combine(n, k):
    results = []

    def backtrack(start, prefix):
        if len(prefix) == k:
            results.append(prefix[:])
            return
        for i in range(start, n + 1):
            prefix.append(i)
            backtrack(i + 1, prefix)
            prefix.pop()

    backtrack(1, [])
    return results
''',
            },
            {
                "id": "combination_2",
                "file": "patterns/backtracking/combination_2.py",
                "summary": "Input has duplicates, output has no duplicates",
                "code": '''def combine_no_dup(nums, k):
    results = []
    nums.sort()

    def backtrack(start, prefix):
        if len(prefix) == k:
            results.append(prefix[:])
            return
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            prefix.append(nums[i])
            backtrack(i + 1, prefix)
            prefix.pop()

    backtrack(0, [])
    return results
''',
            },
            {
                "id": "combination_3",
                "file": "patterns/backtracking/combination_3.py",
                "summary": "Elements can be reused",
                "code": '''def combine_reuse(nums, k):
    results = []
    nums.sort()

    def backtrack(start, prefix):
        if len(prefix) == k:
            results.append(prefix[:])
            return
        for i in range(start, len(nums)):
            prefix.append(nums[i])
            backtrack(i, prefix)
            prefix.pop()

    backtrack(0, [])
    return results
''',
            },
        ],
    },
    # ==================== Monotonic Stack ====================
    {
        "id": "monotonic-stack/standard",
        "category": "Monotonic Stack",
        "name": "Monotonic Stack",
        "variants": [
            {
                "id": "standard_1",
                "file": "patterns/monotonic-stack/standard_1.py",
                "summary": "Monotonic increasing stack",
                "code": '''def monotonic_stack(nums):
    stack = []
    for num in nums:
        while stack and stack[-1] > num:
            stack.pop()
        stack.append(num)
    return stack
''',
            },
        ],
    },
    # ==================== Segment Tree ====================
    {
        "id": "segment-tree/standard",
        "category": "Segment Tree",
        "name": "Segment Tree (Range Sum & Point Update)",
        "variants": [
            {
                "id": "standard_1",
                "file": "patterns/segment-tree/standard_1.py",
                "summary": "Recursive array-backed Segment Tree",
                "code": '''class SegmentTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * (4 * self.n)
        self._build(data, 1, 0, self.n - 1)

    def _build(self, data, node, left, right):
        if left == right:
            self.tree[node] = data[left]
        else:
            mid = left + (right - left) // 2
            self._build(data, node * 2, left, mid)
            self._build(data, node * 2 + 1, mid + 1, right)
            self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]

    def query(self, left, right):
        return self._query(1, 0, self.n - 1, left, right)

    def _query(self, node, l, r, left, right):
        if right < l or left > r:
            return 0
        if left <= l and r <= right:
            return self.tree[node]

        mid = (l + r) // 2
        return (
            self._query(node * 2, l, mid, left, right)
            + self._query(node * 2 + 1, mid + 1, r, left, right)
        )

    def update(self, idx, value):
        self._update(1, 0, self.n - 1, idx, value)

    def _update(self, node, l, r, idx, value):
        if l == r:
            self.tree[node] = value
        else:
            mid = (l + r) // 2
            if idx <= mid:
                self._update(node * 2, l, mid, idx, value)
            else:
                self._update(node * 2 + 1, mid + 1, r, idx, value)
            self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]
''',
            },
        ],
    },
]


def main():
    registry = {"patterns": []}
    file_count = 0

    for pat in TEMPLATES:
        entry = {
            "id": pat["id"],
            "category": pat["category"],
            "name": pat["name"],
            "origin": "user",
            "devNote": "",
            "variants": [],
        }
        for var in pat["variants"]:
            out_path = ROOT / var["file"]
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(var["code"], encoding="utf-8")
            file_count += 1
            entry["variants"].append(
                {
                    "id": var["id"],
                    "file": var["file"],
                    "summary": var["summary"],
                    "origin": "user",
                }
            )
        registry["patterns"].append(entry)

    PATTERNS_DIR.mkdir(parents=True, exist_ok=True)
    reg_path = PATTERNS_DIR / "registry.json"
    reg_path.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Generated {len(registry['patterns'])} patterns ({file_count} template files) -> {reg_path}")


if __name__ == "__main__":
    main()
