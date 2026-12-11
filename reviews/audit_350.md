# AlgorithmicDNA 350 題里程碑品質審查報告（LC #1–#447，聚焦 #383–#447）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `350` 題、共 `351` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 448`；`skipped` 共 `97` 題，其中 `#388–#447` 新增 `10` 題跳題且全數為 `paid_only`；全庫累計 `80` 題 `paid_only`、`13` 題 `Database`、`4` 題 `Shell`；`failed = {}`）
- **區間界定說明**：`#383–#387` 為 300 題里程碑末段（`5` 題），第 301–350 題實作批次對應 **`#388–#447`**（`50` 題，含 `22` 題非 `misc` 與 `28` 題 `misc`）；兩者合併之 `#383–#447` 視窗共 `55` 題（`23` 題非 `misc`、`32` 題 `misc`）。
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`104` 個 Variant（`66` 個 `user`、`38` 個 `auto_added`）；本階段新增 `1` 個 `auto_added` Pattern（`bit/tricks` 含 [tricks_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/bit/tricks_1.py) 與 [tricks_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/bit/tricks_2.py)）以及 `2` 支 `auto_added` 變體（[knapsack_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_2.py) 與 [dfs_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_3.py)），共 `4` 支新模板 `.py` 檔案。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`351/351` 全數 `[PASS]`；`devPreview` 同步率 `100%`（`351/351`）；非 `misc`（`234` 份）之 `[[core|` 數量維持 `0`；**`#388–#447` 批次達成 `0` 筆 `misc` 誤用 `[[core|`、`0` 筆非識別字 `variableMapping`、`0` 筆 `"contest"` 欄位、`100%` 中英標註語系分離**；全庫嚴格維持唯讀審查，未改動 `patterns/`、`solutions/`、`scripts/` 或 `progress.json`。

