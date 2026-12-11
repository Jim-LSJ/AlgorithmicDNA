# AlgorithmicDNA 300 題里程碑品質審查報告（LC #1–#387，聚焦 #316–#387）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `300` 題、共 `301` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 388`；`skipped` 共 `87` 題，其中 `#316–#387` 新增 `22` 題跳題且全數為 `paid_only`；全庫累計 `70` 題 `paid_only`、`13` 題 `Database`、`4` 題 `Shell`；`failed = {}`）
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `60` 個 Pattern（`37` 個 `user`、`23` 個 `auto_added`）、`100` 個 Variant（`66` 個 `user`、`34` 個 `auto_added`）；本階段新增 `1` 個 `auto_added` Pattern（`graph/dfs`，含 [dfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_1.py) 與 [dfs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_2.py) 共 `2` 支新模板 `.py` 檔案）
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`301/301` 全數 `[PASS]`；`devPreview` 同步率 `100%`（`301/301`）；非 `misc`（`212` 份）之 `[[core|` 數量維持 `0`；全庫嚴格維持唯讀審查，未改動 `patterns/`、`solutions/`、`scripts/` 或 `progress.json`

> [!NOTE]
> **`audit_250.md` 追蹤摘要**：
> - **已落地項目**：
>   1. **驗證器新型介面擴充全數到位**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已實作 `NestedInteger` 類別與 `to_nested_list`／`nested_to_raw` 雙向轉換（[L254-L293](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L254-L293)、[L359](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L359)）、`nestedIteratorTest`（[L429-L439](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L429-L439)，用於 `#341`）、`nestedIntegerOutput`（[L592-L593](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L592-L593)，用於 `#385`）、`guessPick`（[L566-L568](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L566-L568)，用於 `#374`）、`constructorLinkedListArgs`（[L380-L414](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L380-L414)、[L560-L561](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L560-L561)，用於 `#382`）以及支援非確定性輸出的 `expectedStepSets`／`expectedStepMultisets`（[L600-L620](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L600-L620)，用於 `#380, #381, #382, #384`）。
>   2. **`graph/dfs` 新建與既有零使用模板活化**：新增 `graph/dfs` 並由 `#329` 首度使用 `dfs_2.py`；同時首度活化零使用 `user` 模板 [hierholzer_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/hierholzer_1.py)（`#332`）與 [lis_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/lis_1.py)（`#368`），並首度以單一模板獨立形式活化 [prime-gcd_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/math/prime-gcd_2.py)（`#365`，先前僅於組合題 `#149` 使用）；既有 `dp/knapsack_1.py`（`#322`、`#377`）與 `dp/lis_2.py`（`#334`、`#354`）亦順利複用。
>   3. **`variableMapping` 繁中語系維持 100%**：`#316–#387` 達成 **`50/50`（100%）繁體中文 `variableMapping` 說明**（`0` 筆純英文值），且標註內容未再發生 `#76` 類截斷錯誤。
>   4. **抓題流程穩定跨越付費牆**：順利跳過 `#316–#387` 共 `22` 題 `paid_only`（含 `#358–#362` 連跳 5 題）。
> - **未落地項目（累積與復發債務）**：
>   1. **靜態衛生防護連續三個里程碑未落地**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L20-L33) 的 `REQUIRED_FIELDS` 仍僅含 12 欄，尚未強制檢查 `devPreview` 同步、`"contest"` 禁令、未閉合 `[` 截斷、複合／非識別字 `variableMapping` 鍵名、或 `misc` 禁絕 `[[core|`；直接導致本階段再度出現 **`4` 題非識別字 `variableMapping` 鍵名**（`#324, #329, #332, #335`）以及 **`11` 題 `misc` 退回使用 `[[core|`**（`#349, #350, #352, #363, #380–#384, #386–#387`）。
>   2. **部分 P1 模板缺口未補**：`graph/dfs_2.py` 被特化為 `#329` 專用 DAG 記憶化搜尋，原本自 `audit_150.md` 延宕的通用 **2D Grid Flood-Fill DFS** 仍未補齊；`dp/knapsack_2`（0-1 背包）、`fenwick-tree/standard`、`dp/tree`、`bit/tricks` 與 `heap/k-way-merge_2` 皆未新增；[Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `*(TODO)*` 與前端分類對齊亦未同步。
>   3. **Registry 轉正與 P2 舊債清倉未執行**：`auto_added` 已累積至 `23` 個 Pattern／`34` 個 Variant 未轉正；`audit_250.md` 所列舊債（`#76`、`#84/#85`、`#105–#149` 之 `12` 檔 `"contest": null`、`#160..#210` 之 `8` 檔英文 `variableMapping`、`#208`/`#295` `summary` 措辭、`#233`/`#242`/`#301`/`#307`/`#315`）皆尚未清理。

---

## 1. `auto_added` Pattern／Variant 與首次活化模板審查

### 1.1 LC #316–#387 新增 `graph/dfs` 與本階段首次活化模板審查

本階段在模板庫擴張節奏上極為收斂，僅新增 **`1` 個 `auto_added` Pattern（`2` 支 `.py`）** 並活化 **`3` 支既有低／零使用 `user` 變體**，跨題覆蓋表現如下：

| 模板／變體 | 來源狀態 | 本階段覆蓋題號（密度） | 風格與結構審查結論 |
| :--- | :---: | :--- | :--- |
| `graph/dfs` → [dfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_1.py) | `auto_added`（新增） | 本階段 `0` 題 | **設計良好**：13 行鄰接表遞迴 DFS（`graph_dfs(n, graph, src)`），簽名與 [bfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/bfs_1.py) 完全對稱，使用 `visited = [False] * n` 與 `order` 收集遍歷序；預期將於 `#399 Evaluate Division`／圖連通題正式啟用。 |
| `graph/dfs` → [dfs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_2.py) | `auto_added`（新增） | [#329](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/329.json)（`0.13`, 2/15） | **過於特化且缺 Flood-Fill 變體**：雖以 `@lru_cache(None)` 精準解決 `#329`（`0.13` 低密度），但模板內寫死 `grid[nr][nc] > grid[r][c]` 且無 `visited`／空矩陣防呆。**關鍵風險**：即將到來的 `#417 Pacific Atlantic Water Flow` 若遇等高相鄰格（`>=`）將形成環，套用無 `visited` 的 `@lru_cache` 會無限遞迴；且自 `audit_150.md` 起呼籲的「通用 2D 網格 4 方向 Flood-Fill DFS（對應 `#130, #200, #417, #695`）」仍懸缺。**須補 `dfs_3.py`（含 `visited`／原地標記之網格 Flood-Fill）後方建議轉正**。 |
| `graph/hierholzer` → [hierholzer_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/hierholzer_1.py) | `user`（**首度活化**） | [#332](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/hierholzer/332.json)（`0.11`, 2/18） | **極佳活化典範**：完全依 `audit_250.md` 建議由 Hard 題 `#332` 首度啟用，僅改寫「機票反序排序以便 `pop()` 取最小字典序」與「固定起點 `"JFK"`」2 處 `[MOD]`，重複機票亦可正確消耗。唯一微瑕為 `variableMapping` 出現 `"in_degree / out_degree"` 複合鍵名。 |
| `dp/lis` → [lis_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/lis_1.py) | `user`（**首度活化**） | [#368](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/368.json)（`0.45`, 9/20） | **活化成功**：因 `#368` 須還原整除子集而非僅求長度，自然啟用 `O(N^2)` DP 版 `lis_1.py`，補加 `nums.sort()` 與 `prev` 前驅追蹤回溯路徑，搭配 `expectedAny` 通過多解驗證；唯 `variableMapping` 略去 `i, j, cur`。 |
| `math/prime-gcd` → [prime-gcd_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/math/prime-gcd_2.py) | `user`（**首度獨立活化**） | [#365](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/math/prime-gcd/365.json)（`0.33`, 2/6） | **活化成功（附邊界提醒）**：先前僅於組合題 `#149` 使用，本次由 `#365` 首度獨立套用（貝祖定理 `target % gcd(x, y) == 0`）。小提醒：`gcd(0, 0)` 為 `0`，若遇 `x = y = target = 0` 將觸發 `ZeroDivisionError`（雖現行 LC 約束為 `>= 1`，實務仍建議加 `if target == 0: return True`）。 |

### 1.2 全庫既有 `auto_added` 項目總盤點（共 23 Pattern、34 Variant）

全庫 `auto_added` 項目已累積 **`23` 個 Pattern（含 `31` 個 Variant）與 `3` 個掛在 `user` Pattern 下的獨立 Variant，合計 `34` 個 `auto_added` Variant**。本階段新增的實戰複用包含：`hashmap/lookup_1`（`#336`）、`two-pointers/converging_1`（`#344, #345`）、`stack/matching_1`（`#385`）、`heap/k-way-merge_1`（`#355, #373`）、`math/fast-pow_1`（`#372`）、`dp/interval_2`（`#375`）、`dp/state-machine_1`（`#376`）與 `dp/knapsack_1`（`#322, #377`）。就緒度分級如下：

| 就緒分級 | 項目清單（Pattern／Variant） | 全庫覆蓋題數與近況 | 處置建議 |
| :--- | :--- | :--- | :--- |
| **立即可轉正 (`user`)**<br>（`19` Pattern ＋ `3` 獨立 Variant） | `two-pointers/converging` (`_1, _2`)、`stack/matching` (`_1`)、`heap/k-way-merge` (`_1`)、`two-pointers/same-direction` (`_1`)、`backtracking/constraint` (`_1`)、`array/cyclic-sort` (`_1`)、`math/fast-pow` (`_1`)、`dp/kadane` (`_1`)、`dp/grid` (`_1`)、`backtracking/grid` (`_1`)、`binary-tree/construct` (`_1, _2`)、`dp/state-machine` (`_1, _2`)、`design/lru-cache` (`_1`)、`trie/standard` (`_1`)、`dp/digit` (`_1`)、`monotonic-queue/standard` (`_1`)、`dp/knapsack` (`_1`)、`heap/two-heaps` (`_1`)、`prefix-sum/range-sum` (`_1, _2`)；獨立 Variant `variable_2, _3`、`monotonic-stack/standard_2` | 除 `standard_2` 因 `#84/#85` 尚未改指而維持 `0` 引用外，其餘已於 1–9 題實戰驗證；本階段 `#322` 與 `knapsack_1` 達 `0.00` 標註 | **批次轉正為 `user`**（併同補齊 `#84/#85` 指回 `standard_2`、`dp/knapsack` 補 `knapsack_2` 0-1 背包變體，以及為 `monotonic-queue` 同步前端 `HomeClient.tsx` 分類映射） |
| **微調命名／說明後轉正**<br>（`3` Pattern） | `dp/linear` (`_1, _2`)、`hashmap/lookup` (`_1, _2`)、`dp/interval` (`_1, _2`) | `dp/interval_2` 本階段再覆蓋 `#375`（`0.29`）；`lookup_1` 再覆蓋 Hard `#336` | `dp/linear` 改名 `"1D Linear DP"`；`hashmap/lookup` 改名 `"HashMap Lookup & Grouping"`；`dp/interval` 明確區分 `interval_1`（雙字串長度）與 `interval_2`（通用 `[left, right]`）後轉正 |
| **補齊變體後再轉正**<br>（`1` Pattern） | `graph/dfs`（[dfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_1.py), [dfs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_2.py)） | `dfs_1` `0` 用；`dfs_2` 覆蓋 `#329`（`0.13`） | 須補充 `dfs_3.py`（2D 網格 4 方向 Flood-Fill DFS）並釐清 `dfs_2.py` 為「DAG 記憶化矩陣 DFS」定位後，再轉正為 `user` |

> *(附註：目前全庫 `100` 個 Variant 中仍有 `24` 個呈現 `0` 引用，涵蓋 `22` 個原有 `user` 預備變體如 `union-find_1/2`、`dijkstra_1/2`、`mst_1/2`、`bellman-ford_1`、`max-non-overlapping_1`、`path-sum_3`、`subarray-sum_1` 等，以及 `2` 個 `auto_added` 變體 `monotonic-stack/standard_2` 與 `graph/dfs_1`。第 5 節將盤點 `#388–#455` 可立刻活化的項目。)*

---

## 2. `solutions/misc/` 審查（聚焦 LC #316–#387 共 26 題）

LC `#316–#387` 的 `misc` 佔比進一步升至 **`52.0%`（`26/50`）**（前五個區間依序為 `23.5%` → `20.0%` → `8.0%` → `28.0%` → `46.0%`；全庫累計 `89/301`，佔 `29.6%`）。此區間同時是古典隨機演算法、位元運算、設計題與單純計數／數論題最密集的區段，另需嚴格修正 **`11` 題（`#349, #350, #352, #363, #380–#384, #386–#387`）誤用 `[[core|` 而非 `[[new|` 的格式回退**（導致 `devPreview` 失去註解）。

| 題號 | 題目（難度） | 解法核心（行數／標註形式） | 歸類與家族評估結論 |
| :---: | :--- | :--- | :--- |
| [#318](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/318.json) | Maximum Product of Word Lengths（Medium） | 26-bit 字母出現位元遮罩映射最大長度＋兩兩按位元 `&` 檢查（17 行，`new`） | **維持 `misc`**（領域特定位元遮罩壓縮） |
| [#319](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/319.json) | Bulb Switcher（Medium） | 奇數個因數等價於完全平方數，`math.isqrt(n)`（4 行，`new`） | **維持 `misc`**（純數論腦筋急轉彎） |
| [#324](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/324.json) | Wiggle Sort II（Medium） | 排序後兩半各自反序交叉填入偶／奇索引切片（9 行，`new`） | **維持 `misc`**（題目專屬切片重排；須拆 `nums[::2]`／`nums[1::2]` 鍵名） |
| [#326](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/326.json) | Power of Three（Easy） | 32 位有號整數最大 3 的冪次 `3^19 = 1162261467 % n == 0`（3 行，`new`） | **維持 `misc`**（特定整除技巧；不同於 `Power of Two` 的位元技巧） |
| [#328](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/328.json) | Odd Even Linked List（Medium） | 原地拆分為奇／偶鏈結串列後接回 `odd.next = even_head`（14 行，`new`） | **維持 `misc`**（原地奇偶鏈指標重接，非 `linked-list/basic` 刪併） |
| [#330](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/330.json) | Patching Array（Hard） | 維護未覆蓋最小正整數 `miss`，不足時倍增 `miss += miss`（13 行，`new`） | **維持 `misc`**（經典貪心區間覆蓋數學證明） |
| [#331](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/331.json) | Verify Preorder Serialization of a Binary Tree（Medium） | 樹節點出入度槽位計數 `slots`（非空 `+2`、每節點 `-1`）（10 行，`new`） | **維持 `misc`**（前序序列槽位驗證小巧計數） |
| [#335](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/335.json) | Self Crossing（Hard） | 螺旋路徑 `i-3`、`i-4`、`i-5` 三類幾何自交判定（11 行，`new`） | **維持 `misc`**（純計算幾何不變量；須修 `d[i - 1]..d[i - 5]` 鍵名） |
| [#338](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/338.json) | Counting Bits（Easy） | 右移 DP `dp[i] = dp[i >> 1] + (i & 1)`（6 行，`new`） | **待評估納入 `bit/tricks`**（若改寫為 `dp[i & (i - 1)] + 1` 可併入 Kernighan 家族，或維持現狀留 `misc`） |
| [#341](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/341.json) | Flatten Nested List Iterator（Medium） | 反序壓入顯式堆疊，於 `hasNext()` 惰性展開至頂端為整數（12 行，`new`） | **維持 `misc`**（特定嵌套迭代器惰性攤平設計） |
| [#342](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/342.json) | Power of Four（Easy） | `n > 0 and (n & (n - 1)) == 0 and (n & 0x55555555) != 0`（3 行，`new`） | **建議升格 `bit/tricks` (`tricks_2`)**（Brian Kernighan 家族成員） |
| [#343](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/343.json) | Integer Break（Medium） | 算幾不等式／數學拆解為盡可能多的 `3`（特判 `n <= 3` 與餘 `1`）（10 行，`new`） | **維持 `misc`**（純數論極值推導） |
| [#347](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/347.json) | Top K Frequent Elements（Medium） | `Counter`＋頻率桶排序由高到低取前 `k` 個元素（14 行，`new`） | **維持 `misc`**（桶計數 Top-K 應用） |
| [#349](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/349.json) | Intersection of Two Arrays（Easy） | `set(nums1)` 與 `set(nums2)` 集合交集（4 行，**誤用 `core`**） | **維持 `misc`**（基礎集合交集；改為 `[[new|`） |
| [#350](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/350.json) | Intersection of Two Arrays II（Easy） | `Counter` 計數較短陣列並於第二陣列遞減輸出（12 行，**誤用 `core`**） | **維持 `misc`**（基礎計數交集，不另建模板；改為 `[[new|`） |
| [#352](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/352.json) | Data Stream as Disjoint Intervals（Hard） | `bisect_left` 定位插入點並合併相鄰區間（23 行，**誤用 `core`**） | **維持 `misc`**（有狀態資料流設計題；改為 `[[new|`） |
| [#357](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/357.json) | Count Numbers with Unique Digits（Medium） | 排列計數公式 `9 * 9 * 8 * ...`（12 行，`new`） | **維持 `misc`**（`n <= 8` 下排列組合優於 Digit DP） |
| [#363](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/363.json) | Max Sum of Rectangle No Larger Than K（Hard） | 壓縮較小維度為 1D＋Kadane 快速路徑＋`bisect_left`/`insort`（44 行，**誤用 `core`**） | **維持 `misc`**（特定混合優化 Hard；改為 `[[new|` 並修正時間複雜度） |
| [#371](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/371.json) | Sum of Two Integers（Medium） | 32 位遮罩 `0xFFFFFFFF` 模擬半加器 `a ^ b` 與進位 `(a & b) << 1`（9 行，`new`） | **維持 `misc`**（特定補數加法器模擬） |
| [#380](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/380.json) | Insert Delete GetRandom O(1)（Medium） | 動態陣列＋雜湊索引＋尾端交換原地刪除（23 行，**誤用 `core`**） | **維持 `misc`**（與 `#381` 成對之隨機集合設計；改為 `[[new|`） |
| [#381](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/381.json) | Insert Delete GetRandom O(1) - Duplicates allowed（Hard） | 動態陣列＋`defaultdict(set)`＋先 `add` 後 `discard` 尾端交換刪除（24 行，**誤用 `core`**） | **維持 `misc`**（隨機設計 Hard；改為 `[[new|`） |
| [#382](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/382.json) | Linked List Random Node（Medium） | 單遍蓄水池抽樣 `random.randrange(scope) == 0`（15 行，**誤用 `core`**） | **維持 `misc`**（蓄水池抽樣僅 2 題且結構極簡；改為 `[[new|`） |
| [#383](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/383.json) | Ransom Note（Easy） | `Counter(magazine)` 遞減檢查字元足夠性（11 行，**誤用 `core`**） | **維持 `misc`**（基礎 `Counter` 計數比對；改為 `[[new|`） |
| [#384](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/384.json) | Shuffle an Array（Medium） | Fisher-Yates 由後往前等機率交換洗牌（12 行，**誤用 `core`**） | **維持 `misc`**（獨立洗牌演算法；改為 `[[new|`） |
| [#386](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/386.json) | Lexicographical Numbers（Medium） | `O(1)` 空間迭代模擬十叉樹前序步進（13 行，**誤用 `core`**） | **維持 `misc`**（雖有 `DFS`/`Trie` 標籤，但此 `O(1)` 空間迭代步進法屬題目特化技巧；改為 `[[new|`） |
| [#387](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/387.json) | First Unique Character in a String（Easy） | `Counter(s)` 後首次掃描尋找 `counts[ch] == 1`（8 行，**誤用 `core`**） | **維持 `misc`**（基礎 `Counter` 查表；改為 `[[new|`） |

### 2.1 三大潛在重複家族是否建模板評估

針對本區間浮現的三大重複群組，依據「**程式碼骨幹是否同構**」與「**教學遷移價值（ROI）**」嚴格評估如下：

1. **`bit/tricks`（XOR 抵銷／Lowbit 與 Kernighan 技巧）— 正式建議建置**：
   - 全庫 `misc` 已累積 `15` 題含 `Bit Manipulation` 標籤，扣除特定公式／模擬題（`#29, #67, #89, #137, #190, #318, #371`）後，仍有 **`7–8` 題高度同構**：`tricks_1.py`（XOR 抵銷／`x & -x`）覆蓋 `#136, #260, #268` 及即將出現的 `#389`；`tricks_2.py`（Brian Kernighan `n & (n - 1)`）覆蓋 `#191, #201, #231, #342`（及可選擇對齊的 `#338`）與後續 `#461`。建議優先採 `math/bit-tricks`（直接複用 [math.png](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/public/patterns/math.png)）或同步補齊 `bit.png` 後獨立為 `bit/tricks`。
2. **`hashmap/frequency`（`#242, #350, #383, #387` 等基礎計數）— 不建議獨立為模板**：
   - `#242`（`Counter(s) == Counter(t)`，6 行）、`#350`（較短陣列建 `Counter` 後逐個扣除，12 行）、`#383`（`Counter(magazine)` 扣減檢驗包含關係，11 行）與 `#387`（建立 `Counter(s)` 後第二次線性掃描找第一個計數為 1 者，8 行）皆直接呼叫 Python 標準庫 `collections.Counter`，代碼僅 6–12 行且迴圈與終止語義各異。若為 `Counter` 包裝一個「頻率計數」模板，無法展現像 `lookup_1`（互補查詢）或 `subarray-sum_1`（前綴和差值查詢）般的結構洞見，只會造成模板庫膨脹。建議**續留 `misc`**（未來可於前端對 `misc` 依 `officialTags` 的 `"Counting"` 篩選）。
3. **`randomized/reservoir`（`#380, #381, #382, #384`）— 不建議合併為單一模板**：
   - 此四題雖同掛 `"Randomized"` 標籤，實為**三種截然不同的演算法骨架**：`#380/#381` 是「動態陣列＋雜湊索引表＋尾端交換刪除」之資料結構設計（23–24 行）；`#382`（與即將到來的 `#398`）是「`1/scope` 蓄水池抽樣」（15 行）；`#384` 是「Fisher-Yates 原地洗牌」（12 行）。強行歸入單一 `randomized/reservoir` 會導致 `#380, #381, #384` 改寫密度突破 `0.75`，完全違背 DNA 對照學習原則；而蓄水池抽樣於經典前 500 題中僅佔 2 題（`#382, #398`），投資報酬率低。建議**四題皆續留 `misc`**。

---

## 3. Hard 與 Rating >= 2200 題目深度審查（LC #316–#387）

> [!NOTE]
> **Rating 覆蓋說明**：經查核 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)（收錄 `2656` 筆，題號範圍 `ID 746–4128`），LC `#316–#387` 所有解題 JSON 之 `rating` 皆為 `null`，故本節針對此區間**全部 `11` 題 Hard**（`#321, #327, #329, #330, #332, #335, #336, #352, #354, #363, #381`）逐題進行邏輯、複雜度、邊界條件與模板對齊深層檢驗。

| 題號 | 題目 | 套用模板（密度） | 正確性／複雜度／邊界檢查 | 審查發現與修正建議 |
| :---: | :--- | :--- | :--- | :--- |
| [#321](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/321.json) | Create Maximum Number | `monotonic-stack/standard_1` (`0.33`, 10/30) | **邏輯與邊界無誤，空間複雜度標記偏樂觀**：`drop = len(nums) - length` 配合單調遞減堆疊及 `stack[:length]` 精準處理 `length == 0` 與配額未耗盡情境；`a[i:] > b[j:]` 後綴比較正確打破同數字平手；切分界 `[max(0, k - n), min(k, m)]` 亦涵蓋單邊空陣列與 `k == m + n`（7 組測資）。時間 `O(k * (m + n + k^2))` 精確。 | **複雜度細修**：當陣列嚴格遞減且 `length < len(nums)` 時，`max_subsequence` 內的 `stack` 會暫存最多 `len(nums)` 個元素，實際峰值輔助空間為 **`O(m + n)`**（或 `O(max(m, n) + k)`），而非 JSON 所記 `O(k)`。 |
| [#327](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/327.json) | Count of Range Sum | `segment-tree/standard_1` (`0.16`, 9/55) | **無誤**：前綴和改寫 `p - upper <= prefix[l] <= p - lower` 後對 `{p, p - upper, p - lower}` 離散化，Python 任意精度整數安全涵蓋 `±2147483647` 邊界（7 組測資）；`_update` 葉節點改為 `+= value` 先查後更，精準避免空區間；時間／空間 `O(n log n)` / `O(n)` 精確。 | **對齊細節**：成功避開了 `#315` 的 `r` 撞名錯誤，但 `variableMapping` 仍遺漏 `SegmentTree` 內部參數（`data, node, l, r, left, right, mid, idx, value`）；另未依 `audit_250.md` 建置 `fenwick-tree`（BIT 實作更短小）。 |
| [#329](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/329.json) | Longest Increasing Path in a Matrix | `graph/dfs_2` (`0.13`, 2/15) | **無誤**：嚴格遞增邊 `matrix[nr][nc] > matrix[r][c]` 保證隱式圖必為 DAG，故無需 `visited` 即可使用 `@lru_cache(None)`；涵蓋 `1×1`、蛇形全圖 `3×3 -> 9` 與全相等矩陣 `[[5,5],[5,5]] -> 1` 共 6 組測資。時間／空間 `O(m * n)` 精確。 | **多處規範小瑕**：(1) 沿用被 `#329` 特化的 `dfs_2.py`；(2) `grid` 改名 `matrix` 時僅標註 `matrix[nr][nc] > matrix[r][c]` 而遺漏 `len(matrix)` 之 `[MOD]`；(3) `variableMapping` 出現 **`3` 個非識別字複合鍵**（`"rows, cols"`, `"dfs(r, c)"`, `"nr, nc"`）且漏 `dr, dc`。 |
| [#330](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/330.json) | Patching Array | `misc` (`0.85`, 11/13) | **無誤**：維護連續可達區間 `[1, miss - 1]`，遇 `nums[i] <= miss` 則擴為 `miss + nums[i]`，否則貪心補齊 `miss` 使上界倍增；測資涵蓋空陣列 `[]`、`[2], n=1`、`[1], n=1` 與上限 `n = 2147483647` 共 7 組。時間 `O(m + log n)`、空間 `O(1)` 精確。 | 品質良好（統一使用 `[[new|`、`variableMapping` 全單一識別字），續留 `misc`。 |
| [#332](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/hierholzer/332.json) | Reconstruct Itinerary | `graph/hierholzer_1` (`0.11`, 2/18) | **無誤**：`sorted(tickets, reverse=True)` 建置鄰接表使每次 `graph[node].pop()` `O(1)` 取出字典序最小目的地，天然支援重複機票（測資 #5 涵蓋 `["JFK","ATL"]` 兩張）與死胡同分支回退；時間 `O(E log E)`、空間 `O(E)` 精確（6 組測資）。 | **模板活化典範，僅鍵名微瑕**：`variableMapping` 使用 `"in_degree / out_degree"` 複合 `/` 鍵名，應拆分為 `in_degree` 與 `out_degree`（或統一標註省略說明）。 |
| [#335](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/335.json) | Self Crossing | `misc` (`0.45`, 5/11) | **無誤**：逆時針螺旋之三類幾何充要條件（`i >= 3` 垂直、`i >= 4` 共線重疊、`i >= 5` 外旋轉內旋跨線）經座標驗證完全精確；涵蓋長度 `< 4`、`[3,3,4,2,2]` 貼近不相交、遞增外旋、遞減內旋與三類自交共 9 組測資。時間 `O(n)`、空間 `O(1)` 精確。 | **鍵名微瑕**：`variableMapping` 含有範圍表達式非識別字鍵 `"d[i - 1]..d[i - 5]"`，應改為單一識別字如 `distance` 或拆開說明。 |
| [#336](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/336.json) | Palindrome Pairs | `hashmap/lookup_1` (`0.56`, 9/16) | **無誤**：預存 `{w: i}` 後對每個 `w` 枚舉切割 `k in range(len(w) + 1)`；`prefix` 回文查 `suffix[::-1]`，僅當 `k < len(w)` 且 `suffix` 回文才查 `prefix[::-1]`，精準避免整字反轉（`k = 0` vs `k = len(w)`）重複計算並天然涵蓋空字串 `""` 與 `["aa", "a"]`（6 組測資，`unordered`）。時間 `O(n * L^2)`、空間 `O(n * L)` 精確。 | **對齊瑕疵**：`variableMapping` 全數替換為解題變數（`words, word_to_idx, res, k, prefix, suffix, back, front`），完全省略原 `lookup_1.py` 鍵名（`nums, target, seen, complement`）。 |
| [#352](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/352.json) | Data Stream as Disjoint Intervals | `misc` (`0.22`, 5/23) | **無誤**：`bisect_left(self.intervals, [value, value])` 使左鄰 `start < value`、右鄰 `start >= value`，依序判斷已覆蓋、`merge_left & merge_right`、單側擴展或插入，且 `getIntervals()` 回傳 `[iv[:] for iv in self.intervals]` 淺拷貝防快照污染（3 組 `classCommands` 覆蓋重複插入與多區間縫合）。複雜度標記誠實標明 `O(log N) search + O(N) list update`。 | **標註格式回退**：屬 `misc` 卻誤用 `5` 處 `[[core|`（導致 `devPreview` 完全無 `# <- [NEW]` 註解），須改為 `[[new|`。 |
| [#354](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/354.json) | Russian Doll Envelopes | `dp/lis_2` (`0.17`, 2/12) | **無誤**：`key=lambda e: (e[0], -e[1])` 寬度升序、同寬度高度降序排序後對高度套用耐心排序 `bisect_left`，徹底防止同寬度信封互相嵌套；測資涵蓋全同 `[1,1]`、同寬度遞增與單元素共 7 組。時間 `O(n log n)`、空間 `O(n)` 精確。 | **Hard 模板複用典範**：僅 `2` 處標註（`0.17`）且 `variableMapping` 完整對齊 `lis_2.py` 四個原始鍵名（`nums, num, end_deck, idx`）。 |
| [#363](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/363.json) | Max Sum of Rectangle No Larger Than K | `misc` (`0.11`, 5/44) | **邏輯無誤，時間複雜度紀錄有誤**：沿 `min(m, n)` 枚舉雙界並以 Kadane 快速路徑剪枝（非空子陣列和最大值 `<= k` 時必為最優），否則以 `prefixes = [0]`＋先查 `bisect_left(prefixes, curr - k)` 後插入 `insort` 嚴格排除空子矩形；涵蓋全負、1×N、M×1 與負 `k` 共 7 組測資。 | **重要複雜度錯誤＋`core` 違規**：(1) Python `bisect.insort` 對一般 `list` 插入移位成本為 **`O(max(m, n))`**，內層迴圈實為 `O(max(m, n)^2)`，故最壞時間複雜度應為 **`O(min(m, n)^2 * max(m, n)^2)`**，而非 JSON 所宣稱的 `O(min^2 * max * log max)`（須使用 `SortedList` 平衡樹方能達此對數界）；(2) `misc` 誤用 `[[core|`。 |
| [#381](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/381.json) | Insert Delete GetRandom O(1) - Duplicates allowed | `misc` (`0.33`, 8/24) | **無誤**：`remove` 先將 `remove_idx` `add` 進 `val_to_indices[last_val]` 再 `discard(last_idx)`，嚴謹解決 `val == last_val` 且 `remove_idx == last_idx` 時不會殘留過期索引的經典陷阱；`if not self.val_to_indices.get(val): return False` 避免空鍵污染。測資涵蓋空刪、重複插刪至清空與負數（3 組 `classCommands` + `expectedStepSets`）。時間 `O(1)` 平均、空間 `O(n)` 精確。 | **標註格式回退**：邏輯無懈可擊，唯 `misc` 誤用 `8` 處 `[[core|`，須改為 `[[new|` 並同步 `devPreview`。 |

---

## 4. 模板對齊、標註紀律與 Schema 健康度（LC #316–#387）

### 4.1 跨里程碑量化指標對照

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`23.5%`) | `0.293` | `5.05` | `8` | `11` (`28.2%`) |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` (`30.0%`) |
| **LC #101–#150** | `50` | `46` | `4` (`8.0%`) | `0.308` | `5.00` | `9` | `16` (`34.8%`) |
| **LC #151–#224** | `50` | `36` | `14` (`28.0%`) | `0.377` | `5.61` | `4` | `16` (`44.4%`) |
| **LC #225–#315** | `50` | `27` | `23` (`46.0%`) | **`0.209`** | **`3.85`** | `6` | **`3` (`11.1%`)** |
| **LC #316–#387** | `50` | `24` | **`26` (`52.0%`)** | `0.334` | `5.21` | `1` | `8` (`33.3%`) |
| **全庫合計** | **`301`** | **`212`** | **`89` (`29.6%`)** | **`0.306`** | **`4.93`** | **`35`** | **`66` (`31.1%`)** |

### 4.2 標註紀律與高密度成因解析（LC #316–#387）

- **標註整體概況**：
  - 非 `misc` 之 `[[core|` 違規維持 `0`；全階段測資共 `324` 筆（每題 `3–10` 筆，平均 `6.48` 筆，6 題設計題各 3 筆 `classCommands`），無括號截斷缺陷。
  - 新增 `1` 題 `0` 標註佳作：[#322 Coin Change](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/322.json)（`0.00`, 0/8，與 `knapsack_1.py` 1-to-1 完全吻合）；低密度（`<= 0.20`）佳作包括 `#332`（`0.11`, 2/18）、`#329`（`0.13`, 2/15）、`#344`（`0.14`, 1/7）、`#327`（`0.16`, 9/55）、`#354`（`0.17`, 2/12）、`#378`（`0.19`, 4/21）。
- **密度回彈至 `0.334`（`8/24` 題 `> 0.40`）之原因分析**：
  1. **缺漏 0-1／排列背包變體導致膨脹**：[#377 Combination Sum IV](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/377.json) 高達 **`0.78`（7/9）**（本階段非 `misc` 最高），主因是將「計算排列數、內外層對調」的加法 DP 硬套於「求最少硬幣數」的 `knapsack_1.py`。
  2. **短碼大改寫或額外前置邏輯（合理高比例）**：`#316`（`0.62`, 8/13，在 `6` 行單調堆疊骨架上加入 `last_idx` 與 `in_stack`）、`#336`（`0.56`, 9/16，回文前後綴切割查詢）、`#372`（`0.56`, 9/16，模冪遞進拆解）、`#334`（`0.55`, 6/11，將 `lis_2` 展開為 `first, second` 純量 `O(1)` 空間）、`#368`（`0.45`, 9/20，LIS 附加 `prev` 回溯重建陣列）、`#345`（`0.43`, 6/14）、`#337`（`0.42`, 5/12，於後序遍歷擴展雙狀態 Tree DP）。
- **`misc` 標註標籤大面積回退（`11/26` 誤用 `[[core|`）**：
  - `#318–#347` 與 `#357, #371`（`15` 題）維持全庫 `#51` 以來約定的 `[[new|...]]`；但自 **`#349` 起（`#349, #350, #352, #363, #380, #381, #382, #383, #384, #386, #387`，共 `11` 題）** 大批退回 `[[core|...]]`，造成 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py#L29-L30) 產出的 `devPreview` 完全不顯示任何 `# <- [NEW]` 註解，且前端 [AnnotatedCode.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/AnnotatedCode.tsx#L48-L49) 將無模板之 `misc` 解題誤標為 `"Core Module"`。

### 4.3 `variableMapping`、組合資料夾與 Schema 健康度

1. **`variableMapping` 語系 100% 達標，但鍵名紀律與方向再現裂縫**：
   - **語系達標**：`50/50` 全數包含繁體中文說明。
   - **非識別字鍵名復發（`4` 題）**：[#324](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/324.json)（`nums[::2]`, `nums[1::2]`）、[#329](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/329.json)（`rows, cols`, `dfs(r, c)`, `nr, nc`）、[#332](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/hierholzer/332.json)（`in_degree / out_degree`）、[#335](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/335.json)（`d[i - 1]..d[i - 5]`）。
   - **模板變數缺失**：`#336`、`#327`、`#355`、`#373` 等非 `misc` 題目多以解題變數取代原模板 `variableMapping` 鍵名；另 `#344, #345` 保留 `height` 卻省略 `s`/`chars` 之獨立映射。
2. **組合模板資料夾**：本階段 `#316–#387` 未新增任何 `solutions/*+*` 組合題（全庫維持 `8` 題）。
3. **Schema 健康度**：`#316–#387` 的 **`50/50` 檔全數收斂為標準 17 欄位**、`0` 筆夾帶 `"contest"`、`devPreview` 100% 同步；全庫唯一殘餘 `"contest": null` 仍為 `#105–#149` 之 `12` 份舊檔。

---

## 5. 下一階段（LC #388–#447／推進至 #455）行動建議（P0 / P1 / P2）

接下來自 `#388` 起算的 `50` 題實作里程碑將推進至 **`LC #447`**（`#388–#447` 共 `60` 個題號，其中包含 `10` 題 `paid_only`：`#408, #411, #418, #422, #425, #426, #428, #431, #439, #444`；若繼續跨進 `#448–#455` 則再多 `8` 題且皆為免費演算法題）。此區間涵蓋 QuadTree、N-ary 樹、多層雙向鏈結串列、O(1) 雙向結構設計與經典 0-1 背包／網格 Flood-Fill，建議依以下優先級預先部署：

### 5.1 P0 — 進入 LC #388 前必補的驗證器升級與靜態防護

1. **擴充 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 支援 `#427, #429, #430` 新型 `Node` 介面**（註：`#428` 為 `paid_only` 將自動跳過）：
   - **避免共用 `class Node` 欄位衝突**：現行 `Node`（[L49-L56](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L49-L56)）僅含 `val, left, right, next, neighbors, random`。因 `#427`、`#429`、`#430` 皆以 `Node` 命名但建構子參數互斥，建議於驗證器定義專用類別並依測資旗標動態綁定 `ns["Node"]`（確保不影響既有 `#116, #117, #133, #138`）：
     - **`#427` Construct Quad Tree**：實作 `QuadNode(val, isLeaf, topLeft, topRight, bottomLeft, bottomRight)` 與 `quad_tree_to_list` 層序序列化（輸出 `[isLeaf, val]` 二元組並去除尾端 `null`，搭配 `quadTreeOutput: true`）。
     - **`#429` N-ary Tree Level Order Traversal**（亦為後續 `#559/#589/#590` 鋪路）：實作 `NaryNode(val=None, children=None)` 與 `list_to_nary_tree`（解析 LeetCode 以 `null` 分隔每層子節點群組之陣列如 `[1,null,3,2,4,null,5,6]`，搭配 `naryTreeInputs`）。
     - **`#430` Flatten a Multilevel Doubly Linked List**：實作 `MultiLevelNode(val, prev, next, child)` 與 `list_to_multilevel_dll`／`multilevel_dll_to_list`（除了比對攤平後節點值序，**務必驗證每個節點的 `prev` 雙向連結正確性及 `node.child is None`**）。
   - **已就緒可直接使用之特殊題型驗證**：**`#398` Random Pick Index** 與 **`#432` All O\`one Data Structure**（`getMaxKey`/`getMinKey` 同頻率多選一）可直接使用既有 `expectedStepSets`；**`#449` Serialize and Deserialize BST** 可直接使用 `codecTreeRoundTrip`；**`#450` Delete Node in a BST** 可用 `treeInputs` + `treeOutput` + `expectedAny`。
   - **順手小修**：將 `NestedInteger` 補入 `validate_solution.py` [L455](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L455) 頂層函式排除元組中，並在測資結束後重置動態注入的 `ns["isBadVersion"]`／`ns["guess"]`。
2. **補齊 `validate_solution.py` 靜態防護（連續三次審查未落地，嚴格列為 P0 阻斷項）**：
   - 將 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` 納入 `REQUIRED_FIELDS`，並禁止殘留 `"contest"` 鍵；
   - 強制驗證 `devPreview == build_dev_preview(annotatedCode)`；
   - 加入括號截斷檢查（禁止註解文字出現未配對 `[` 或尾端多餘 `]`）與組合資料夾字母序／`patternIds`/`templateVariant` 一致性檢查；
   - 嚴格檢查非 `misc` 與 `misc` 的 `variableMapping` 鍵名必須符合單一識別字正則 `^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*$`（攔截 `#324, #329, #332, #335` 復發）、值含非 ASCII 中文說明，且在 `misc` 出現 `[[core|` 時直接報錯或警告（阻斷 `#349–#387` 回退）。

### 5.2 P1 — 下一階段核心模板補齊與既有零使用模板活化

1. **必補高優先模板（直接對應 `#388–#455` 核心題目）**：
   - **`dp/knapsack` 補充 0-1 背包變體 [knapsack_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_2.py)**：對應 **`#416` Partition Equal Subset Sum**（以及後續 `#474, #494, #1049`），補齊與 `knapsack_1.py`（完全背包）的配對，採反向內層迴圈 `for x in range(target, item - 1, -1):`（可參考既有 [knapsack-01.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/knapsack-01.ts)），並評估是否另附計數／排列型 `knapsack_3.py` 以回補 `#377` 的 `0.78` 高改寫率。
   - **`graph/dfs` 補充 2D 網格 Flood-Fill [dfs_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dfs_3.py)**：對應 **`#417` Pacific Atlantic Water Flow**、**`#419` Battleships in a Board**（及後續 `#463, #695`，並可追溯重整 `#130, #200`），避免 `#417` 誤用無 `visited` 的 `dfs_2.py` 陷入等高環無限遞迴。
   - **`bit/tricks`（或 `math/bit-tricks`）**：收斂 `#136, #191, #201, #231, #260, #268, #342` 為 `tricks_1.py`（XOR 抵銷／`x & -x`）與 `tricks_2.py`（Kernighan `n & (n - 1)`），於開局立即接住 **`#389` Find the Difference**（及後續 `#461` Hamming Distance）。
2. **集中活化既有零使用 `user`／`auto_added` 模板**：
   - **`graph/dfs_1.py`**：由 `#399` Evaluate Division（含權重鄰接表 DFS）首度活化；
   - **`graph/dijkstra_1.py`**：可搭配邊界最小堆改寫應用於 Hard 題 **`#407` Trapping Rain Water II**；
   - **`interval/max-non-overlapping_1.py`**：將由 **`#435` Non-overlapping Intervals**（0 標註級別吻合）與 **`#452` Minimum Number of Arrows to Burst Balloons** 連續活化；
   - **`binary-tree/path-sum_3.py`**：將由 **`#437` Path Sum III**（前綴和＋雜湊表樹路徑）首度活化；
   - **其餘現成高契合對應**：`#402/#456`（`monotonic-stack/standard_1`）、`#410` Hard（`binary-search/solution-space_1`）、`#421`（`trie/standard_1` 0-1 Trie）、`#424/#438`（`sliding-window/variable_2`）、`#433`（`graph/bfs_2`）、`#442/#448`（`array/cyclic-sort_1`）、`#457`（`linked-list/slow-fast_2`）。
3. **觀察評估項目（依實際演進決定）**：
   - **`heap/k-way-merge_2.py`**：`#313, #355, #373` 已累積 3 題陣列索引型多路最小堆，建議補齊索引型 `k-way-merge_2`（與 `ListNode` 版 `k-way-merge_1` 區隔），順道準備後續 `#632`。
   - **`fenwick-tree/standard` & `dp/tree`**：可依 **`#406` Queue Reconstruction by Height**（樹狀陣列＋二分或排序插空）與後續樹形 DP 題組評估補齊，並同步回填 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `*(TODO)*` 與前端 [HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx) 分類對齊。

### 5.3 P2 — Registry 批次轉正與三階段累積衛生債清倉

- **批次轉正 `patterns/registry.json`**：將第 1.2 節確認就緒的 `19` 個 `auto_added` Pattern 與 `3` 個獨立 Variant（及更名／補註後的 `dp/linear`、`hashmap/lookup`、`dp/interval`）批次轉正為 `origin: "user"`；待補齊 `dfs_3.py` 後同步轉正 `graph/dfs`。
- **清理 `#316–#387` 本階段新債**：
  1. 將 `#349, #350, #352, #363, #380, #381, #382, #383, #384, #386, #387` 共 `11` 份 `misc` 解答的 `[[core|` 統一改回 `[[new|` 並重跑 `generate_index.py` 同步 `devPreview`；
  2. 修正 `#363` `complexity.time`（`insort` 為 `O(max(m, n))` 插入，最壞時間為 `O(min(m, n)^2 * max(m, n)^2)`）與 `#321` `complexity.space`（補充 `max_subsequence` 堆疊峰值 `O(m + n)`）；
  3. 修正 `#324, #329, #332, #335` 之 `4` 筆非識別字 `variableMapping` 鍵名，補齊 `#329` `len(matrix)` 之 `[[mod|` 標註、`#365` `x = y = target = 0` 除零防呆，並還原 `#336`（`lookup_1`）與 `#327`（`SegmentTree`）漏列的模板變數對照鍵。
- **清倉 `audit_250.md` 前置累積舊債（`#1–#315`）**：修復 `#76` 括號截斷；將 `#84/#85` 改指 `monotonic-stack/standard_2.py`；移除 `#105–#149` 共 `12` 檔 `"contest": null`；將 `#160..#210` 共 `8` 題英文 `variableMapping` 轉為繁體中文；修正 `#208`/`#295` `summary` 語氣、`#233` 冗餘標註、`#242` `[[core|`、`#301` 拆行過標、`#307` 複合 `/` 鍵名與 `#315` `r` 撞名。
