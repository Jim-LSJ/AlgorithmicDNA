#!/usr/bin/env python3
"""Validate solution JSON files: schema, registry alignment, annotation stripping, and Python test execution."""

import argparse
import copy
import json
import math
import re
import sys
from collections import Counter, deque
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "patterns" / "registry.json"
SOLUTIONS_DIR = ROOT / "solutions"

ANNO_RE = re.compile(r"\[\[(core|new|mod)\|(.+?)\|(.+?)\|(.+?)\]\]")
VAR_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*$")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

REQUIRED_FIELDS = [
    "problemId",
    "titleSlug",
    "title",
    "difficulty",
    "leetcodeUrl",
    "patternIds",
    "variableMapping",
    "complexity",
    "summary",
    "entryPoint",
    "annotatedCode",
    "testCases",
]


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Node:
    def __init__(self, val=0, left=None, right=None, next=None, neighbors=None, random=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
        self.neighbors = neighbors if neighbors is not None else []
        self.random = random


class QuadNode:
    def __init__(self, val, isLeaf, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class NaryNode:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []


class DoublyChildNode:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child


def list_to_multilevel_list(arr: Optional[List[Any]]) -> Optional[DoublyChildNode]:
    if not arr:
        return None
    n = len(arr)

    def parse_level(start_idx: int) -> tuple:
        head = None
        prev = None
        idx = start_idx
        while idx < n and arr[idx] is not None:
            node = DoublyChildNode(arr[idx], prev, None, None)
            if prev is not None:
                prev.next = node
            else:
                head = node
            prev = node
            idx += 1
        return head, idx + 1

    root, i = parse_level(0)
    curr_level_head = root
    while i < n and curr_level_head is not None:
        parent = curr_level_head
        while i < n and arr[i] is None:
            parent = parent.next
            i += 1
        if i >= n or parent is None:
            break
        child_head, i = parse_level(i)
        parent.child = child_head
        curr_level_head = child_head
    return root


def multilevel_list_to_list(head: Optional[DoublyChildNode]) -> List[Any]:
    if not head:
        return []
    if head.prev is not None:
        raise AssertionError("Flattened multilevel list head.prev must be None")
    out: List[Any] = []
    seen = set()
    cur = head
    prev = None
    while cur is not None:
        if id(cur) in seen:
            raise AssertionError("Cycle detected in flattened multilevel list")
        if cur.prev is not prev:
            raise AssertionError(f"Broken prev pointer at node {cur.val}")
        if cur.child is not None:
            raise AssertionError(f"Node {cur.val} still has non-None child pointer")
        seen.add(id(cur))
        out.append(cur.val)
        prev = cur
        cur = cur.next
    return out


def list_to_quad_tree(arr: Optional[List[Any]]) -> Optional[QuadNode]:
    if not arr or arr[0] is None:
        return None
    root = QuadNode(arr[0][1], bool(arr[0][0]))
    queue = deque([root])
    i = 1
    while queue and i < len(arr):
        parent = queue.popleft()
        children = []
        for _ in range(4):
            if i < len(arr) and arr[i] is not None:
                child = QuadNode(arr[i][1], bool(arr[i][0]))
                queue.append(child)
                children.append(child)
            else:
                children.append(None)
            i += 1
        parent.topLeft, parent.topRight, parent.bottomLeft, parent.bottomRight = children
    return root


def quad_tree_to_list(root: Optional[QuadNode]) -> List[Any]:
    if not root:
        return []
    out: List[Any] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
        else:
            out.append([1 if node.isLeaf else 0, 1 if node.val else 0])
            queue.append(node.topLeft)
            queue.append(node.topRight)
            queue.append(node.bottomLeft)
            queue.append(node.bottomRight)
    while out and out[-1] is None:
        out.pop()
    return out


class Master:
    def __init__(self, secret: str, wordlist: List[str], allowed_guesses: int = 10):
        self._secret = secret
        self._wordset = set(wordlist)
        self.allowed_guesses = allowed_guesses
        self.calls = 0
        self.found = False

    def guess(self, word: str) -> int:
        self.calls += 1
        if word not in self._wordset:
            return -1
        matches = sum(a == b for a, b in zip(word, self._secret))
        if word == self._secret:
            self.found = True
        return matches


class Employee:
    def __init__(self, id: int, importance: int, subordinates: Optional[List[int]] = None):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates if subordinates is not None else []


def list_to_employees(arr: Optional[List[Any]]) -> List[Employee]:
    if not arr:
        return []
    return [Employee(item[0], item[1], list(item[2])) for item in arr]


def list_to_nary_tree(arr: Optional[List[Any]]) -> Optional[NaryNode]:
    if not arr or arr[0] is None:
        return None
    root = NaryNode(arr[0], [])
    queue = deque([root])
    i = 2
    while queue and i < len(arr):
        parent = queue.popleft()
        while i < len(arr) and arr[i] is not None:
            child = NaryNode(arr[i], [])
            parent.children.append(child)
            queue.append(child)
            i += 1
        i += 1
    return root


def list_to_linked(arr: Optional[List[Any]]) -> Optional[ListNode]:
    if not arr:
        return None
    dummy = ListNode(0)
    curr = dummy
    for v in arr:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_to_cyclic_linked(arr: Optional[List[Any]], pos: int = -1) -> tuple:
    if not arr:
        return None, {}
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if 0 <= pos < len(nodes):
        nodes[-1].next = nodes[pos]
    idx_by_id = {id(n): i for i, n in enumerate(nodes)}
    return nodes[0], idx_by_id


def build_intersecting_lists(arr_a: List[Any], arr_b: List[Any], skip_a: int, skip_b: int) -> tuple:
    common = list_to_linked(arr_a[skip_a:]) if skip_a < len(arr_a) else None

    def build_prefix(prefix: List[Any], tail: Optional[ListNode]) -> Optional[ListNode]:
        if not prefix:
            return tail
        head = ListNode(prefix[0])
        cur = head
        for v in prefix[1:]:
            cur.next = ListNode(v)
            cur = cur.next
        cur.next = tail
        return head

    head_a = build_prefix(arr_a[:skip_a], common)
    head_b = build_prefix(arr_b[:skip_b], common)
    return head_a, head_b, common


def linked_to_list(head: Optional[ListNode]) -> List[Any]:
    out = []
    seen = set()
    while head and id(head) not in seen:
        seen.add(id(head))
        out.append(head.val)
        head = head.next
    return out


def list_to_tree(arr: Optional[List[Any]]) -> Optional[TreeNode]:
    if not arr or arr[0] is None:
        return None
    root = TreeNode(arr[0])
    queue = deque([root])
    i = 1
    while queue and i < len(arr):
        node = queue.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Any]:
    if not root:
        return []
    # 3-color DFS cycle guard (permits valid shared-subtree DAGs like LC #894 while rejecting true cycles)
    state: Dict[int, int] = {}
    stack: List[tuple] = [(root, False)]
    while stack:
        node, expanded = stack.pop()
        if node is None:
            continue
        nid = id(node)
        if expanded:
            state[nid] = 2
            continue
        st = state.get(nid, 0)
        if st == 1:
            raise ValueError("Cycle detected in TreeNode")
        if st == 2:
            continue
        state[nid] = 1
        stack.append((node, True))
        if node.right is not None:
            stack.append((node.right, False))
        if node.left is not None:
            stack.append((node.left, False))

    out: List[Any] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def list_to_next_tree(arr: Optional[List[Any]]) -> Optional[Node]:
    if not arr or arr[0] is None:
        return None
    root = Node(arr[0])
    queue = deque([root])
    i = 1
    while queue and i < len(arr):
        node = queue.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = Node(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = Node(arr[i])
            queue.append(node.right)
        i += 1
    return root


def next_tree_to_list(root: Optional[Node]) -> List[Any]:
    if not root:
        return []
    out: List[Any] = []
    leftmost: Optional[Node] = root
    while leftmost:
        curr = leftmost
        next_leftmost = None
        while curr:
            out.append(curr.val)
            if next_leftmost is None:
                next_leftmost = curr.left or curr.right
            curr = curr.next
        out.append("#")
        leftmost = next_leftmost
    return out


def adj_list_to_graph(adj: Optional[List[List[int]]]) -> Optional[Node]:
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[v - 1] for v in nbrs]
    return nodes[0]


def graph_to_adj_list(root: Optional[Node], orig_root: Optional[Node] = None) -> List[List[int]]:
    if not root:
        return []
    orig_ids = set()
    if orig_root is not None:
        q = deque([orig_root])
        while q:
            u = q.popleft()
            if id(u) in orig_ids:
                continue
            orig_ids.add(id(u))
            for nb in u.neighbors:
                q.append(nb)
    visited: Dict[int, Node] = {}
    q = deque([root])
    while q:
        u = q.popleft()
        if u.val in visited:
            continue
        if orig_ids and id(u) in orig_ids:
            raise AssertionError(f"Node {u.val} was not deep-copied (shares identity with original)")
        visited[u.val] = u
        for nb in u.neighbors:
            if nb.val not in visited:
                q.append(nb)
    return [[nb.val for nb in visited[i].neighbors] for i in range(1, len(visited) + 1)]


def list_to_random_list(pairs: Optional[List[List[Any]]]) -> Optional[Node]:
    if not pairs:
        return None
    nodes = [Node(val) for val, _ in pairs]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    for i, (_, rand_idx) in enumerate(pairs):
        if rand_idx is not None:
            nodes[i].random = nodes[rand_idx]
    return nodes[0]


def random_list_to_list(head: Optional[Node], orig_head: Optional[Node] = None) -> List[List[Any]]:
    if not head:
        return []
    orig_ids = set()
    cur = orig_head
    while cur and id(cur) not in orig_ids:
        orig_ids.add(id(cur))
        cur = cur.next
    nodes: List[Node] = []
    idx_map: Dict[int, int] = {}
    cur = head
    while cur:
        if id(cur) in orig_ids:
            raise AssertionError("Random list node was not deep-copied (shares identity with original)")
        idx_map[id(cur)] = len(nodes)
        nodes.append(cur)
        cur = cur.next
    return [[n.val, idx_map[id(n.random)] if n.random is not None else None] for n in nodes]


class NestedInteger:
    def __init__(self, value=None):
        if isinstance(value, int):
            self._int = value
            self._list = None
        else:
            self._int = None
            self._list = [] if value is None else [
                x if isinstance(x, NestedInteger) else NestedInteger(x) for x in value
            ]

    def isInteger(self) -> bool:
        return self._int is not None

    def add(self, elem) -> None:
        if self._list is None:
            self._list = []
            self._int = None
        self._list.append(elem)

    def setInteger(self, value: int) -> None:
        self._int = value
        self._list = None

    def getInteger(self):
        return self._int

    def getList(self):
        return self._list


def to_nested_list(raw) -> List[NestedInteger]:
    return [NestedInteger(x) for x in raw]


def nested_to_raw(ni: NestedInteger):
    if ni.isInteger():
        return ni.getInteger()
    return [nested_to_raw(x) for x in ni.getList()]


class MountainArray:
    def __init__(self, arr: List[int], max_calls: int = 100):
        self._arr = list(arr)
        self._calls = 0
        self._max_calls = max_calls

    def get(self, index: int) -> int:
        self._calls += 1
        if self._calls > self._max_calls:
            raise AssertionError(
                f"Exceeded MountainArray.get() call limit ({self._calls} > {self._max_calls})"
            )
        return self._arr[index]

    def length(self) -> int:
        return len(self._arr)


class CustomFunction:
    _FUNCS = {
        1: lambda x, y: x + y,
        2: lambda x, y: x * y,
        3: lambda x, y: x * x + y,
        4: lambda x, y: x + y * y,
        5: lambda x, y: x * x + y * y,
        6: lambda x, y: (x + y) * (x + y),
        7: lambda x, y: x * x * x + y * y * y,
        8: lambda x, y: x * x * y,
        9: lambda x, y: x * y * y,
    }

    def __init__(self, function_id: int):
        if function_id not in self._FUNCS:
            raise ValueError(f"Unsupported CustomFunction id: {function_id}")
        self._fn = self._FUNCS[function_id]

    def f(self, x: int, y: int) -> int:
        if x < 1 or y < 1:
            raise ValueError(f"CustomFunction.f requires positive integers, got ({x}, {y})")
        return self._fn(x, y)


def strip_annotations(annotated_code: str) -> str:
    return ANNO_RE.sub(lambda m: m.group(2), annotated_code)


def load_registry_ids() -> set:
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    return {p["id"] for p in reg.get("patterns", [])}


def validate_file(path: Path, valid_patterns: set) -> List[str]:
    errors: List[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"Invalid JSON: {e}"]

    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing required field: {field}")
    if errors:
        return errors

    # Strict schema checks
    if not isinstance(data["variableMapping"], dict):
        errors.append("variableMapping must be a dict")
    else:
        for var_key, var_desc in data["variableMapping"].items():
            if not isinstance(var_key, str) or not VAR_KEY_RE.match(var_key):
                errors.append(
                    f"variableMapping key {var_key!r} must be a valid Python identifier or dotted attribute"
                )
            if not isinstance(var_desc, str) or not CJK_RE.search(var_desc):
                errors.append(
                    f"variableMapping value for {var_key!r} must be a Traditional Chinese string containing CJK characters"
                )
    if not isinstance(data["summary"], str):
        errors.append("summary must be a Traditional Chinese string")
    if "contest" in data and (data["contest"] is None or (isinstance(data["contest"], str) and data["contest"].strip() == "")):
        errors.append("contest key must be omitted when null or empty")

    # Check pattern IDs
    pattern_ids = data["patternIds"]
    if not isinstance(pattern_ids, list) or not pattern_ids:
        errors.append("patternIds must be a non-empty list")
    else:
        for pid in pattern_ids:
            if pid != "misc" and pid not in valid_patterns:
                errors.append(f"Unknown patternId '{pid}' not in patterns/registry.json")

    # Check templateVariant
    template_variant = data.get("templateVariant")
    if pattern_ids != ["misc"]:
        if not template_variant:
            errors.append("templateVariant is required for non-misc solutions")
        elif isinstance(template_variant, str) and not (ROOT / template_variant).exists():
            errors.append(f"templateVariant file not found: {template_variant}")
        elif isinstance(template_variant, list):
            for tv in template_variant:
                if not (ROOT / tv).exists():
                    errors.append(f"templateVariant file not found: {tv}")

    # Disallow [[core|...]] markers in all solutions
    if "[[core|" in data["annotatedCode"]:
        errors.append("Solutions must only use [[mod|...]] or [[new|...]], not [[core|...]]")

    # Enforce annotation 3rd field (English label) has no CJK and 4th field (Traditional Chinese explanation) has CJK
    for m in ANNO_RE.finditer(data["annotatedCode"]):
        kind, _, field3, field4 = m.groups()
        if CJK_RE.search(field3):
            errors.append(f"Annotation [[{kind}|...]] 3rd field must not contain CJK characters: {field3!r}")
        if not CJK_RE.search(field4):
            errors.append(f"Annotation [[{kind}|...]] 4th field must contain CJK characters: {field4!r}")

    # Strip annotations & compile/execute
    pure_code = strip_annotations(data["annotatedCode"])
    if "[[" in pure_code or "]]" in pure_code:
        # Check if leftover malformed annotation marker exists
        if re.search(r"\[\[(core|new|mod)\|", pure_code):
            errors.append("Malformed annotation marker remained after stripping")

    tcs = data.get("testCases", [])
    node_cls: Any = Node
    if any(tc.get("quadTreeOutput") or tc.get("quadTreeInputs") for tc in tcs):
        node_cls = QuadNode
    elif any(tc.get("naryTreeInputs") for tc in tcs):
        node_cls = NaryNode
    elif any(tc.get("multilevelLinkedListInputs") or tc.get("multilevelLinkedListOutput") for tc in tcs):
        node_cls = DoublyChildNode

    ns: Dict[str, Any] = {
        "ListNode": ListNode,
        "TreeNode": TreeNode,
        "Node": node_cls,
        "Employee": Employee,
        "Master": Master,
        "NestedInteger": NestedInteger,
        "MountainArray": MountainArray,
        "CustomFunction": CustomFunction,
        "list_to_linked": list_to_linked,
        "linked_to_list": linked_to_list,
        "list_to_tree": list_to_tree,
        "tree_to_list": tree_to_list,
        "list_to_next_tree": list_to_next_tree,
        "next_tree_to_list": next_tree_to_list,
    }
    try:
        exec(compile(pure_code, str(path), "exec"), ns)
    except Exception as e:
        errors.append(f"Code compile/exec failed: {e}")
        return errors

    # Resolve entry point (supports classCommands for stateful Design classes like LRUCache)
    entry_fn = None
    entry_name = data.get("entryPoint")
    is_class_commands = any(tc.get("classCommands") for tc in data.get("testCases", []))
    if is_class_commands and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_class_commands(commands, args, constructor_tree_args=None, constructor_iterator_args=None, constructor_linked_args=None):
            tree_idx = set(constructor_tree_args or [])
            iter_idx = set(constructor_iterator_args or [])
            ll_idx = set(constructor_linked_args or [])

            class _LeetCodeIterator:
                def __init__(self, nums):
                    self._nums = list(nums)
                    self._idx = 0

                def hasNext(self):
                    return self._idx < len(self._nums)

                def next(self):
                    val = self._nums[self._idx]
                    self._idx += 1
                    return val

            obj = None
            out = []
            for cmd, arg in zip(commands, args):
                if cmd == entry_name:
                    conv_arg = [
                        list_to_tree(a) if i in tree_idx else (
                            _LeetCodeIterator(a) if i in iter_idx else (
                                list_to_linked(a) if i in ll_idx else a
                            )
                        )
                        for i, a in enumerate(arg)
                    ]
                    obj = target_cls(*conv_arg)
                    out.append(None)
                else:
                    res = getattr(obj, cmd)(*arg)
                    if isinstance(res, TreeNode):
                        res = tree_to_list(res)
                    out.append(res)
            return out

        entry_fn = run_class_commands
    elif any(tc.get("codecTreeRoundTrip") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_codec_round_trip(root):
            ser = target_cls()
            deser = target_cls()
            encoded = ser.serialize(root)
            if not isinstance(encoded, str):
                raise AssertionError(f"serialize() must return str, got {type(encoded).__name__}")
            return deser.deserialize(encoded)

        entry_fn = run_codec_round_trip
    elif any(tc.get("nestedIteratorTest") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_nested_iterator(nestedList):
            it = target_cls(to_nested_list(nestedList))
            out = []
            while it.hasNext():
                out.append(it.next())
            return out

        entry_fn = run_nested_iterator
    elif any(tc.get("circlePointTest") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_circle_point_test(radius, x_center, y_center, trials=4000):
            obj = target_cls(radius, x_center, y_center)
            r2 = radius * radius
            half_r2 = r2 / 2.0
            inner = 0
            quads = [0, 0, 0, 0]
            for _ in range(trials):
                pt = obj.randPoint()
                if not isinstance(pt, (list, tuple)) or len(pt) != 2:
                    raise AssertionError(f"randPoint() must return [x, y], got {pt}")
                dx = pt[0] - x_center
                dy = pt[1] - y_center
                d2 = dx * dx + dy * dy
                if d2 > r2 + 1e-6:
                    raise AssertionError(f"Point {pt} outside circle of radius {radius} centered at ({x_center}, {y_center})")
                if d2 <= half_r2:
                    inner += 1
                q = (0 if dx >= 0 else 1) + (0 if dy >= 0 else 2)
                quads[q] += 1
            if not (0.42 <= inner / trials <= 0.58):
                raise AssertionError(f"Non-uniform radial area distribution: inner fraction {inner / trials:.4f}")
            if min(quads) < trials * 0.15:
                raise AssertionError(f"Non-uniform quadrant distribution: {quads}")
            return True

        entry_fn = run_circle_point_test
    elif any(tc.get("rectPointTest") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_rect_point_test(rects, trials=4000):
            obj = target_cls(copy.deepcopy(rects))
            weights = [(x2 - x1 + 1) * (y2 - y1 + 1) for x1, y1, x2, y2 in rects]
            total = sum(weights)
            hits = [0] * len(rects)
            for _ in range(trials):
                pt = obj.pick()
                if not isinstance(pt, (list, tuple)) or len(pt) != 2 or not isinstance(pt[0], int) or not isinstance(pt[1], int):
                    raise AssertionError(f"pick() must return [int, int], got {pt}")
                x, y = pt
                found = -1
                for idx_r, (x1, y1, x2, y2) in enumerate(rects):
                    if x1 <= x <= x2 and y1 <= y <= y2:
                        found = idx_r
                        break
                if found == -1:
                    raise AssertionError(f"Point {pt} not inside any rectangle in {rects}")
                hits[found] += 1
            for idx_r, w in enumerate(weights):
                exp_p = w / total
                obs_p = hits[idx_r] / trials
                tol = max(0.05, 5.0 * math.sqrt(max(exp_p * (1.0 - exp_p), 1e-9) / trials))
                if abs(obs_p - exp_p) > tol:
                    raise AssertionError(f"Rect #{idx_r} sampling skewed: obs={obs_p:.4f}, exp={exp_p:.4f}")
            return True

        entry_fn = run_rect_point_test
    elif any(tc.get("randomFlipTest") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_random_flip_test(m, n, flips=None, rounds=2):
            obj = target_cls(m, n)
            k = m * n if flips is None else flips
            for rnd in range(rounds):
                seen = set()
                for _ in range(k):
                    pt = obj.flip()
                    if not isinstance(pt, (list, tuple)) or len(pt) != 2 or type(pt[0]) is not int or type(pt[1]) is not int:
                        raise AssertionError(f"flip() must return [int, int], got {pt}")
                    r, c = pt
                    if not (0 <= r < m and 0 <= c < n):
                        raise AssertionError(f"flip() out of bounds ({r}, {c}) for {m}x{n}")
                    if (r, c) in seen:
                        raise AssertionError(f"Duplicate cell ({r}, {c}) returned in round {rnd}")
                    seen.add((r, c))
                if len(seen) != k:
                    raise AssertionError(f"Expected {k} unique cells, got {len(seen)}")
                obj.reset()
            return True

        entry_fn = run_random_flip_test
    elif any(tc.get("weightedPickTest") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_weighted_pick_test(w, trials=5000):
            obj = target_cls(copy.deepcopy(w))
            total = sum(w)
            hits = [0] * len(w)
            for _ in range(trials):
                idx_p = obj.pickIndex()
                if type(idx_p) is not int or not (0 <= idx_p < len(w)):
                    raise AssertionError(f"pickIndex() returned invalid index {idx_p} for len {len(w)}")
                hits[idx_p] += 1
            for i_w, weight in enumerate(w):
                exp_p = weight / total
                obs_p = hits[i_w] / trials
                tol = max(0.03, 5.0 * math.sqrt(max(exp_p * (1.0 - exp_p), 1e-9) / trials))
                if abs(obs_p - exp_p) > tol:
                    raise AssertionError(f"Index {i_w} weight skewed: obs={obs_p:.4f}, exp={exp_p:.4f}")
            return True

        entry_fn = run_weighted_pick_test
    elif any(tc.get("randomBlacklistTest") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_random_blacklist_test(n, blacklist, trials=5000):
            obj = target_cls(n, copy.deepcopy(blacklist))
            bset = set(blacklist)
            valid_count = n - len(bset)
            hits: Dict[int, int] = {}
            for _ in range(trials):
                val = obj.pick()
                if type(val) is not int or not (0 <= val < n) or val in bset:
                    raise AssertionError(f"pick() returned invalid or blacklisted value {val} for n={n}, blacklist={blacklist}")
                hits[val] = hits.get(val, 0) + 1
            if valid_count <= 50:
                exp_p = 1.0 / valid_count
                tol = max(0.03, 5.0 * math.sqrt(max(exp_p * (1.0 - exp_p), 1e-9) / trials))
                for candidate in range(n):
                    if candidate in bset:
                        continue
                    obs_p = hits.get(candidate, 0) / trials
                    if abs(obs_p - exp_p) > tol:
                        raise AssertionError(f"Value {candidate} distribution skewed: obs={obs_p:.4f}, exp={exp_p:.4f}")
            return True

        entry_fn = run_random_blacklist_test
    elif any(tc.get("codecUrlRoundTrip") for tc in data.get("testCases", [])) and entry_name and entry_name in ns and isinstance(ns[entry_name], type):
        target_cls = ns[entry_name]

        def run_codec_url_round_trip(urls):
            codec = target_cls()
            shorts = []
            short_to_long = {}
            for u in urls:
                s = codec.encode(u)
                if not isinstance(s, str) or not s:
                    raise AssertionError(f"encode() must return non-empty str, got {s!r}")
                if s in short_to_long and short_to_long[s] != u:
                    raise AssertionError(f"Short URL collision: {s!r} mapped to both {short_to_long[s]!r} and {u!r}")
                short_to_long[s] = u
                shorts.append(s)
            return [codec.decode(s) for s in shorts]

        entry_fn = run_codec_url_round_trip
    elif "Solution" in ns and isinstance(ns["Solution"], type):
        sol = ns["Solution"]()
        if entry_name and hasattr(sol, entry_name):
            entry_fn = getattr(sol, entry_name)
        else:
            methods = [m for m in dir(sol) if not m.startswith("_") and callable(getattr(sol, m))]
            if len(methods) == 1:
                entry_fn = getattr(sol, methods[0])
    elif entry_name and entry_name in ns:
        entry_fn = ns[entry_name]
    else:
        funcs = [
            v
            for k, v in ns.items()
            if callable(v)
            and k not in ("ListNode", "TreeNode", "Node", "list_to_linked", "linked_to_list", "list_to_tree", "tree_to_list", "list_to_next_tree", "next_tree_to_list")
            and getattr(v, "__module__", None) is None
        ]
        if funcs:
            entry_fn = funcs[-1]

    if entry_fn is None:
        errors.append("Could not locate callable entry point (specify 'entryPoint' or class Solution)")
        return errors

    # Execute test cases
    test_cases = data.get("testCases", [])
    if not test_cases:
        errors.append("testCases must contain at least 1 test case")
        return errors

    for idx, tc in enumerate(test_cases):
        inp = tc.get("input", {})
        expected = tc.get("expected")
        if tc.get("avoidFloodTest"):
            rains = list(inp["rains"])
            try:
                actual = entry_fn(list(rains))
            except Exception as exc:
                errors.append(f"Test case #{idx} raised {type(exc).__name__}: {exc}")
                continue
            if expected is False:
                if actual != []:
                    errors.append(f"Test case #{idx} failed: expected [] (impossible), got {actual!r}")
                continue
            if not isinstance(actual, list) or len(actual) != len(rains):
                errors.append(f"Test case #{idx} failed: expected list of length {len(rains)}, got {actual!r}")
                continue
            full_lakes = set()
            flood_err = None
            for day_i, (lake, choice) in enumerate(zip(rains, actual)):
                if lake > 0:
                    if choice != -1:
                        flood_err = f"day {day_i} rained on lake {lake} so ans[{day_i}] must be -1, got {choice!r}"
                        break
                    if lake in full_lakes:
                        flood_err = f"day {day_i} flooded lake {lake}"
                        break
                    full_lakes.add(lake)
                else:
                    if not isinstance(choice, int) or isinstance(choice, bool) or choice < 1:
                        flood_err = f"day {day_i} is dry day so ans[{day_i}] must be a positive lake id, got {choice!r}"
                        break
                    full_lakes.discard(choice)
            if flood_err:
                errors.append(f"Test case #{idx} failed: {flood_err}")
            continue
        if tc.get("clonedTreeTargetTest"):
            original_root = list_to_tree(inp["tree"])
            cloned_root = list_to_tree(inp["tree"])
            target_orig = original_root
            target_clone = cloned_root
            for step in inp.get("targetPath", ""):
                if step == "L":
                    target_orig = target_orig.left
                    target_clone = target_clone.left
                elif step == "R":
                    target_orig = target_orig.right
                    target_clone = target_clone.right
            try:
                actual = entry_fn(original_root, cloned_root, target_orig)
            except Exception as exc:
                errors.append(f"Test case #{idx} raised {type(exc).__name__}: {exc}")
                continue
            if actual is not target_clone or (actual is not None and actual.val != expected):
                got_val = actual.val if isinstance(actual, TreeNode) else actual
                errors.append(
                    f"Test case #{idx} failed: expected cloned node with val={expected!r}, got {got_val!r} (same_obj={actual is target_clone})"
                )
            continue
        linked_inputs = set(tc.get("linkedListInputs", []))
        linked_array_inputs = set(tc.get("linkedListArrayInputs", []))
        linked_output = bool(tc.get("linkedListOutput", False))
        linked_array_output = bool(tc.get("linkedListArrayOutput", False))
        tree_inputs = set(tc.get("treeInputs", []))
        tree_array_inputs = set(tc.get("treeArrayInputs", []))
        tree_output = bool(tc.get("treeOutput", False))
        tree_array_output = bool(tc.get("treeArrayOutput", False))
        nary_tree_inputs = set(tc.get("naryTreeInputs", []))
        employee_inputs = set(tc.get("employeeInputs", []))
        quad_tree_inputs = set(tc.get("quadTreeInputs", []))
        quad_tree_output = bool(tc.get("quadTreeOutput", False))
        multilevel_inputs = set(tc.get("multilevelLinkedListInputs", []))
        multilevel_output = bool(tc.get("multilevelLinkedListOutput", False))
        next_tree_inputs = set(tc.get("nextTreeInputs", []))
        next_tree_output = bool(tc.get("nextTreeOutput", False))
        graph_inputs = set(tc.get("graphInputs", []))
        graph_output = bool(tc.get("graphOutput", False))
        random_list_inputs = set(tc.get("randomListInputs", []))
        random_list_output = bool(tc.get("randomListOutput", False))
        cyclic_linked_inputs = set(tc.get("cyclicLinkedListInputs", []))
        mountain_array_inputs = set(tc.get("mountainArrayInputs", []))
        custom_function_inputs = set(tc.get("customFunctionInputs", []))
        cycle_pos = tc.get("cyclePos", -1)
        cycle_node_index_output = bool(tc.get("cycleNodeIndexOutput", False))
        intersect_cfg = tc.get("intersectLinkedLists")
        tree_node_lookup_args = set(tc.get("treeNodeLookupArgs", []))
        tree_node_val_output = bool(tc.get("treeNodeValOutput", False))
        ll_target_cfg = tc.get("linkedListTargetNode")
        unordered = bool(tc.get("unordered", False))
        in_place_arg = tc.get("inPlaceArg")

        kwargs = {}
        orig_graph = None
        orig_random_list = None
        cycle_idx_map: Dict[int, int] = {}
        expected_intersect_node = None
        ll_target_head = None
        if intersect_cfg:
            ha, hb, expected_intersect_node = build_intersecting_lists(
                intersect_cfg["listA"],
                intersect_cfg["listB"],
                intersect_cfg["skipA"],
                intersect_cfg["skipB"],
            )
            kwargs["headA"] = ha
            kwargs["headB"] = hb
        if ll_target_cfg:
            ll_target_head = list_to_linked(ll_target_cfg["list"])
            cur = ll_target_head
            target_node = None
            while cur:
                if cur.val == ll_target_cfg["targetVal"]:
                    target_node = cur
                    break
                cur = cur.next
            kwargs[ll_target_cfg.get("argName", "node")] = target_node
        for k, v in inp.items():
            if k in linked_inputs:
                kwargs[k] = list_to_linked(v)
            elif k in cyclic_linked_inputs:
                head_node, cycle_idx_map = list_to_cyclic_linked(v, cycle_pos)
                kwargs[k] = head_node
            elif k in linked_array_inputs:
                kwargs[k] = [list_to_linked(item) for item in v]
            elif k in tree_inputs:
                kwargs[k] = list_to_tree(v)
            elif k in tree_array_inputs:
                kwargs[k] = [list_to_tree(item) for item in v]
            elif k in nary_tree_inputs:
                kwargs[k] = list_to_nary_tree(v)
            elif k in employee_inputs:
                kwargs[k] = list_to_employees(v)
            elif k in quad_tree_inputs:
                kwargs[k] = list_to_quad_tree(v)
            elif k in multilevel_inputs:
                kwargs[k] = list_to_multilevel_list(v)
            elif k in next_tree_inputs:
                kwargs[k] = list_to_next_tree(v)
            elif k in graph_inputs:
                kwargs[k] = adj_list_to_graph(v)
                orig_graph = kwargs[k]
            elif k in random_list_inputs:
                kwargs[k] = list_to_random_list(v)
                orig_random_list = kwargs[k]
            elif k in mountain_array_inputs:
                kwargs[k] = MountainArray(v, int(tc.get("maxGetCalls", 100)))
            elif k in custom_function_inputs:
                kwargs[k] = CustomFunction(int(v))
            elif isinstance(v, list):
                kwargs[k] = copy.deepcopy(v)
            else:
                kwargs[k] = v

        if tree_node_lookup_args and "root" in kwargs:
            def _find_node(r, val):
                if not r:
                    return None
                if r.val == val:
                    return r
                return _find_node(r.left, val) or _find_node(r.right, val)

            for arg_name in tree_node_lookup_args:
                if arg_name in kwargs:
                    kwargs[arg_name] = _find_node(kwargs["root"], kwargs[arg_name])

        if is_class_commands and tc.get("constructorTreeArgs"):
            kwargs["constructor_tree_args"] = tc["constructorTreeArgs"]
        if is_class_commands and tc.get("constructorIteratorArgs"):
            kwargs["constructor_iterator_args"] = tc["constructorIteratorArgs"]
        if is_class_commands and tc.get("constructorLinkedListArgs"):
            kwargs["constructor_linked_args"] = tc["constructorLinkedListArgs"]

        if "badVersion" in tc:
            _bad = tc["badVersion"]
            ns["isBadVersion"] = lambda version, _b=_bad: version >= _b
        if "guessPick" in tc:
            _pick = tc["guessPick"]
            ns["guess"] = lambda num, _p=_pick: -1 if num > _p else (1 if num < _p else 0)
        rand10_cfg = tc.get("rand10Test")
        if rand10_cfg:
            import random as _random
            if "sequence" in rand10_cfg:
                _seq_it = iter(rand10_cfg["sequence"])
                ns["rand7"] = lambda _it=_seq_it: next(_it)
            else:
                _rng = _random.Random(rand10_cfg.get("seed", 42))
                ns["rand7"] = lambda _r=_rng: _r.randint(1, 7)

        guess_word_cfg = tc.get("guessWordTest")
        try:
            if guess_word_cfg:
                _master = Master(
                    guess_word_cfg["secret"],
                    inp["words"],
                    int(guess_word_cfg.get("allowedGuesses", 10)),
                )
                entry_fn(copy.deepcopy(inp["words"]), _master)
                if not _master.found:
                    raise AssertionError(
                        f"Secret {guess_word_cfg['secret']!r} not found after {_master.calls} guesses"
                    )
                if _master.calls > _master.allowed_guesses:
                    raise AssertionError(
                        f"Exceeded allowedGuesses ({_master.calls} > {_master.allowed_guesses})"
                    )
                actual = True
            elif rand10_cfg and "trials" in rand10_cfg:
                _trials = int(rand10_cfg["trials"])
                _counts = [0] * 11
                for _ in range(_trials):
                    _val = entry_fn()
                    if not isinstance(_val, int) or _val < 1 or _val > 10:
                        raise AssertionError(f"rand10() returned out-of-range value: {_val}")
                    _counts[_val] += 1
                _exp_mean = _trials / 10.0
                for _k in range(1, 11):
                    if not (0.5 * _exp_mean <= _counts[_k] <= 1.5 * _exp_mean):
                        raise AssertionError(f"rand10() distribution skewed for {_k}: {_counts[_k]} / {_trials}")
                actual = True
            else:
                actual = entry_fn(**kwargs)
            if ll_target_cfg:
                actual = linked_to_list(ll_target_head)
            elif in_place_arg:
                actual = kwargs[in_place_arg]
            if linked_output:
                actual = linked_to_list(actual)
            elif linked_array_output:
                actual = [linked_to_list(h) for h in actual]
            elif tree_output:
                actual = tree_to_list(actual)
            elif tree_node_val_output:
                actual = None if actual is None else actual.val
            elif tree_array_output:
                actual = [tree_to_list(t) for t in actual]
            elif quad_tree_output:
                actual = quad_tree_to_list(actual)
            elif multilevel_output:
                actual = multilevel_list_to_list(actual)
            elif next_tree_output:
                actual = next_tree_to_list(actual)
            elif graph_output:
                actual = graph_to_adj_list(actual, orig_graph)
            elif random_list_output:
                actual = random_list_to_list(actual, orig_random_list)
            elif cycle_node_index_output:
                actual = None if actual is None else cycle_idx_map.get(id(actual), -999)
            elif tc.get("nestedIntegerOutput"):
                actual = nested_to_raw(actual)
        except Exception as e:
            errors.append(f"Test case #{idx} raised {type(e).__name__}: {e}")
            continue

        if intersect_cfg:
            matched = actual is expected_intersect_node
        elif "expectedStepSets" in tc or "expectedStepMultisets" in tc:
            step_sets = tc.get("expectedStepSets", {})
            step_msets = tc.get("expectedStepMultisets", {})
            if not (isinstance(actual, list) and isinstance(expected, list) and len(actual) == len(expected)):
                matched = False
            else:
                matched = True
                for i in range(len(expected)):
                    si = str(i)
                    if si in step_sets:
                        if actual[i] not in step_sets[si]:
                            matched = False
                            break
                    elif si in step_msets:
                        if not (isinstance(actual[i], list) and sorted(actual[i]) == sorted(step_msets[si])):
                            matched = False
                            break
                    else:
                        if actual[i] != expected[i]:
                            matched = False
                            break
        elif "expectedAny" in tc:
            matched = actual in tc["expectedAny"]
        elif tc.get("deBruijnTest"):
            _n = int(inp["n"])
            _k = int(inp["k"])
            _expected_len = (_k ** _n) + _n - 1
            _valid_chars = {str(d) for d in range(_k)}
            matched = (
                isinstance(actual, str)
                and len(actual) == _expected_len
                and all(ch in _valid_chars for ch in actual)
                and len({actual[i : i + _n] for i in range(len(actual) - _n + 1)}) == (_k ** _n)
            )
        elif tc.get("reorganizeStringTest"):
            _src = inp["s"]
            if expected == "":
                matched = actual == ""
            else:
                matched = (
                    isinstance(actual, str)
                    and len(actual) == len(_src)
                    and sorted(actual) == sorted(_src)
                    and all(actual[i] != actual[i + 1] for i in range(len(actual) - 1))
                )
        elif tc.get("customSortStringTest"):
            _order = inp["order"]
            _src = inp["s"]
            _rank = {ch: i for i, ch in enumerate(_order)}
            if isinstance(actual, str) and sorted(actual) == sorted(_src):
                _seq = [_rank[ch] for ch in actual if ch in _rank]
                matched = all(_seq[i] <= _seq[i + 1] for i in range(len(_seq) - 1))
            else:
                matched = False
        elif tc.get("fibonacciSplitTest"):
            _num = inp["num"]
            if expected == []:
                matched = actual == []
            else:
                matched = (
                    isinstance(actual, list)
                    and len(actual) >= 3
                    and all(isinstance(x, int) and not isinstance(x, bool) and 0 <= x < (1 << 31) for x in actual)
                    and "".join(str(x) for x in actual) == _num
                    and all(actual[i] + actual[i + 1] == actual[i + 2] for i in range(len(actual) - 2))
                )
        elif tc.get("advantageShuffleTest"):
            _n1 = inp["nums1"]
            _n2 = inp["nums2"]
            matched = (
                isinstance(actual, list)
                and len(actual) == len(_n1)
                and all(type(x) is int for x in actual)
                and sorted(actual) == sorted(_n1)
                and sum(1 for a, b in zip(actual, _n2) if a > b) == expected
            )
        elif tc.get("sortParityTest"):
            _src = inp["nums"]
            matched = (
                isinstance(actual, list)
                and len(actual) == len(_src)
                and all(type(x) is int for x in actual)
                and sorted(actual) == sorted(_src)
                and all((actual[i] % 2) <= (actual[i + 1] % 2) for i in range(len(actual) - 1))
            )
        elif tc.get("sortParity2Test"):
            _src = inp["nums"]
            matched = (
                isinstance(actual, list)
                and len(actual) == len(_src)
                and all(type(x) is int for x in actual)
                and sorted(actual) == sorted(_src)
                and all(actual[i] % 2 == i % 2 for i in range(len(actual)))
            )
        elif tc.get("beautifulArrayTest"):
            _n = inp["n"]
            if (
                isinstance(actual, list)
                and len(actual) == _n
                and all(type(x) is int for x in actual)
                and sorted(actual) == list(range(1, _n + 1))
            ):
                _pos = {v: i for i, v in enumerate(actual)}
                matched = True
                for i in range(_n):
                    for j in range(i + 2, _n):
                        s = actual[i] + actual[j]
                        if s % 2 == 0:
                            mid = s // 2
                            if mid in _pos and i < _pos[mid] < j:
                                matched = False
                                break
                    if not matched:
                        break
            else:
                matched = False
        elif tc.get("stampingSequenceTest"):
            _stamp = inp["stamp"]
            _target = inp["target"]
            _m, _n = len(_stamp), len(_target)
            if expected == []:
                matched = actual == []
            else:
                if (
                    isinstance(actual, list)
                    and 0 < len(actual) <= 10 * _n
                    and all(type(idx_s) is int and 0 <= idx_s <= _n - _m for idx_s in actual)
                ):
                    _buf = ["?"] * _n
                    for idx_s in actual:
                        _buf[idx_s : idx_s + _m] = list(_stamp)
                    matched = "".join(_buf) == _target
                else:
                    matched = False
        elif tc.get("diStringMatchTest"):
            _s = inp["s"]
            _n = len(_s)
            matched = (
                isinstance(actual, list)
                and len(actual) == _n + 1
                and all(type(x) is int for x in actual)
                and sorted(actual) == list(range(_n + 1))
                and all(
                    (actual[i] < actual[i + 1] if _s[i] == "I" else actual[i] > actual[i + 1])
                    for i in range(_n)
                )
            )
        elif tc.get("shortestSuperstringTest"):
            _words = inp["words"]
            matched = (
                isinstance(actual, str)
                and len(actual) == expected
                and all(w in actual for w in _words)
            )
        elif tc.get("pancakeSortTest"):
            _arr = list(inp["arr"])
            _n = len(_arr)
            if (
                isinstance(actual, list)
                and len(actual) <= 10 * _n
                and all(type(k) is int and 1 <= k <= _n for k in actual)
            ):
                _cur = list(_arr)
                for k in actual:
                    _cur[:k] = reversed(_cur[:k])
                matched = _cur == sorted(_arr)
            else:
                matched = False
        elif tc.get("strWithout3a3bTest"):
            _a, _b = inp["a"], inp["b"]
            matched = (
                isinstance(actual, str)
                and len(actual) == _a + _b
                and actual.count("a") == _a
                and actual.count("b") == _b
                and "aaa" not in actual
                and "bbb" not in actual
            )
        elif tc.get("matrixDistOrderTest"):
            _rows, _cols = inp["rows"], inp["cols"]
            _rc, _cc = inp["rCenter"], inp["cCenter"]
            if (
                isinstance(actual, list)
                and len(actual) == _rows * _cols
                and all(
                    isinstance(cell, list)
                    and len(cell) == 2
                    and type(cell[0]) is int
                    and type(cell[1]) is int
                    and 0 <= cell[0] < _rows
                    and 0 <= cell[1] < _cols
                    for cell in actual
                )
                and len({(cell[0], cell[1]) for cell in actual}) == _rows * _cols
            ):
                _dists = [abs(r - _rc) + abs(c - _cc) for r, c in actual]
                matched = all(_dists[i] <= _dists[i + 1] for i in range(len(_dists) - 1))
            else:
                matched = False
        elif tc.get("gardenNoAdjTest"):
            _n = inp["n"]
            _paths = inp["paths"]
            matched = (
                isinstance(actual, list)
                and len(actual) == _n
                and all(type(c) is int and 1 <= c <= 4 for c in actual)
                and all(actual[u - 1] != actual[v - 1] for u, v in _paths)
            )
        elif tc.get("longestDupSubstringTest"):
            _s = inp["s"]
            if expected == 0:
                matched = actual == ""
            elif isinstance(actual, str) and len(actual) == expected:
                _first = _s.find(actual)
                matched = _first != -1 and _s.find(actual, _first + 1) != -1
            else:
                matched = False
        elif tc.get("distantBarcodesTest"):
            _src = inp["barcodes"]
            matched = (
                isinstance(actual, list)
                and len(actual) == len(_src)
                and all(type(x) is int for x in actual)
                and sorted(actual) == sorted(_src)
                and all(actual[i] != actual[i + 1] for i in range(len(actual) - 1))
            )
        elif tc.get("shortestCommonSupersequenceTest"):
            _s1, _s2 = inp["str1"], inp["str2"]
            def _is_subseq(sub: str, full: str) -> bool:
                it = iter(full)
                return all(ch in it for ch in sub)
            matched = (
                isinstance(actual, str)
                and len(actual) == expected
                and _is_subseq(_s1, actual)
                and _is_subseq(_s2, actual)
            )
        elif tc.get("maxDepthAfterSplitTest"):
            _seq = inp["seq"]
            if (
                isinstance(actual, list)
                and len(actual) == len(_seq)
                and all(type(x) is int and x in (0, 1) for x in actual)
            ):
                _bal = [0, 0]
                _max_d = [0, 0]
                _ok = True
                for _ch, _g in zip(_seq, actual):
                    _bal[_g] += 1 if _ch == "(" else -1
                    if _bal[_g] < 0:
                        _ok = False
                        break
                    if _bal[_g] > _max_d[_g]:
                        _max_d[_g] = _bal[_g]
                matched = _ok and _bal[0] == 0 and _bal[1] == 0 and max(_max_d) == expected
            else:
                matched = False
        elif tc.get("smallestSufficientTeamTest"):
            _req = set(inp["req_skills"])
            _people = inp["people"]
            matched = (
                isinstance(actual, list)
                and len(actual) == expected
                and all(type(i) is int and 0 <= i < len(_people) for i in actual)
                and len(set(actual)) == len(actual)
                and {s for i in actual for s in _people[i]} >= _req
            )
        elif tc.get("alphabetBoardPathTest"):
            _target = inp["target"]
            _board = ["abcde", "fghij", "klmno", "pqrst", "uvwxy", "z"]
            if isinstance(actual, str) and len(actual) == expected:
                _r, _c = 0, 0
                _out = []
                _ok = True
                for _mv in actual:
                    if _mv == "U":
                        _r -= 1
                    elif _mv == "D":
                        _r += 1
                    elif _mv == "L":
                        _c -= 1
                    elif _mv == "R":
                        _c += 1
                    elif _mv == "!":
                        _out.append(_board[_r][_c])
                        continue
                    else:
                        _ok = False
                        break
                    if not (0 <= _r < len(_board) and 0 <= _c < len(_board[_r])):
                        _ok = False
                        break
                matched = _ok and "".join(_out) == _target
            else:
                matched = False
        elif tc.get("removeZeroSumSublistsTest"):
            _head = inp["head"]
            if isinstance(actual, list) and all(type(x) is int for x in actual):
                _p = [0]
                for _v in _head:
                    _p.append(_p[-1] + _v)
                _q = [0]
                for _v in actual:
                    _q.append(_q[-1] + _v)
                if len(set(_q)) == len(_q) and _p[-1] == _q[-1]:
                    _pos = 0
                    _ok = True
                    for _t, _v in enumerate(actual):
                        while _pos < len(_head) and not (_p[_pos] == _q[_t] and _head[_pos] == _v):
                            _pos += 1
                        if _pos >= len(_head):
                            _ok = False
                            break
                        _pos += 1
                    matched = _ok
                else:
                    matched = False
            else:
                matched = False
        elif tc.get("criticalConnectionsTest"):
            if (
                isinstance(actual, list)
                and all(
                    isinstance(e, list) and len(e) == 2 and type(e[0]) is int and type(e[1]) is int
                    for e in actual
                )
            ):
                _act_edges = sorted((min(u, v), max(u, v)) for u, v in actual)
                _exp_edges = sorted((min(u, v), max(u, v)) for u, v in expected)
                matched = len(_act_edges) == len(set(_act_edges)) and _act_edges == _exp_edges
            else:
                matched = False
        elif tc.get("sortItemsTest"):
            _n = inp["n"]
            _group = inp["group"]
            _before = inp["beforeItems"]
            if expected == []:
                matched = actual == []
            elif (
                isinstance(actual, list)
                and len(actual) == _n
                and all(type(x) is int for x in actual)
                and sorted(actual) == list(range(_n))
            ):
                _pos = {item: idx_p for idx_p, item in enumerate(actual)}
                _deps_ok = all(
                    _pos[u] < _pos[v]
                    for v, preds in enumerate(_before)
                    for u in preds
                )
                _seen_groups = set()
                _prev_g = None
                _contig_ok = True
                for item in actual:
                    _g = _group[item]
                    if _g != -1 and _g != _prev_g:
                        if _g in _seen_groups:
                            _contig_ok = False
                            break
                        _seen_groups.add(_g)
                    _prev_g = _g
                matched = _deps_ok and _contig_ok
            else:
                matched = False
        elif tc.get("circularPermutationTest"):
            _n = inp["n"]
            _start = inp["start"]
            _size = 1 << _n
            if (
                isinstance(actual, list)
                and len(actual) == _size
                and all(type(x) is int for x in actual)
                and actual[0] == _start
                and sorted(actual) == list(range(_size))
            ):
                matched = all(
                    bin(actual[i] ^ actual[(i + 1) % _size]).count("1") == 1
                    for i in range(_size)
                )
            else:
                matched = False
        elif tc.get("minRemoveValidParensTest"):
            _s = inp["s"]
            if isinstance(actual, str) and len(actual) == len(expected):
                # Check actual is a valid parentheses string and a subsequence of s
                _bal = 0
                _valid_parens = True
                for _ch in actual:
                    if _ch == "(":
                        _bal += 1
                    elif _ch == ")":
                        _bal -= 1
                        if _bal < 0:
                            _valid_parens = False
                            break
                _valid_parens = _valid_parens and (_bal == 0)
                _it = iter(_s)
                _is_subseq = all(_ch in _it for _ch in actual)
                matched = _valid_parens and _is_subseq
            else:
                matched = False
        elif tc.get("reconstructMatrixTest"):
            _upper = inp["upper"]
            _lower = inp["lower"]
            _colsum = inp["colsum"]
            if expected == []:
                matched = actual == []
            elif (
                isinstance(actual, list)
                and len(actual) == 2
                and all(
                    isinstance(_row, list)
                    and len(_row) == len(_colsum)
                    and all(type(_v) is int and _v in (0, 1) for _v in _row)
                    for _row in actual
                )
            ):
                matched = (
                    sum(actual[0]) == _upper
                    and sum(actual[1]) == _lower
                    and all(actual[0][_j] + actual[1][_j] == _colsum[_j] for _j in range(len(_colsum)))
                )
            else:
                matched = False
        elif tc.get("groupPeopleTest"):
            _gs = inp["groupSizes"]
            _n = len(_gs)
            if (
                isinstance(actual, list)
                and all(
                    isinstance(_grp, list)
                    and len(_grp) > 0
                    and all(type(_p) is int and 0 <= _p < _n and _gs[_p] == len(_grp) for _p in _grp)
                    for _grp in actual
                )
            ):
                _flat = [_p for _grp in actual for _p in _grp]
                matched = len(_flat) == _n and sorted(_flat) == list(range(_n))
            else:
                matched = False
        elif tc.get("sumZeroTest"):
            _n = inp["n"]
            matched = (
                isinstance(actual, list)
                and len(actual) == _n
                and all(type(_v) is int for _v in actual)
                and len(set(actual)) == _n
                and sum(actual) == 0
            )
        elif tc.get("noZeroIntegersTest"):
            _n = inp["n"]
            matched = (
                isinstance(actual, list)
                and len(actual) == 2
                and all(type(_v) is int and _v > 0 and "0" not in str(_v) for _v in actual)
                and sum(actual) == _n
            )
        elif tc.get("oddCountStringTest"):
            _n = inp["n"]
            matched = (
                isinstance(actual, str)
                and len(actual) == _n
                and all("a" <= _ch <= "z" for _ch in actual)
                and all(_cnt % 2 == 1 for _cnt in Counter(actual).values())
            )
        elif tc.get("balancedBstOutput"):
            _vals: List[int] = []
            _balanced = [True]

            def _check_bst(_node: Optional[TreeNode]) -> int:
                if _node is None:
                    return 0
                _lh = _check_bst(_node.left)
                _vals.append(_node.val)
                _rh = _check_bst(_node.right)
                if abs(_lh - _rh) > 1:
                    _balanced[0] = False
                return max(_lh, _rh) + 1

            if actual is None or isinstance(actual, TreeNode):
                _check_bst(actual)
                matched = (
                    _balanced[0]
                    and _vals == expected
                    and all(_vals[_i] < _vals[_i + 1] for _i in range(len(_vals) - 1))
                )
            else:
                matched = False
        elif tc.get("happyStringTest"):
            _cnt = Counter(actual) if isinstance(actual, str) else None
            matched = (
                isinstance(actual, str)
                and len(actual) == len(expected)
                and all(_ch in ("a", "b", "c") for _ch in actual)
                and "aaa" not in actual
                and "bbb" not in actual
                and "ccc" not in actual
                and _cnt["a"] <= inp["a"]
                and _cnt["b"] <= inp["b"]
                and _cnt["c"] <= inp["c"]
            )
        elif tc.get("reformatAlternatingTest"):
            if expected == "":
                matched = actual == ""
            else:
                matched = (
                    isinstance(actual, str)
                    and Counter(actual) == Counter(inp["s"])
                    and all(actual[_i].isdigit() != actual[_i + 1].isdigit() for _i in range(len(actual) - 1))
                )
        elif unordered and isinstance(actual, list) and isinstance(expected, list):
            try:
                matched = sorted(actual) == sorted(expected)
            except TypeError:
                matched = sorted(actual, key=lambda x: json.dumps(x, sort_keys=True)) == sorted(expected, key=lambda x: json.dumps(x, sort_keys=True))
        elif (isinstance(actual, float) and isinstance(expected, (int, float))) or (
            isinstance(actual, int) and not isinstance(actual, bool) and isinstance(expected, float)
        ):
            matched = math.isclose(actual, expected, rel_tol=1e-5, abs_tol=1e-5)
        elif (
            isinstance(actual, list)
            and isinstance(expected, list)
            and len(actual) == len(expected)
            and any(isinstance(x, float) for x in actual + expected)
            and all(isinstance(a, (int, float)) and isinstance(b, (int, float)) for a, b in zip(actual, expected))
        ):
            matched = all(math.isclose(a, b, rel_tol=1e-5, abs_tol=1e-5) for a, b in zip(actual, expected))
        else:
            matched = actual == expected
        if not matched:
            errors.append(f"Test case #{idx} failed: expected={expected!r}, got={actual!r}")

    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate solution JSON files.")
    parser.add_argument("files", nargs="*", help="Solution JSON file paths")
    parser.add_argument("--all", action="store_true", help="Validate all solutions under solutions/")
    args = parser.parse_args()

    valid_patterns = load_registry_ids()
    targets: List[Path] = []
    if args.all:
        targets = sorted(SOLUTIONS_DIR.rglob("*.json")) if SOLUTIONS_DIR.exists() else []
    else:
        targets = [Path(f) for f in args.files]

    if not targets:
        print("No solution files to validate.")
        return

    failed = 0
    for p in targets:
        errs = validate_file(p, valid_patterns)
        if errs:
            failed += 1
            print(f"[FAIL] {p}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"[PASS] {p}")

    if failed:
        sys.exit(1)
    print(f"All {len(targets)} solution(s) passed validation.")


if __name__ == "__main__":
    main()