> [!NOTE]
> **`audit_300.md` 追蹤摘要**：
> - **已落地項目**：
>   1. **驗證器新型 `Node` 介面擴充到位**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已新增 `QuadNode`＋`quad_tree_to_list`（[L59-L67](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L59-L67)、[L140-L157](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L140-L157)，用於 `#427`）、`NaryNode`＋`list_to_nary_tree`（[L69-L73](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L69-L73)、[L160-L175](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L160-L175)，用於 `#429`）、`DoublyChildNode`＋`list_to_multilevel_list`／`multilevel_list_to_list`（[L75-L138](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L75-L138)，含 `prev` 指標、環檢測與 `child is None` 嚴格檢查，用於 `#430`），並於執行環境依測資旗標動態綁定 `ns["Node"]`（[L474-L480](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L474-L480)），零衝突相容既有 `#116, #117, #133, #138`。
>   2. **三大 P1 模板缺口全數補齊並立即實戰活化**：已新增 [knapsack_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_2.py)（`#416`）、[dfs_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_3.py)（`#417`，成功避開 `dfs_2.py` 無 `visited` 於等高格遞迴風險）與 `bit/tricks`（`#389, #401`）。
>   3. **既有零使用模板集中活化（`5` 支）**：首度啟用 `graph/dijkstra_1.py`（`#407`）、`interval/max-non-overlapping_1.py`（`#435`，`0.00` 密度）、`binary-tree/path-sum_3.py`（`#437`，`0.00` 密度）、`binary-tree/bfs_1.py`（`#429`）與 `graph/dfs_1.py`（`#399`），零使用變體數由 `24` 支降至 `19` 支。
>   4. **`#388–#447` 新解題品質全面修正上期退步**：`misc` 誤用 `[[core|` 由 `11/26` 歸零至 `0/28`；非識別字 `variableMapping` 由 `4` 題歸零至 `0/50`；`variableMapping` 與標註雙語欄位 100% 合規。
> - **未落地項目（累積與結構性待辦）**：
>   1. **驗證器靜態防護連續四個里程碑未寫入程式**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L20-L33) 的 `REQUIRED_FIELDS` 仍僅含 12 欄，尚未強制檢查 `"contest"` 禁令、`devPreview` 同步、`misc` 禁絕 `[[core|`、單一識別字 `variableMapping` 鍵名或括號截斷；[L582](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L582) 仍未排除 `NestedInteger`/`to_nested_list`/`nested_to_raw` 且未於測資間重置動態注入的 `isBadVersion`/`guess`。
>   2. **歷史搬遷、輔助變體與周邊資產未同步**：`#136, #191, #201, #231, #260, #268, #342` 共 `7` 題仍留於 `solutions/misc/` 而未遷入 `bit/tricks`；`dp/knapsack_3.py`（計數／排列型）、`heap/k-way-merge_2.py`、`fenwick-tree/standard` 與 `dp/tree` 尚未新增；[Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `*(TODO)*`、`public/patterns/` 缺圖（`bit.png`, `monotonic-queue.png`）與前端分類尚未同步。
>   3. **Registry 轉正與 P2 舊債清倉延宕**：`auto_added` 已達 `24` 個 Pattern／`38` 個 Variant 未轉正；`#1–#387`（含 `#383, #384, #386, #387` 的 `[[core|` 與 `#349–#381` 等 `audit_300.md` 所列舊債）尚未批次清理。

---

## 1. 新增與既有 `auto_added` 模板／變體與活化審查

### 1.1 LC #388–#447 新增 4 支模板與既有零使用模板活化

本階段精準補齊三個高價值實戰缺口，並同步活化 `5` 支長期零使用的既有模板變體：

| 模板／變體 | 來源狀態 | 本階段覆蓋題號（密度） | 與 `Code Interview Cheetsheet.md` 對齊與結構審查結論 |
| :--- | :---: | :--- | :--- |
| `dp/knapsack` → [knapsack_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_2.py) | `auto_added`（**新增**） | [#416](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/416.json)（`0.33`, 4/12） | **設計極佳、與 `knapsack_1.py` 高度對稱**：函式 `zero_one_knapsack_subset_sum(items: list[int], target: int) -> bool` 完全延續 [knapsack_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_1.py) 的參數與迴圈變數命名（`items, target, dp, item, x`），僅將狀態改為布林、內層改為反向迴圈 `range(target, item - 1, -1)`；`#416` 核心 6 行零改動直接對齊。註：[Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L225-L227) 的 `### Knapsack` 仍為 `*(TODO)*`，且前端參考檔 [knapsack-01.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/knapsack-01.ts) 採用 `weights, values, W, w`，建議日後以 `patterns/dp/knapsack_1.py`／`knapsack_2.py` 風格回填 Cheetsheet。 |
| `graph/dfs` → [dfs_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_3.py) | `auto_added`（**新增**） | [#417](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/417.json)（`0.38`, 8/21） | **補齊久缺的 2D 網格 Flood-Fill**：`grid_dfs_flood_fill(grid, starts)` 採用與 [dfs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_2.py) 及 [grid_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/backtracking/grid_1.py) 完全一致的命名（`grid, rows, cols, directions, visited, r, c, dr, dc, nr, nc`），並以 `visited: set[tuple[int, int]]` 成功化解 `#417` 等高格子雙向連通環。微瑕：(1) [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1133) 中 `graph/dfs` 的 `devNote` 仍僅提及 `dfs_1` 與 `dfs_2`，未補入 `dfs_3`；(2) Cheetsheet 的 `### Depth First Search (DFS)`（[L287-L289](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L287-L289)）仍為 `*(TODO)*`。 |
| `bit/tricks` → [tricks_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/bit/tricks_1.py)、[tricks_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/bit/tricks_2.py) | `auto_added`（**新增 Pattern**） | [#389](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks/389.json)（`0.625`, 5/8）、[#401](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks/401.json)（`0.43`, 6/14） | **結構精煉、跨題潛力大**：依 `audit_300.md` 建議落地 `xor_single`／`lowbit`（`tricks_1`）與 Brian Kernighan `count_set_bits`／`is_power_of_two`（`tricks_2`）。`#389` 因字串需 `ord(ch)`/`chr(res)` 轉換使短碼密度偏高（5/8）；`#401` 完整複用 `count_set_bits`。須留意：`Code Interview Cheetsheet.md` 尚無 `Bit Manipulation` 章節、`public/patterns/` 缺 `bit.png`、且前端 [HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx#L75-L95) 未映射 `"Bit Manipulation"` 分類。 |
| `graph/dfs` → [dfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_1.py) | `auto_added`（**首度活化**） | [#399](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/399.json)（`0.30`, 8/27） | **活化成功**：將無權鄰接表遞迴走訪擴展為帶權有向比值圖，僅 8 處標註即完成建圖、防環與找不到路徑之 `-1.0` 回退，與原模板 `graph, dfs, node, visited, neighbor` 完全呼應。 |
| `graph/dijkstra` → [dijkstra_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dijkstra_1.py) | `user`（**首度活化**） | [#407](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/407.json)（`0.30`, 7/23） | **高階 Hard 活化典範**：完全依 `audit_300.md` 建議將外圍邊界多源最小堆套用於 2D 接雨水，將累加距離改寫為極小極大瓶頸高度 `max(level, heightMap[nr][nc])`，僅 7 處標註（`0.30`），與 Cheetsheet Dijkstra 區段高度一致。 |
| `interval/max-non-overlapping` → [max-non-overlapping_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/interval/max-non-overlapping_1.py) | `user`（**首度活化**） | [#435](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-non-overlapping/435.json)（`0.00`, 0/11） | **完美 1-to-1 吻合**：與 Cheetsheet 原型題目完全一致，`0` 筆 `[MOD/NEW]` 標註、`variableMapping` 完整保留 `intervals, count, end, interval`；待 `#452` 即可直接連續複用。 |
| `binary-tree/path-sum` → [path-sum_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/path-sum_3.py) | `user`（**首度活化**） | [#437](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/path-sum/437.json)（`0.00`, 0/20） | **完美 1-to-1 吻合**：完整沿用 Cheetsheet `dfs(node, prev_sum, target)` 前綴和＋雜湊表回溯骨架，`0` 筆標註且 `variableMapping` 100% 覆蓋原模板符號。 |
| `binary-tree/bfs` → [bfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/bfs_1.py) | `user`（**首度活化**） | [#429](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/bfs/429.json)（`0.56`, 9/16） | **成功活化但可再輕量化**：過去層序題（`#102, #103, #107`）皆用 `bfs_2.py`（`level = [root]` 雙列表法），`#429` 改以 `bfs_1.py`（`deque`＋`len(queue)` 快照）首次活化佇列變體；唯改寫密度偏高（`0.56`），若純求最低改寫密度，`bfs_2.py` 僅需約 4 處改寫。 |

### 1.2 全庫既有 `auto_added` 項目盤點（`24` Pattern、`38` Variant）與零使用模板統計

全庫 `auto_added` 已累積 **`24` 個 Pattern（含 `35` 個 Variant）及 `3` 個掛在 `user` Pattern 下的獨立 Variant，合計 `38` 個 `auto_added` Variant**。本階段新增的既有模板實戰複用包含：`sliding-window/variable_2`（`#395, #424, #438`）、`two-pointers/same-direction_1`（`#392, #443`）、`stack/matching_1`（`#394`）、`monotonic-stack/standard_1`（`#402`）、`trie/standard_1`（`#421`）、`binary-search/solution-space_1`（`#410`）與 `solution-space_2`（`#441`）。就緒度分級如下：

| 就緒分級 | 項目清單（Pattern／Variant） | 全庫覆蓋現況 | 處置建議 |
| :--- | :--- | :--- | :--- |
| **立即可批次轉正 (`user`)**<br>（`21` Pattern ＋ `3` 獨立 Variant） | `two-pointers/converging` (`_1, _2`, 9題)、`stack/matching` (`_1`, 8題)、`heap/k-way-merge` (`_1`, 3題)、`two-pointers/same-direction` (`_1`, 7題)、`backtracking/constraint` (`_1`, 3題)、`array/cyclic-sort` (`_1`, 1題)、`math/fast-pow` (`_1`, 2題)、`dp/kadane` (`_1`, 2題)、`dp/grid` (`_1`, 8題)、`backtracking/grid` (`_1`, 2題)、`binary-tree/construct` (`_1, _2`, 4題)、`dp/state-machine` (`_1, _2`, 6題)、`design/lru-cache` (`_1`, 1題)、`trie/standard` (`_1`, 4題)、`dp/digit` (`_1`, 1題)、`monotonic-queue/standard` (`_1`, 1題)、`dp/knapsack` (`_1, _2`, 4題)、`heap/two-heaps` (`_1`, 1題)、`prefix-sum/range-sum` (`_1, _2`, 2題)、**`graph/dfs` (`_1, _2, _3`, 3題)**、**`bit/tricks` (`_1, _2`, 2題)**；獨立 Variant `variable_2` (5題)、`variable_3` (2題)、`standard_2` (0題) | `graph/dfs` 於本階段補齊 `dfs_3` 並完成 `dfs_1..3` 全面活化（`#329, #399, #417`）；`bit/tricks` 亦已雙變體雙題落地，且待回補 `7` 題歷史位元題；僅 `monotonic-stack/standard_2` 仍待 `#84/#85` 改指。 | **全數批次轉正為 `origin: "user"`**（併同更新 `graph/dfs` `devNote`、補指 `#84/#85` 至 `standard_2`，以及補齊前端 `HomeClient.tsx` / `public/patterns/` 對 `Bit Manipulation` 與 `Monotonic Queue` 之映射）。 |
| **微調名稱／說明後轉正**<br>（`3` Pattern） | `dp/linear` (`_1, _2`, 5題)、`hashmap/lookup` (`_1, _2`, 9題)、`dp/interval` (`_1, _2`, 6題) | 三者皆經多輪實戰驗證，僅 `registry.json` 標題／描述過窄。 | `dp/linear` 改名 `"1D Linear DP"`；`hashmap/lookup` 改名 `"HashMap Lookup & Grouping"`；`dp/interval` 明確區分 `interval_1`（雙字串切割）與 `interval_2`（通用 `[left, right]` 區間）後轉正。 |

**剩餘零引用統計（持續收斂）**：
- **零引用 Pattern（`7` 個，較上期 `9` 個減少 `2` 個）**：`dp/number-of-lis`、`dp/bitmask`、`graph/union-find`、`graph/mst`、`graph/bellman-ford`、`binary-tree/preorder-bst`、`prefix-sum/subarray-sum`（全為原始 `user` 預備模板）。
- **零引用 Variant（`19` 支，較上期 `24` 支減少 `5` 支）**：含 `18` 支 `user` 變體（上述 7 個 0 題 Pattern 佔 `10` 支：`number-of-lis_1/2`、`bitmask_1`、`union-find_1/2`、`mst_1/2`、`bellman-ford_1`、`preorder-bst_1`、`subarray-sum_1`；以及已有其他變體使用中之 `dp/lcs_2`、`graph/topo-sort_2`、`graph/dijkstra_2`、`interval/max-overlap_2`、`sliding-window/variable_1`、`binary-tree/lca_2`、`quick-select/partition_1`、`palindrome/standard_3`）及 `1` 支 `auto_added` 變體（`monotonic-stack/standard_2`）。

---

## 2. `solutions/misc/` 審查（聚焦 #383–#447 共 32 題）

### 2.1 格式與衛生合規稽核

- **邊界劃分與退步切斷驗證**：
  - `#383–#387` 屬上期 300 題里程碑尾段，其中的 `4` 題 `misc`（`#383, #384, #386, #387`）仍殘留上期 `[[core|` 誤用（共 `20` 處）；
  - **自 `#388` 起的新批次（`#388–#447`）`28` 題 `misc` 達成 `0/28` `[[core|` 誤用**（全數使用 `[[new|`），且全數符合：**第 3 欄純英文（0 筆含漢字）、第 4 欄繁體中文（0 筆缺漢字）、無 `"contest"` 鍵（0 筆）、`variableMapping` 100% 單一識別字鍵名與繁體中文說明、`devPreview` 100% 同步**。
- **`misc` 佔比趨勢**：`#388–#447` 的 `misc` 佔比為 **`56.0%`（`28/50`）**（`#383–#447` 視窗為 `32/55 = 58.2%`；全庫累計 `117/351 = 33.3%`），符合 LC #380–#450 區間大量出現數論、字串模擬、位元編碼、幾何設計與特化結構題之分布特徵。

### 2.2 `#383–#447` 全體 `misc` 題目逐筆歸類與家族升格評估

| 題號 | 題目（難度） | 解法核心（行數／標註） | 歸類與家族升格評估結論 |
| :---: | :--- | :--- | :--- |
| [#383](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/383.json) | Ransom Note（Easy） | `Counter(magazine)` 扣減檢驗（11L，**誤用 `core`**） | 維持 `misc`；P2 改回 `[[new|` |
| [#384](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/384.json) | Shuffle an Array（Medium） | Fisher-Yates 原地洗牌（12L，**誤用 `core`**） | 維持 `misc`；P2 改回 `[[new|` |
| [#386](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/386.json) | Lexicographical Numbers（Medium） | `O(1)` 空間十叉樹迭代步進（13L，**誤用 `core`**） | 維持 `misc`；P2 改回 `[[new|` |
| [#387](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/387.json) | First Unique Character in a String（Easy） | `Counter(s)` 後首個頻率為 1 索引（8L，**誤用 `core`**） | 維持 `misc`；P2 改回 `[[new|` |
| [#388](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/388.json) | Longest Absolute File Path（Medium） | `depth_len` 深度字典累計路徑長（12L，`new`） | 維持 `misc`（檔案系統換行縮排模擬） |
| [#390](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/390.json) | Elimination Game（Medium） | 約瑟夫變形 `head, step, remaining, left`（13L，`new`） | 維持 `misc`（純遞推數論） |
| [#391](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/391.json) | Perfect Rectangle（Hard） | 面積守恆＋集合對稱差 `corners ^=`（16L，`new`） | 維持 `misc`（計算幾何頂點奇偶不變量） |
| [#393](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/393.json) | UTF-8 Validation（Medium） | 位元組前導位元遮罩狀態機（21L，`new`） | 維持 `misc`（協定規範狀態解析，非 `bit/tricks`） |
| [#396](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/396.json) | Rotate Function（Medium） | 差分遞推 `curr += total - n * nums[n - k]`（10L，`new`） | 維持 `misc`（代數差分遞推） |
| [#397](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/397.json) | Integer Replacement（Medium） | `n & 3` 貪心判斷奇數加減 1＋特判 `n == 3`（12L，`new`） | 維持 `misc`（特定位元貪心，非 `bit/tricks` 通用骨架） |
| [#398](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/398.json) | Random Pick Index（Medium） | `defaultdict(list)` 預建索引＋`random.choice`（9L，`new`） | 維持 `misc`（與 `#382` 同屬隨機抽樣特例，已於摘要補充 `O(1)` 空間蓄水池寫法） |
| [#400](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/400.json) | Nth Digit（Medium） | 按位數區間 `9 * 10^(d-1)` 跳步定位（12L，`new`） | 維持 `misc`（十進位計數推導） |
| [#403](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/403.json) | Frog Jump（Hard） | `dp = {stone: set()}` 前向推導跳距（10L，`new`） | 維持 `misc`（見下節「Hash-Map DP」評估） |
| [#405](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/405.json) | Convert a Number to Hexadecimal（Easy） | 32 位遮罩 `0xFFFFFFFF` 每次取 `num & 0xF`（11L，`new`） | 維持 `misc`（十六進位補數編碼） |
| [#406](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/406.json) | Queue Reconstruction by Height（Medium） | 依 `(-h, k)` 排序後 `queue.insert(k, p)`（7L，`new`） | 維持 `misc`（高者優先排序插空貪心） |
| [#409](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/409.json) | Longest Palindrome（Easy） | `Counter(s)` 累加偶數對長度＋至多 1 個中心（6L，`new`） | 維持 `misc`（基礎計數貪心） |
| [#412](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/412.json) | Fizz Buzz（Easy） | 倍數條件分支格式化輸出（13L，`new`） | 維持 `misc`（基礎模擬） |
| [#413](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/413.json) | Arithmetic Slices（Medium） | 連續等差增量計數 `curr += 1; total += curr`（10L，`new`） | 維持 `misc`（與 `#446` 骨幹不同；連續子陣列僅需常數狀態） |
| [#414](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/414.json) | Third Maximum Number（Easy） | 三變數 `first, second, third` 單遍維護（13L，`new`） | 維持 `misc`（單遍極值追蹤） |
| [#415](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/415.json) | Add Strings（Easy） | 雙指標由尾端逐位直式相加與進位（14L，`new`） | 維持 `misc`（直式加法模擬，同 `#67`） |
| [#419](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/419.json) | Battleships in a Board（Medium） | 僅計數上／左皆非 `'X'` 之艦艇起點（14L，`new`） | **應維持 `misc`**：此法為 `O(1)` 空間最優解，優於 `graph/dfs_3.py` 的 `O(m*n)` 空間，不應為套模板而退化空間複雜度 |
| [#420](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/420.json) | Strong Password Checker（Hard） | 長度三區間貪心＋餘數 `0/1/2` 刪除優先序（37L，`new`） | 維持 `misc`（題目專屬分案貪心） |
| [#423](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/423.json) | Reconstruct Original Digits from English（Medium） | 偶數唯一字母消去線性方程組（16L，`new`） | 維持 `misc`（線性特徵消元計數） |
| [#427](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/427.json) | Construct Quad Tree（Medium） | 四象限遞迴分治與同質葉節點合併（14L，`new`） | 維持 `misc`（四元樹專屬分治） |
| [#430](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/430.json) | Flatten a Multilevel Doubly Linked List（Medium） | 迭代找子鏈尾端 `tail` 原地拼接重連 `prev`/`next`（16L，`new`） | 維持 `misc`（多層雙向指標重接，非單向 `linked-list/basic`） |
| [#432](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/432.json) | All O\`one Data Structure（Hard） | 雙向計數桶鏈結串列 `_Bucket`＋`key_to_node`（65L，`new`） | **維持 `misc` 並追蹤 `#460`**：與 `lru-cache_1` 類似但需動態合併／拆分頻率桶；待 `#460 LFU Cache` 完成後再評估是否合建 `design/freq-list` |
| [#434](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/434.json) | Number of Segments in a String（Easy） | 偵測非空白起始邊界計數（7L，`new`） | 維持 `misc`（線性邊界掃描） |
| [#440](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/440.json) | K-th Smallest in Lexicographical Order（Hard） | 十叉前綴樹子樹節點數 `[first, last)` 跳躍（21L，`new`） | 維持 `misc`（雖掛 `Trie` 標籤，實為隱式算術子樹計數，非顯式 `TrieNode`） |
| [#442](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/442.json) | Find All Duplicates in an Array（Medium） | 原地正負號標記 `nums[abs(num) - 1]`（10L，`new`） | **建議升格納入 `array/cyclic-sort`**：詳見下節 2.3 |
| [#445](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/445.json) | Add Two Numbers II（Medium） | 雙堆疊反轉加數＋頭插法 `ListNode(val, head)`（18L，`new`） | 維持 `misc`（雙堆疊進位模擬） |
| [#446](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/446.json) | Arithmetic Slices II - Subsequence（Hard） | `[defaultdict(int) for _ in range(n)]` 雙層索引差值 DP（13L，`new`） | 維持 `misc`（見下節「Hash-Map DP」評估） |
| [#447](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/447.json) | Number of Boomerangs（Medium） | 枚舉樞紐點統計距離平方頻率 `c * (c - 1)`（11L，`new`） | 維持 `misc`（距離計數排列） |

### 2.3 `misc` 家族升格與整併決策評估

1. **Cyclic Sort / In-place Sign-Marking（`#41`, `#287`, `#442` ＋ 即將到來的 `#448`, `#645`）— 明確建議納入 `array/cyclic-sort`**：
   - 現況：`patterns/array/cyclic-sort_1.py`（就地置換 `1..n`）目前僅覆蓋 `#41` 一題；`#287` 因題目明文禁止修改 `nums` 而刻意歸入 `linked-list/slow-fast_2.py`（Floyd 龜兔尋環，不應搬遷）；而 **`#442` 與即將登場的 `#448 Find All Numbers Disappeared in an Array`（以及後續 `#645 Set Mismatch`）** 皆屬於「長度 `n`、值域 `[1, n]`、可修改原陣列之 `O(1)` 空間映射」同一問題家族。
   - 方案建議：於 `patterns/array/` 新增 **`cyclic-sort_2.py`**（In-place Sign-Marking：`idx = abs(num) - 1` 翻轉 `nums[idx]` 正負號），並將 Pattern 顯示名稱調整為 `"Cyclic Sort / In-Place Sign-Marking ([1..n])"`，隨即將 `#442` 遷入 `solutions/array/cyclic-sort/` 並接住 `#448`。相較於硬改 `#442` 套用交換型 `cyclic-sort_1.py`，獨立變體 `cyclic-sort_2.py` 可完整保留更精簡的負號標記實作（`~0.10–0.20` 改寫密度），並使 `array/cyclic-sort` 擺脫單題孤立狀態。
2. **歷史 `Bit Manipulation` 舊檔搬遷至 `bit/tricks`（`#136, #191, #201, #231, #260, #268, #342`）— 強烈建議執行**：
   - `bit/tricks` 既已於本階段建置，上期清單中 **`7` 題 `misc` 舊解與新模板高度同構**（`#136, #260, #268` 對應 `tricks_1.py` 的 `xor_single`/`lowbit`；`#191, #201, #231, #342` 對應 `tricks_2.py` 的 `n &= n - 1`），建議於 P1/P2 遷移至 `solutions/bit/tricks/`，立即將 `bit/tricks` 擴充為 `9` 題主流核心模板（註：`#393, #397, #405` 屬協議解析／特例位元操作，續留 `misc`）。
3. **Hash-Map DP（`#403 Frog Jump`, `#446 Arithmetic Slices II`）— 暫不建議獨立新模板**：
   - 兩題雖同樣因狀態空間稀疏（跳距 `k` 或公差 `diff` 跨度極大）而使用雜湊表儲存第二維 DP 狀態，但**程式碼骨幹不同構**：`#403` 為 `{stone: set()}` 座標鍵對集合之**前向推播**（`dp[stone + step].add(step)`，10 行）；`#446` 為 `[defaultdict(int) for _ in range(n)]` 索引對 `(j, i)` 之**累加計數**（`dp[i][diff] += dp[j][diff] + 1`，13 行）。若強行合併為單一 `dp/hashmap` 模板，互相套用之改寫密度將高達 `0.60–0.80`；建議現階段兩題皆**續留 `misc`**（待後續遇更多 `dp[i][diff]` 型如 `#1027 Longest Arithmetic Subsequence` 時，再評估是否為 `dp/linear` 或 `dp/lis` 新增稀疏雜湊映射變體）。
4. **頻率桶雙向鏈結串列設計（`#432 All O'one` ＋ 即將到來的 `#460 LFU Cache`）— 建議觀察**：
   - `#432` 與 `#460` 同樣採用「`HashMap` 定位鍵 ＋ 依頻率排序的哨兵雙向鏈結串列 `_Bucket` 達成 `O(1)` 增減與極值查詢」。建議待 `#460` 實作完成後，比對兩者 `_Bucket` 結構同構度，再決定是否抽出 `design/lfu-cache`／`design/freq-buckets` 或續留 `misc`。

---

## 3. Hard 與 Rating >= 2200 題目深度審查（LC #383–#447）

> [!NOTE]
> **Rating 覆蓋說明**：[leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 共收錄 `2656` 筆（題號範圍 `ID 746–4128`），故 `#383–#447` 全數解題 JSON 的 `rating` 皆為 `null`；本節針對此區間**全部 `8` 題 Hard**（`#391, #403, #407, #410, #420, #432, #440, #446`）進行演算法最優性、複雜度精確度、邊界條件與標註紀律深度驗證。

| 題號 | 題目 | 歸屬模板（密度） | 正確性／最優性／邊界／複雜度審查 | 審查結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#391](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/391.json) | Perfect Rectangle | `misc`（`0.88`, 14/16） | **最優且正確**：採面積守恆與 `corners ^= {...}` 對稱差奇偶性不變量，為線性 `O(n)` 最優解（優於 `O(n log n)` 掃描線）。已完整驗證重複重疊 `[0,0,1,1] x 2`、挖空缺口、外溢重疊與負座標等 `7` 組測資；時間與空間 `O(n)` 精確。 | **高品質 Hard 範例** |
| [#403](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/403.json) | Frog Jump | `misc`（`0.80`, 8/10） | **最優且正確**：`dp = {stone: set()}` 以 `dp[0].add(0)` 統一保證第一步只能跳 `step = 1`，並以 `step > 0 and stone + step in dp` 排除原地停滯與落空（`7` 組測資涵蓋 `[0, 1]` 與 `[0, 2]`）。每顆石頭最多記錄來自前 `i` 顆石頭的跳距，時間與空間 `O(n^2)` 精確。 | **簡潔無瑕（僅 10 行）** |
| [#407](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/407.json) | Trapping Rain Water II | `graph/dijkstra_1`（`0.30`, 7/23） | **最優且正確**：先以 `m < 3 or n < 3` 剪枝（涵蓋 `2x2` 與 `1x1` 測資），將最外圈多源邊界壓入最小堆，並於入堆前即標記 `visited[nr][nc] = True` 確保每格僅進出堆一次（避免重複推入）。極小極大轉移 `max(level, heightMap[nr][nc])` 精確，時間 `O(m * n * log(m * n))`、空間 `O(m * n)` 無誤。 | **模板活化典範** |
| [#410](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/410.json) | Split Array Largest Sum | `binary-search/solution-space_1`（`0.18`, 4/22） | **最優且正確**：答案區間 `[max(nums), sum(nums) + 1)` 搭配貪心切分 `can_split`（優於 `O(n^2 * k)` DP），時間 `O(n log(sum(nums)))`、空間 `O(1)` 精確；`6` 組測資涵蓋全零 `[0,0,0]` 與單元素 `[10]`；`variableMapping` 完整保留模板 6 個鍵名。 | **極佳模板對齊** |
| [#420](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/420.json) | Strong Password Checker | `misc`（`0.49`, 18/37） | **時間／空間最優解**：採三區間貪心＋模 3 分級（`one_del`, `two_del`, `rem // 3`），達成 `O(n)` 時間與 `O(1)` 空間（優於 Heap 做法之 `O(n log n)`）。特別驗證 `n < 6` 遇 `"aaaaa"`（`missing_types >= 2`）與 `n > 20` 遇長連段（如 length 6 消減 1 後降為模 2 再以 3 刪消減）皆數學嚴密；`10` 組測資完整覆蓋短、中、長、全滿與連續多段。 | **演算法水準極高** |
| [#432](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/432.json) | All O\`one Data Structure | `misc`（`0.22`, 14/65） | **最優且正確**：以雙哨兵 `_Bucket` 雙向串列搭配 `key_to_node` 實現全操作平均 `O(1)`、空間 `O(n)`；`getMaxKey`/`getMinKey` 透過 `next(iter(...))` `O(1)` 取出任意鍵且支援空表回傳 `""`。`dec` 清空舊桶時正確於 `count == 1` 同步刪除雜湊鍵並剪除空桶；`4` 組 `classCommands` 搭配 `expectedStepSets` 覆蓋平手多解與歸零重建。 | **設計嚴謹無漏** |
| [#440](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/440.json) | K-th Smallest in Lexicographical Order | `misc`（`0.86`, 18/21） | **最優且正確**：十叉前綴樹層級計數 `[first, last)`，Python 任意精度整數安全跨越 `n = 10^9, k = 10^9 -> 999999999` 邊界（於 C++/Java 須用 64-bit `long` 防 `first *= 10` 溢位）；`8` 組測資覆蓋 `n=1, k=1` 與邊界跳層。時間 `O((log n)^2)`、空間 `O(1)` 精確。 | **品質極佳** |
| [#446](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/446.json) | Arithmetic Slices II - Subsequence | `misc`（`0.77`, 10/13） | **最優且正確**：`dp[i][diff]` 記錄長度 `>= 2` 弱等差子序列數，先累加 `cnt = dp[j][diff]` 進 `ans` 再更新 `dp[i][diff] += cnt + 1`，精準避免重複計算並支援負公差及 32 位元差值極值（TC #5 `[0, 2000000000, -294967296]`）；涵蓋長度 `< 3` 與全同陣列 `[7,7,7,7,7] -> 16` 共 `8` 組測資。時間／空間 `O(n^2)` 精確。 | **邏輯簡練精確** |

---

## 4. 模板對齊、標註紀律、驗證器盤點與 `#448–#505` 預警

### 4.1 跨里程碑量化指標對照

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`23.5%`) | `0.293` | `5.05` | `8` | `11` (`28.2%`) |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` (`30.0%`) |
| **LC #101–#150** | `50` | `46` | `4` (`8.0%`) | `0.308` | `5.00` | `9` | `16` (`34.8%`) |
| **LC #151–#224** | `50` | `36` | `14` (`28.0%`) | `0.377` | `5.61` | `4` | `16` (`44.4%`) |
| **LC #225–#315** | `50` | `27` | `23` (`46.0%`) | **`0.209`** | **`3.85`** | `6` | **`3` (`11.1%`)** |
| **LC #316–#387** | `50` | `24` | `26` (`52.0%`) | `0.334` | `5.21` | `1` | `8` (`33.3%`) |
| **LC #388–#447** | `50` | `22` | **`28` (`56.0%`)** | `0.368` | `6.64` | `2` | `7` (`31.8%`) |
| *（視窗 #383–#447）* | *`55`* | *`23`* | *`32` (`58.2%`)* | *`0.366`* | *`6.65`* | *`2`* | *`7` (`30.4%`)* |
| **全庫合計** | **`351`** | **`234`** | **`117` (`33.3%`)** | **`0.311`** | **`5.09`** | **`37`** | **`73` (`31.2%`)** |

**標註與 Schema 關鍵觀察（LC #388–#447）**：
- **0 標註與高效率複用佳作**：新增 `2` 題完美 `0` 標註（[#435](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-non-overlapping/435.json) `0.00`、[#437](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/path-sum/437.json) `0.00`），及 `2` 題低密度（`<= 0.20`）佳作（[#424](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/424.json) `0.17`、[#410](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/410.json) `0.18`、[#441](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/441.json) `0.20`）。
- **密度 `> 0.40` 成因（`7/22 = 31.8%`，比例反較上期 `33.3%` 微降）**：`#433`（`0.76`, 16/21，在短 `bfs_1.py` 上動態生成 A/C/G/T 隱式鄰居字串）、`#443`（`0.72`, 13/18，同向快慢指標加上連續字元行程長度計數）、`#389`（`0.625`, 5/8，8 行極短碼中對字串 `ord`/`chr` 轉換標註）、`#421`（`0.59`, 16/27，字元 Trie 轉二進位 31-bit Trie 與貪心查詢）、`#429`（`0.56`, 9/16，選用 `bfs_1.py` 疊加層長迴圈與 `children` 走訪）、`#438`（`0.52`, 12/23，可變視窗改寫為固定長度 `need` 異位詞配對）、`#401`（`0.43`, 6/14，外層新增 `12 x 60` 枚舉）。皆屬「短骨架延伸題意邏輯」的合理擴寫，無不當模板硬套或冗餘拆行。
- **測資與衛生零失誤**：`#388–#447` 共含 **`346` 筆測資**（每題 `3–10` 筆，平均 `6.92` 筆；含 `2` 題 `classCommands`：`#398` 3 筆、`#432` 4 筆）；無任何截斷括號缺陷（`#385, #394` 的 `'['` 與 `#410, #440, #441` 的 `[a, b)` 半開數學區間皆屬正常語意）。另全庫 `solutions/*+*` 組合資料夾仍維持 `8` 題（`7` 個資料夾），本階段未新增。

### 4.2 驗證器現況檢查與 `#448–#505` 視窗預警

#### (1) 現有 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 評估
- **已就緒升級**：`QuadNode`、`NaryNode`、`DoublyChildNode`、`NestedInteger`、`expectedStepSets`／`expectedStepMultisets` 與 `codecTreeRoundTrip` 已全部上線運作；在即將進入的 `#448–#505` 區間中：
  - **`#449 Serialize and Deserialize BST`**：可直接複用 `codecTreeRoundTrip`＋`treeInputs`＋`treeOutput`（比照 `#297`）。
  - **`#450 Delete Node in a BST`**：刪除雙子樹節點時可能以右子樹最小或左子樹最大取代，可直接使用 `treeInputs`＋`treeOutput`＋`expectedAny`。
  - **`#460 LFU Cache`**：完全確定性設計類別，可直接使用 `classCommands: true`。
  - **`#451 Sort Characters By Frequency` / `#480 Sliding Window Median` / `#491 Non-decreasing Subsequences`**：分別已由 `expectedAny`、浮點數串列 `math.isclose`（[L769-L776](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L769-L776)）及 `unordered` 巢狀串列排序比對（[L762-L766](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L762-L766)）原生支援。
- **仍缺靜態防護（已連四期未補）**：`REQUIRED_FIELDS` 仍缺 `titleZh, officialTags, devPreview, rating, templateVariant`；未檢 `"contest"`、`devPreview` 同步、`misc` 禁絕 `[[core|`、單一識別字 `variableMapping` 鍵名、中英欄位語系及括號截斷（設計正則時須放行 `[a, b)` 數學半開區間與引號內 `'['`）。

#### (2) `#448–#505` 付費牆預期與必須擴充的三大隨機驗證介面（P0 阻斷項）
- **預期跳題（`paid_only` 為主，執行抓題時仍以 `fetch_problem.py` 即時查詢為準）**：`#465`（Optimal Account Balancing）、`#469`（Convex Polygon）、`#471`（Encode String with Shortest Length）、`#484`（Find Permutation）、`#487`（Max Consecutive Ones II）、`#489`（Robot Room Cleaner）、`#490`（The Maze）、`#499`（The Maze III）、`#505`（The Maze II）共約 `9` 題預期由 `paid_only` 跳過（註：`#472 Concatenated Words` 與 `#478 Generate Random Point in a Circle` 目前皆為免費題）。
- **三大非確定性／全域 API 題型缺口（現有 `expectedStepSets` 無法覆蓋，必須在進題前擴充 `validate_solution.py`）**：
  1. **`#470 Implement Rand10() Using Rand7()`**：題目依賴全域外部函式 `rand7()`，且 `rand10()` 每次回傳 `1..10` 隨機整數（用 `expectedAny` 無法攔截常數回傳作弊）。須新增 `rand10Test`（注入固定隨機種子之 `ns["rand7"] = lambda: rng.randint(1, 7)` 並於測資後移除），連續呼叫 `10000` 次驗證全數落在 `[1, 10]` 整數範圍且 10 個數值分佈皆落於期望頻率容許區間內（如 `[750, 1250]`）。
  2. **`#478 Generate Random Point in a Circle`**：`randPoint()` 回傳連續浮點二維座標 `[x, y]`，無法使用離散 `expectedStepSets`。須新增 `circlePointTest`（給定 `radius, x_center, y_center` 抽樣如 `3000` 次），驗證：(a) 全數點位滿足 `(x - xc)^2 + (y - yc)^2 <= r^2 + 1e-9`；(b) **面積均勻性檢驗**（半面積圓 `dist^2 <= r^2 / 2` 內之點數比例須接近 `0.50` 如 `[0.42, 0.58]`，直接抓出漏寫 `math.sqrt(u)` 導致中心聚集 `~0.707` 的經典錯誤）及四象限分佈非退化。
  3. **`#497 Random Point in Non-overlapping Rectangles`**：`pick()` 依矩形內整數格子點數加權抽取 `[x, y]`（值域可達 `10^6` 以上，無法窮舉 `expectedStepSets`）。須新增 `rectPointTest`（對多組大小懸殊或含退化線段矩形 `[x1, y, x2, y]` 抽樣如 `4000` 次），驗證：(a) 每點落於至少一個矩形整數邊界內；(b) 各矩形實際抽中比例符合其整數點權重 `(x2 - x1 + 1) * (y2 - y1 + 1)`（有效抓出誤算連續面積 `(x2 - x1) * (y2 - y1)` 導致線段矩形權重為 0 的 off-by-one 錯誤）。

#### (3) `#448–#505` 模板活化預測
- **預期首度活化零使用 Pattern／Variant**：
  - **`dp/bitmask_1.py`**：**`#464 Can I Win`**（`used_mask` 狀態壓縮記憶化 DFS，直接活化長期零使用的 `dp/bitmask`！`#473 Matchsticks to Square` 亦可選用）。
- **預期補強單題／低使用率既有模板**：
  - **`array/cyclic-sort`**：**`#448 Find All Numbers Disappeared in an Array`**（搭配新增 `cyclic-sort_2.py` 或沿用 `cyclic-sort_1.py`）；
  - **`interval/max-non-overlapping_1.py`**：**`#452 Minimum Number of Arrows to Burst Balloons`**；
  - **`hashmap/lookup_1.py`**：**`#454 4Sum II`**；
  - **`monotonic-stack/standard_1.py`**：**`#456 132 Pattern`**、**`#496 Next Greater Element I`**、**`#503 Next Greater Element II`**；
  - **`linked-list/slow-fast_2.py`**：**`#457 Circular Array Loop`**（`O(1)` 空間隱式序列偵環）；
  - **`bit/tricks_2.py`**：**`#461 Hamming Distance`**（`x ^ y` 後直接套用 `count_set_bits`）；
  - **`dp/linear_2.py`**：**`#472 Concatenated Words`**（繼 `#139 Word Break` 後第二題前綴切分 DP）；
  - **`dp/knapsack_2.py`**：**`#474 Ones and Zeroes`**（2D 0-1 背包）、**`#494 Target Sum`**（計數型 0-1 背包，或搭配擬新增之 `knapsack_3`）；
  - **`binary-search/bound_1.py`**：**`#475 Heaters`**、**`#497` 前綴面積陣列搜尋**；
  - **`heap/two-heaps_1.py`**：**`#480 Sliding Window Median`**（雙堆積＋延遲刪除，自 `#295` 後首度複用）；
  - **`dp/interval_2.py`**：**`#486 Predict the Winner`**（區間賽局記憶化 `[left, right]`）；
  - **`backtracking/combination_2.py`**：**`#491 Non-decreasing Subsequences`**；
  - **`segment-tree/standard_1.py`**：**`#493 Reverse Pairs`**（離散化＋區間和查詢）。

---

## 5. 可執行優先級行動建議（P0 / P1 / P2）

### 5.1 P0 — 進入 `#448–#505` 前必補之驗證器擴充與靜態防護

1. **於 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 新增 `#470, #478, #497` 隨機抽樣驗證器與環境隔離**：
   - 新增 `rand10Test`（注入並測後清除 `ns["rand7"]`，驗證範圍 `[1, 10]` 與均勻頻率）、`circlePointTest`（驗證圓內邊界與 `r^2 / 2` 半面積均勻性）與 `rectPointTest`（驗證整數點包含與 `(x2 - x1 + 1) * (y2 - y1 + 1)` 面積權重分佈），採用固定 `random.Random(seed)` 或確定性統計檢驗確保 CI 穩定可重現。
   - 將 `NestedInteger`, `to_nested_list`, `nested_to_raw` 補入 [L582](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L582) 函式排除清單，並在每筆測資結束後清除動態注入的 `ns["isBadVersion"]`／`ns["guess"]`／`ns["rand7"]`。
2. **補齊 `validate_solution.py` 靜態品質門檻（不再依賴人工自律）**：
   - 將 `titleZh`, `officialTags`, `devPreview`, `rating`, `templateVariant` 納入 `REQUIRED_FIELDS` 並禁止出現 `"contest"` 鍵；
   - 強制比對 `devPreview == build_dev_preview(annotatedCode)`；
   - 於非 `misc` 禁絕 `[[core|` 之外，同步將 `misc` 出現 `[[core|` 列為錯誤；
   - 嚴格檢查 `variableMapping` 鍵名符合單一識別字正則 `^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*$` 與值含中文說明、第 3/4 欄中英分離、組合資料夾字母序一致性，以及排除 `[a, b)` 與 `'['` 後的真正括號截斷檢查（如 `#76`）。

### 5.2 P1 — 模板體系擴充、歷史搬遷與周邊文件資產同步

1. **新增 `array/cyclic-sort_2.py`（原地正負號標記）並規劃後續計數背包／雙指標堆變體**：
   - 於 [patterns/array/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/array) 新增 `cyclic-sort_2.py`（`abs(num) - 1` 正負號標記 `[1..n]`），將 `#442` 遷出 `misc` 並於開局直接接住 `#448`。
   - 評估於 `dp/knapsack` 補齊計數／排列型 `knapsack_3.py`（以降低 `#377` `0.78` 高改寫率並為 `#494 Target Sum`、`#518 Coin Change II` 做準備），以及按需補齊 `heap/k-way-merge_2.py`（陣列索引多路合併）與 `fenwick-tree/standard`／`dp/tree`。
2. **將 `7` 題歷史 `misc` 位元題遷入 `solutions/bit/tricks/`**：
   - 依 `audit_300.md` 與本報告確認清單，將 `#136, #260, #268`（對應 `tricks_1.py`）與 `#191, #201, #231, #342`（對應 `tricks_2.py`）重新對齊 `bit/tricks` 並遷出 `misc`。
3. **同步周邊資產（Cheetsheet、縮圖與前端分類）**：
   - 回填 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 中的 `### Knapsack`、`### Depth First Search (DFS)`、`### Digit DP` 等 `*(TODO)*` 區段並新增 `Bit Manipulation` 章節；
   - 更新 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1133) 中 `graph/dfs` 的 `devNote` 納入 `dfs_3`；
   - 為 [public/patterns/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/public/patterns) 補齊 `bit.png` 與 `monotonic-queue.png`，並同步更新前端 [HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx) 分類映射與 `src/data/patterns/` 索引。

### 5.3 P2 — Registry 批次轉正與累計四階段歷史衛生債一次清倉

- **批次轉正 `patterns/registry.json`**：將第 1.2 節確認就緒的 `21` 個 `auto_added` Pattern、`3` 個獨立 Variant，以及微調名稱／摘要後的 `dp/linear`、`hashmap/lookup`、`dp/interval`（共 `24` Pattern / `38` Variant）全數轉正為 `origin: "user"`。
- **一次清倉 `#1–#387` 累積舊債**（待 P0 靜態檢查上線後以單次遷移腳本全面驗證通過）：
  1. **修正 `24` 份歷史 `misc` 誤用 `[[core|`**：將 `#6, #7, #8, #12, #13, #14, #29, #31, #36, #38, #43, #48`（12 檔）、`#242`（1 檔）、`#349, #350, #352, #363, #380, #381, #382, #383, #384, #386, #387`（11 檔）統一改為 `[[new|` 並重跑 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 同步 `devPreview`；
  2. **清理 `#105–#149` 共 `12` 檔 `"contest": null` 殘餘欄位**；
  3. **修正 `#321`（`space` 補充 `O(m + n)`）與 `#363`（`insort` 實為 `O(min(m, n)^2 * max(m, n)^2)`）複雜度誤記**；
  4. **修復文字與變數對應舊債**：修復 `#76` 註解 `s[right`／`s[left` 截斷與 `#154` 孤立 `]` 括號；將 `#84/#85` 改指 `monotonic-stack/standard_2.py`；清理全庫 `#2..#210` 殘留的 `41` 份純英文 `variableMapping`（含 `#160..#210` 8 檔與 `#2..#147` 33 檔）及 `#5..#335` 遺留之非識別字 `variableMapping` 鍵名（含 `#324, #329, #332, #335`）；補齊 `#329` `len(matrix)` 之 `[[mod|` 與 `#365` 除零防呆。
