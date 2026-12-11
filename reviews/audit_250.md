# AlgorithmicDNA 250 題里程碑品質審查報告（LC #1–#315，聚焦 #225–#315）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `250` 題、共 `251` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 316`；`skipped` 共 `65` 題，其中 `#225–#315` 新增 `41` 題跳題含 `40` 題 `paid_only` 與 `1` 題 `non_algorithm:Database` `#262`；全庫累計 `48` 題 `paid_only`、`13` 題 `Database`、`4` 題 `Shell`；`failed = {}`）
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `59` 個 Pattern（`37` 個 `user`、`22` 個 `auto_added`）、`98` 個 Variant（`66` 個 `user`、`32` 個 `auto_added`）；本階段新增 `5` 個 `auto_added` Pattern 與 `1` 個獨立 Variant（共 `7` 支新模板 `.py` 檔案）
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`251/251` 全數 `[PASS]`；`devPreview` 同步率 `100%`（`251/251`）；非 `misc`（`188` 份）之 `[[core|` 數量維持 `0`；全庫嚴格維持唯讀審查，未改動 `patterns/`、`solutions/`、`scripts/` 或 `progress.json`

> [!NOTE]
> **`audit_200.md` 追蹤摘要**：
> - **已落地項目**：
>   1. **驗證器功能全面升級**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已實作 `treeNodeLookupArgs`／`treeNodeValOutput`（[L432-L433](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L432-L433)、[L486-L496](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L486-L496)、[L517-L518](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L517-L518)，用於 `#235, #236`）、`linkedListTargetNode`（[L453-L462](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L453-L462)、[L509-L510](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L509-L510)，用於 `#237`）、`badVersion`（[L503-L505](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L503-L505)，用於 `#278`）、`constructorIteratorArgs`（[L338-L364](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L338-L364)、[L500-L501](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L500-L501)，用於 `#284`）以及 `codecTreeRoundTrip`（[L370-L381](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L370-L381)，建立兩組獨立 `Codec()` 實例進行無狀態往返驗證，用於 `#297`）。
>   2. **前瞻模板大量落地**：如期補齊 `dp/digit`（`#233`）、`monotonic-queue/standard`（`#239`）、`dp/interval_2`（`#241, #312`）、`dp/knapsack`（`#279`）、`heap/two-heaps`（`#295`），並額外建立 `prefix-sum/range-sum`（`#303, #304`）；同時首度活化既有零使用 `user` 模板 `binary-tree/lca_1.py`（`#235, #236`）、`dp/lis_2.py`（`#300`）與 `segment-tree/standard_1.py`（`#307, #315`）。
>   3. **`variableMapping` 繁中化與標註密度大改善**：LC `#225–#315` 達成 **`50/50`（100%）繁體中文 `variableMapping`**（`0` 筆純英文值），且非 `misc` 平均標註密度由 `#151–#224` 的 `0.377` 顯著回落至 **`0.209`**。
>   4. **`fetch_problem.py` 跨牆順暢**：順利跨越 `#243–#256` 連續 14 題 `paid_only` 與本區間合計 `41` 題跳題。
> - **未落地項目（累積債務）**：
>   1. **靜態防護未加入 `validate_solution.py`**：`REQUIRED_FIELDS` 仍僅含 12 欄，尚未強制檢查 `devPreview`、未閉合 `[` 截斷、`variableMapping` 複合 `/` 鍵名、組合資料夾字母序或純英文 `variableMapping`；導致 `#76` 截斷仍存、且 `#307` 再度出現 3 個複合 `/` 鍵名。
>   2. **長期結構缺口仍未補齊**：`graph/dfs`（含 2D Grid Flood-Fill）自 `audit_150.md` 延宕至今；`bit/tricks` 尚未建立（`#136, #191, #201, #231, #260, #268` 已全數到位）；`dp/interval` 僅以新增 `interval_2.py` 因應而未對調拆分 `#87`；`dp/linear` 與 `hashmap/lookup` 尚未更名。
>   3. **Registry 轉正與舊題清理未執行**：原有 `17` 個 `auto_added` Pattern 與 `3` 個獨立 Variant 連同本階段新增項目累積至 **`22` 個 Pattern／`32` 個 Variant** 仍待轉正；`#76`、`#84/#85`（仍指 `standard_1.py`）、`#105–#149`（12 檔 `"contest": null`）、`#160..#210`（8 檔英文 `variableMapping`）、`#208`（`summary`「建議收錄」）及 `#166` 等舊債皆維持原狀。

---

## 1. `auto_added` Pattern／Variant 新增與跨里程碑總體審查

### 1.1 LC #225–#315 新增模板審查（5 Pattern、7 支 `.py` 檔案）

本階段在 `#225–#315` 共新增 **`5` 個 `auto_added` Pattern** 並於既有 `dp/interval` 新增 **`1` 個 Variant**（共 `7` 支新 `.py` 檔案），精準接住本區間全部 5 類新題型且幾乎達成零改寫復用：

| Pattern / Variant | 覆蓋題目（標註密度） | Cheetsheet／專案風格一致性 | 審查發現與處置建議 |
| :--- | :--- | :---: | :--- |
| `dp/digit` → [digit_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/digit_1.py) | [#233](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/233.json) (`0.14`, 2/14) | **良好** | 填補 [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L247-L249) `Digit DP *(TODO)*`；以 Python 3.9+ 型別註解搭配 `@lru_cache(None)` 實作 `dfs(pos, cnt, tight)`，比舊版 [digit-dp.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/digit-dp.ts) 更簡潔易讀。**細節兩點**：(1) `#233` 程式碼與 `digit_1.py` 完全一致卻殘留 2 條 `[NEW]/[MOD]` 標註，應清為 `0` 標註；(2) 目前直接計算 `d == 1` 且省略 `is_started`，未來遇 `#357`／`#902`／`#1012` 須再加 `is_started`（前導零）旗標。**建議轉正 (`user`)** |
| `monotonic-queue/standard` → [standard_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/monotonic-queue/standard_1.py) | [#239](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/239.json) (**`0.00`**, 0/14) | **良好（缺前端映射）** | 採 `deque` 儲存索引並以 `nums[dq[-1]] <= num` 嚴格遞減彈尾、以 `dq[0] <= i - k` 移除過期隊首，較 [sliding-window-max.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/monotonic-stack/sliding-window-max.ts) 更精煉（相等時淘汰較舊索引）；`#239` 達成 1-to-1 `0` 標註。**前端整合缺口**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1058) 使用新分類 `"Monotonic Queue"`，但 [HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx#L84) 僅認 `"Monotonic Stack & Queue"`，且 [public/patterns/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/public/patterns) 尚未放置 `monotonic-queue.png`（[Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L1612) 亦缺單調佇列章節）。**補齊分類對齊後轉正 (`user`)** |
| `dp/interval` → [interval_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/interval_2.py) | [#241](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/241.json) (`0.12`, 3/24)、[#312](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/312.json) (`0.24`, 4/17) | **良好（職責順序倒置）** | 通用 `[left, right]` `@lru_cache(None)` 區間切分骨架極佳，一舉低密度覆蓋 `#241` 與 Hard 題 `#312`。惟 `audit_200.md` 原建議將通用 `[left, right]` 設為 `interval_1.py`、將 `#87` 專用雙字串移為 `interval_2.py`，實際執行時保留了 [interval_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/interval_1.py) 而將通用版放於 `interval_2.py`。若不調換檔名（避免回溯改動 `#87, #95, #96`），至少應於 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L949-L968) 明註 `interval_1` 為雙字串／長度型、`interval_2` 為通用 `[left, right]` 型（注意 `left > right -> 0` 最契合 `k` 不重疊切分如 `#241, #312`，MCM 型題目仍須調整為 `left == right`）。**明確命名後轉正 (`user`)** |
| `dp/knapsack` → [knapsack_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_1.py) | [#279](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/279.json) (`0.22`, 2/9) | **極佳（待補 0-1 變體）** | 填補 Cheetsheet `Knapsack *(TODO)*`，與 [coin-change.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/coin-change.ts) 一致採用 9 行極簡正向迴圈完全背包最小計數模板（`complete_knapsack_min(items, target)`），完全無抽象回呼，將直接無縫支援 `#322 Coin Change`。惟 Pattern 名稱已寫為 `"Knapsack DP (Complete / 0-1 Knapsack)"`，後續須補齊 `knapsack_2.py`（反向迴圈 0-1 背包）方能名實相符。**建議直接轉正 (`user`)** |
| `heap/two-heaps` → [two-heaps_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/heap/two-heaps_1.py) | [#295](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/two-heaps/295.json) (**`0.00`**, 0/14) | **極佳** | 填補 Cheetsheet `Priority Queue (Heap) *(TODO)*`；以 `small`（取負值模擬最大堆）與 `large`（最小堆）搭配 `heapq.heappushpop` 同步維持數量不變量 `len(small) == len(large)` 或 `len(large) + 1`，全段僅 18 行且達 1-to-1 `0` 標註覆蓋 Hard 題 `#295`（未來 `#480 Sliding Window Median` 亦可延伸）。**建議直接轉正 (`user`)** |
| `prefix-sum/range-sum` → [range-sum_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/prefix-sum/range-sum_1.py), [range-sum_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/prefix-sum/range-sum_2.py) | [#303](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/303.json) (**`0.00`**, 0/7)、[#304](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/304.json) (**`0.00`**, 0/19) | **極佳** | 延續 [prefix-sum-1d.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/prefix-sum/prefix-sum-1d.ts) 與 `P[0] = 0` 哨兵風格，提供純類別版 `NumArray`（1D）與 `NumMatrix`（2D 排容原理 `(m+1)×(n+1)` 補零邊界），兩題皆為 `0` 標註；與原有的點對前綴頻率查詢 `prefix-sum/subarray-sum_1.py` 完美互補（唯一小提醒：`NumMatrix.__init__` 預設 `matrix` 非空，符合 LC #304 約束）。**建議直接轉正 (`user`)** |

### 1.2 全庫既有 `auto_added` 項目複查更新（共 22 Pattern、32 Variant）

相較於 `audit_200.md` 時的 `17` 個 Pattern／`25` 個 Variant，本階段除了上述 `5` 個新 Pattern（`6` 個 Variant）與 `dp/interval_2` 外，多項既有 `auto_added` 模板再次獲得實戰複用驗證：
- `stack/matching_1` 複用於 `#227`（`0.40`）；`two-pointers/same-direction_1` 複用於 `#283`（`0.29`）；`dp/state-machine_1` 複用於 `#309`（`0.27`）；`dp/interval_2` 複用於 `#241`（`0.12`）與 `#312`（`0.24`）。
- 全庫 `22` 個 `auto_added` Pattern 與 `3` 個獨立 `auto_added` Variant（`variable_2`, `variable_3`, `monotonic-stack/standard_2`）中，除 `monotonic-stack/standard_2` 因 `#84/#85` 尚未改指而維持 `0` 引用外，其餘均已證明穩定通用性，應於第 5 節排程**一次批次轉正為 `origin: "user"`**。

---

## 2. `solutions/misc/` 審查（聚焦 LC #225–#315 共 23 題）

LC `#225–#315` 的 `misc` 佔比攀升至 **`46.0%`（`23/50`）**（前四個區間依序為 `23.5%` → `20.0%` → `8.0%` → `28.0%`；全庫累計 `63/251`，佔 `25.1%`）。逐一檢視全部 `23` 題後，主因是 LC `#225–#315` 集中出現大量初等數論（醜數、數根）、位元運算、博弈論、類別包裝模擬及特定資料結構技巧（且全區間 `22/23` 皆採 `[[new|...]]`、`僅 #242` 誤用 `[[core|...]]`，`variableMapping` 則達成 `23/23` 繁體中文）。

| 題號 | 題目（難度） | 解法核心（行數） | 歸類結論與原因 |
| :---: | :--- | :--- | :--- |
| [#225](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/225.json) | Implement Stack using Queues（Easy） | 單佇列 `push` 後輪轉 `len(q) - 1` 次（14 行） | **維持 `misc`**（Ad-hoc 介面模擬，無跨題共通骨架） |
| [#228](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/228.json) | Summary Ranges（Easy） | 單趟雙指標分組掃描輸出區間字串（15 行） | **維持 `misc`**（Ad-hoc 陣列區間格式化） |
| [#229](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/229.json) | Majority Element II（Medium） | 雙候選 Boyer-Moore 投票＋二次計數驗證（20 行） | **維持 `misc`**（與 `#169` 成對，全庫僅 2 題且細節差異大，ROI 低） |
| [#231](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/231.json) | Power of Two（Easy） | `n > 0 and (n & (n - 1)) == 0`（3 行） | **建議升格 `bit/tricks` (`tricks_2`)**（Brian Kernighan 家族成員） |
| [#232](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/232.json) | Implement Queue using Stacks（Easy） | 雙堆疊惰性轉移均攤 `O(1)`（18 行） | **維持 `misc`**（與 `#225`、`#155`、`#284` 皆為獨立設計小題，無共通代碼） |
| [#237](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/237.json) | Delete Node in a Linked List（Medium） | `node.val = node.next.val; node.next = node.next.next`（4 行） | **維持 `misc`**（腦筋急轉彎型原地覆寫，與 `linked-list/basic` 無關） |
| [#238](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/238.json) | Product of Array Except Self（Medium） | 左右前／後綴乘積兩趟寫入輸出陣列（13 行） | **維持 `misc`**（特定無除法乘積技巧，與 `prefix-sum/*` 結構不同） |
| [#240](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/240.json) | Search a 2D Matrix II（Medium） | 右上角階梯狀單調排除搜尋 `O(m + n)`（13 行） | **維持 `misc`**（特殊行列單調矩陣性質，非通用二分或 BFS/DFS） |
| [#242](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json) | Valid Anagram（Easy） | `Counter(s) == Counter(t)`（6 行） | **維持 `misc`**（基礎頻率比對；須將 `[[core|` 改為 `[[new|`） |
| [#258](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/258.json) | Add Digits（Easy） | 數根公式 `0 if num == 0 else 1 + (num - 1) % 9`（3 行） | **維持 `misc`**（初等數論同餘性質） |
| [#260](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/260.json) | Single Number III（Medium） | XOR 全體得 `a^b` 後取 `lowbit = xor_all & -xor_all` 分組（13 行） | **建議升格 `bit/tricks` (`tricks_1`)**（XOR 抵銷／lowbit 家族核心題） |
| [#263](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/263.json) | Ugly Number（Easy） | 對 `(2, 3, 5)` 連續試除檢查餘數是否為 1（8 行） | **維持 `misc`**（領域特定質因數檢查） |
| [#264](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/264.json) | Ugly Number II（Medium） | 三指標 `(p2, p3, p5)` 合併 DP（14 行） | **維持 `misc`**（固定 3 路常數指標合併，與 `#313` 成對） |
| [#268](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/268.json) | Missing Number（Easy） | `res = len(nums)` 與索引／元素同步 XOR（6 行） | **建議升格 `bit/tricks` (`tricks_1`)**（與 `#136, #260` 同屬 XOR 抵銷家族） |
| [#273](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/273.json) | Integer to English Words（Hard） | 每 3 位切塊＋查表遞迴拼接（27 行） | **維持 `misc`**（領域特定英文進位字串模擬） |
| [#274](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/274.json) | H-Index（Medium） | 計數桶 `buckets[min(c, n)]` 由高到低累加（12 行） | **維持 `misc`**（特定桶計數排序應用） |
| [#284](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/284.json) | Peeking Iterator（Medium） | 單元素前瞻快取 `_has_next` / `_next` 包裝（14 行） | **維持 `misc`**（特定 Iterator 包裝設計） |
| [#289](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/289.json) | Game of Life（Medium） | 原地 2-bit 狀態編碼與右移還原（18 行） | **維持 `misc`**（元胞自動機位元狀態編碼模擬） |
| [#290](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/290.json) | Word Pattern（Easy） | `p_to_w` / `w_to_p` 雙向雙射雜湊表（13 行） | **維持 `misc`**（與 `#205` 成對，僅 2 題且結構短小，暫不另建模板） |
| [#292](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/292.json) | Nim Game（Easy） | 巴什博弈 `n % 4 != 0`（3 行） | **維持 `misc`**（組合博弈數學定理） |
| [#299](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/299.json) | Bulls and Cows（Medium） | 長度 10 淨餘量計數陣列單趟統計（18 行） | **維持 `misc`**（題目專屬淨餘量計數模擬） |
| [#306](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/306.json) | Additive Number（Medium） | 枚舉前兩數切分點＋確定性字串驗證（23 行） | **維持 `misc`**（非遞迴回溯，為確定性前綴枚舉驗證） |
| [#313](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/313.json) | Super Ugly Number（Medium） | 大小為 `k` 之最小堆積＋`heapreplace` 合併質數流（13 行） | **暫留 `misc`**（概念與 `heap/k-way-merge` 相近，但 `k-way-merge_1.py` 專指 `ListNode` 合併；待 `#373/#378` 後再一併評估是否擴充 `k-way-merge_2`） |

- **Bit Manipulation 專項升格評估（正式建議拆出 `bit/tricks`）**：
  - `audit_200.md` 所預告的目標題組已全數完成，目前 `misc` 中已累積 **`6` 題高同質性位元技巧題**，且進入 `#316–#385` 後緊接著還會有 `#338 Counting Bits`、`#342 Power of Four`、`#389 Find the Difference`：
    1. **Variant 1 — XOR 抵銷與 Lowbit 分組（`tricks_1.py`）**：覆蓋 [#136](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/136.json)、[#268](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/268.json)、[#260](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/260.json) 及後續 `#389`（以 `xor_all ^= x` 抵銷成對元素，並可透過 `xor_all & -xor_all` 抽出最低相異位元）。
    2. **Variant 2 — Brian Kernighan 清除最低位 1（`tricks_2.py`）**：覆蓋 [#191](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/191.json)、[#201](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/201.json)、[#231](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/231.json) 及後續 `#338`、`#342`（反覆或單次執行 `n & (n - 1)` 消除最低位 `1`）。
    3. **續留 `misc` 者**：`#89`（格雷碼公式）、`#137`（模 3 狀態機 `ones, twos`）、`#190`（32 位固定反轉）及後續 `#318`／`#371` 各自邏輯獨立，應續留 `misc`。
  - **命名與前端資源權衡**：若獨立為 `bit/tricks`（`"category": "Bit Manipulation"`），須同步在 `public/patterns/` 補 `bit.png` 並更新 [HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx)／[i18n.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/i18n.ts)；若歸為 `math/bit-tricks`（`"category": "Math"`）則可直接複用現有 [math.png](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/public/patterns/math.png)。
- **反向檢討（非 `misc` 邊界案例）**：[#227 Basic Calculator II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/227.json) 歸入 `stack/matching_1.py`（密度 `0.40`, 8/20），雖無括號配對而係四則運算優先序堆疊，但因全庫 `stack/` 僅此一模板且改寫密度未逾 `0.40`，維持現狀尚屬合理，無須如 `#166` 般降入 `misc`。

---

## 3. Hard 與 Rating >= 2200 題目深度審查（LC #225–#315）

> [!NOTE]
> **Rating 覆蓋說明**：經核對 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)（共 `2656` 筆，收錄範圍 `ID 746–4128`，不存在 `<= 385` 之紀錄），LC `#225–#315` 所有解題 JSON 之 `rating` 皆為 `null`，故本節針對此區間**全部 `9` 題 Hard**（`#233, #239, #273, #282, #295, #297, #301, #312, #315`）逐題進行深層檢驗。

| 題號 | 題目 | 套用模板（密度） | 正確性／複雜度／邊界檢查 | 審查發現與建議 |
| :---: | :--- | :--- | :--- | :--- |
| [#233](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/233.json) | Number of Digit One | `dp/digit_1` (`0.14`, 2/14) | **無誤**：`digits = str(n)` 與 `dfs(pos, cnt, tight)` 完美涵蓋 `n = 0`（回 `0`）、`1`（回 `1`）、`10`、`100`、`999` 與 `10^9`（`900000001`）等 7 組測資；前導零不影響計數，無須 `is_started`；時間／空間 `O((log n)^2)` 精確 | **殘餘標註**：程式碼與 [digit_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/digit_1.py) 逐字相同，卻將 `return cnt` 與 `total += dfs(...)` 標為 `[NEW]`/`[MOD]`，應移除改為 `0` 標註 |
| [#239](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/239.json) | Sliding Window Maximum | `monotonic-queue/standard_1` (**`0.00`**, 0/14) | **無誤**：`dq[0] <= i - k` 準確踢出過期視窗首端，`nums[dq[-1]] <= num` 嚴格遞減彈尾保留最新最大索引；測資涵蓋 `k = 1`、單元素、嚴格遞減、全重複與負數共 8 組。時間 `O(n)`、空間 `O(k)` 精確 | **Hard 滿分典範**：與模板 1-to-1 零標註完全對齊，`variableMapping` 清晰完整 |
| [#273](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/273.json) | Integer to English Words | `misc` (`0.26`, 7/27) | **無誤**：特判 `0 -> "Zero"`，三位一組切塊跳過 `chunk == 0`（正確處理 `1000000 -> "One Million"` 與 `1000010 -> "One Million Ten"`），`helper(n)` 回傳單字列表統一以 `" ".join(parts)` 拼接徹底杜絕多餘空白，涵蓋上限 `2147483647` 共 9 組測資。時間／空間 `O(1)` 正確 | 結構優雅乾淨，無冗餘分割；若要挑剔僅 `parts = chunk_words + parts`（最多 4 輪為 `O(1)`）與題解品質俱佳 |
| [#282](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/282.json) | Expression Add Operators | `backtracking/combination_1` (`0.30`, 9/30) | **無誤**：`if end > index and num[index] == "0": break` 允許單獨 `"0"` 而禁止多數位前導零（驗證 `"105"`、`"00"`）；`index == 0` 不加前導運算子；乘法透過 `curr_val - prev_val + prev_val * val` 與 `prev_val * val` 精確處理運算子優先權與連乘（含 `"1234" -> 25`）；7 組測資全過。時間 `O(n * 4^n)`、空間 `O(n)` 精確 | 難度高卻能僅用 `0.30` 密度精準銜接 `combination_1`；僅註解提及模板 `k` 而 `variableMapping` 未列 `k`（屬微小細節） |
| [#295](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/two-heaps/295.json) | Find Median from Data Stream | `heap/two-heaps_1` (**`0.00`**, 0/14) | **無誤**：`heappushpop` 單步完成跨堆交換與平衡（等長先入 `large` 彈最小進 `small`，不等長先入 `small` 彈最大進 `large`），確保 `len(small) == len(large)` 或 `+1` 且 `-small[0] <= large[0]`；測資涵蓋全負數、重複值與混合正負數（`classCommands` 4 組）。時間 `O(log n)` / `O(1)`、空間 `O(n)` 精確 | **細節提醒**：`summary` 開頭殘留未來式措辭「建議新增 heap/two-heaps 模板」，應比照 `#208` 清理為既成事實描述 |
| [#297](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/297.json) | Serialize and Deserialize Binary Tree | `binary-tree/dfs_2` (`0.17`, 4/23) | **無誤**：前序序列化對空節點寫 `"#"` 保留唯一結構，反序列化以 `iter(data.split(","))` 依相同前序重建；空樹 `[]` 編為 `"#"` 後 `build()` 讀取 `"#"` 正確回傳 `None`；6 組測資經 `codecTreeRoundTrip` 以兩組獨立 `Codec()` 實例驗證無狀態往返，含負數 `-1000` 與全左／全右偏斜樹。時間／空間 `O(n)` 正確 | 完美示範如何低密度（`0.17`）複用 `dfs_2` 並透過新增的 `codecTreeRoundTrip` 驗證無狀態性 |
| [#301](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/301.json) | Remove Invalid Parentheses | `graph/bfs_2` (`0.65`, 17/26) | **無誤**：層序 BFS 遇首層合法即 `return valid` 保證最少刪除；`visited = {s}` 防止重複展開；`ch not in "()" or (i > 0 and node[i] == node[i - 1])` 同字元連續剪枝具數學等價性（不會漏刪含夾雜字母之不同位置括號如 `"(a("`）；`""` 與 `"((("` 皆正確回 `[""]`（8 組測資）。時間／空間 `O(n * 2^n)` 正確 | **過度標註＋鍵名瑕疵**：`is_valid` 輔助函式 `8` 行被逐行拆標 `8` 個 `[NEW]` 導致密度飆高至 `0.65`（全區間非 `misc` 最高），應合併為語義區塊；另 `variableMapping` 將模板變數 `src` 放進 `"s"` 值內且略去 `n, graph` |
| [#312](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/312.json) | Burst Balloons | `dp/interval_2` (`0.24`, 4/17) | **無誤**：兩端補 `1` 形成 `arr = [1] + nums + [1]` 並查詢 `dfs(1, len(nums))`，逆向枚舉區間內「最後戳破」氣球 `k` 使 `[left, k-1]` 與 `[k+1, right]` 完全獨立，`arr[left-1] * arr[k] * arr[right+1]` 精確無誤；6 組測資含全零 `[0,0,0]` 與單元素 `[5]`。時間 `O(n^3)`、空間 `O(n^2)` 正確 | 完美展現 `interval_2.py` 的教學價值（僅 `4` 處標註即清晰點出虛擬邊界與最後戳破轉移） |
| [#315](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/315.json) | Count of Smaller Numbers After Self | `segment-tree/standard_1` (`0.17`, 8/48) | **無誤**：離散化去重排序後建立頻率線段樹，由右向左查詢 `[0, r - 1]` 並單點累加 `_update`（葉節點改 `+= value`）；`r == 0` 時 `_query(0, -1)` 因 `right < l` 自動回傳 `0` 無需特判；單元素、全重複與負數等 8 組測資全過。時間 `O(n log n)`、空間 `O(n)` 精確 | **對齊小瑕**：`variableMapping` 漏掉 `SegmentTree` 模板本身參數（`data, node, left, right, l, idx, value`），且將 `"r"` 定義為離散化排名，與 `_query`/`_update` 的區間右界 `r` 撞名 |

---

## 4. 模板對齊、標註紀律、組合資料夾與 Schema 健康度（LC #225–#315）

### 4.1 跨里程碑量化指標對照

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`23.5%`) | `0.293` | `5.05` | `8` | `11` |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` |
| **LC #101–#150** | `50` | `46` | `4` (`8.0%`) | `0.308` | `5.00` | `9` | `16` |
| **LC #151–#224** | `50` | `36` | `14` (`28.0%`) | `0.377` | `5.61` | `4` | `16` (`44.4%`) |
| **LC #225–#315** | `50` | `27` | **`23` (`46.0%`)** | **`0.209`** | **`3.85`** | `6` | **`3` (`11.1%`)** |
| **全庫合計** | **`251`** | **`188`** | **`63` (`25.1%`)** | **`0.302`** | **`4.90`** | **`34`** | **`58` (`30.9%`)** |

### 4.2 標註紀律與指標變化解讀（LC #225–#315）

- **標註紀律顯著好轉**：
  - 非 `misc` 之 `[[core|` 違規維持 `0`；全階段測資共 `329` 筆（每題 `4–9` 筆，平均 `6.58` 筆），`0` 筆括號截斷缺陷。
  - 新增 **`6` 題 `0` 標註佳作**：[#236](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/lca/236.json)、[#239](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/239.json)、[#295](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/two-heaps/295.json)、[#300](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/300.json)、[#303](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/303.json)、[#304](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/304.json)；另有極低密度精品 `#307`（`0.08`, 3/37）、`#226`（`0.09`, 1/11）、`#241`（`0.12`, 3/24）、`#297`（`0.17`, 4/23）、`#315`（`0.17`, 8/48）。
  - 密度 `> 0.40` 比例由前段的 `44.4%`（`16/36`）大幅降至 **`11.1%`（僅 `3/27`）**：[#301](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/301.json)（`0.65`）、[#287](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/287.json)（`0.54`, 7/13，將指針物件跳轉改為陣列隱式索引 `nums[slow]` 之合理短碼改寫）、[#310](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/310.json)（`0.48`, 11/23，有向拓撲改為無向逐層剝葉法）。
- **結構性提醒**：`0.209` 創新低一方面歸功於 `6` 項精準新模板與既有線段樹／LCA／LIS 完美契合（無須硬套），另一方面亦因 `misc` 佔比達 `46.0%`（過濾掉多位元／模擬題），加上 `SegmentTree` 類別行數較長（`37–48` 行）拉低分母；整體而言模板匹配成熟度已明顯優於前階段，唯 `#301` 仍出現「輔助函式逐行標 `[NEW]`」的舊習慣，而 `misc` 內的 `#242` 則誤用 `[[core|`（其餘 `22` 題皆統一用 `[[new|`）。

### 4.3 `variableMapping`、組合資料夾與 Schema 健康度

1. **`variableMapping` 繁中化完全達標（`50/50`）**：`#225–#315` 全部 `50` 份解題 JSON 的每一個 `variableMapping` 欄位值皆包含完整繁體中文說明，徹底扭轉 `#151–#224` 曾出現 `8/36` 純英文回退的問題。
2. **複合鍵名偶發再起（`1` 題）**：僅 [#307](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/307.json) 出現三個複合鍵名 `"l / r"`、`"left / right"`、`"idx / value"`（因 `SegmentTree` 不同方法共用參數名而合併撰寫），其餘 `49/50` 皆嚴守單一識別字鍵名；另 `#315` 遺漏內部方法模板變數並使 `r` 撞名。
3. **組合模板資料夾檢查**：LC `#225–#315` 新增 `1` 題組合題 [#234](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list-reverse+linked-list-slow-fast/234.json)（`0.29`, 6/21），目錄名 `linked-list-reverse+linked-list-slow-fast` 嚴格符合字母序（`linked-list-reverse` < `linked-list-slow-fast`），且 `patternIds`（`["linked-list/reverse", "linked-list/slow-fast"]`）與 `templateVariant`（`["patterns/linked-list/reverse_1.py", "patterns/linked-list/slow-fast_1.py"]`）順序 100% 一致。
4. **Schema 健康度**：`#225–#315` 的 **`50/50` 檔全數收斂為標準 17 欄位**、`0` 筆夾帶 `"contest"`、`devPreview` 100% 同步；全庫唯一殘餘 `"contest": null` 仍為 `#105–#149` 區間的 `12` 份舊檔。

---

## 5. 下一階段（LC #316–#385，實際推進至約 #387）行動建議（P0 / P1 / P2）

接下來 `#316–#385` 共 `70` 個題號中包含 **`22` 題 `paid_only`**（`#317, #320, #323, #325, #333, #339, #340, #346, #348, #351, #353, #356, #358–#362, #364, #366, #369, #370, #379`，最大連跳僅 `4` 題），可實做 `48` 題，加上 `#386, #387` 後達成 `300` 題里程碑。此區間涵蓋多道互動 API、嵌套類別與隨機性驗證題，建議依以下優先級預先部署：

### 5.1 P0 — 進入 LC #316 前必補的驗證器升級與靜態防護

1. **擴充 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 以涵蓋 `#316–#385` 新型介面題**：
   - **`NestedInteger` 類別與往返序列化（`#341` Flatten Nested List Iterator、`#385` Mini Parser）**：目前執行命名空間 `ns` 僅有 `ListNode`/`TreeNode`/`Node`。須實作標準 `NestedInteger`（支援 `isInteger()`, `getInteger()`, `getList()`, `add(elem)`, `setInteger(val)`），並在 `run_class_commands` 新增 `constructorNestedIntArgs`（將 JSON 嵌套陣列如 `[[1,1],2,[1,1]]` 轉為 `list[NestedInteger]` 供 `#341` 建構），同時新增 `nestedIntOutput` 轉換將 `#385` 回傳的 `NestedInteger` 還原為原生 `int` / `list` 進行等價比對。
   - **互動猜數 API 注入（`#374` Guess Number Higher or Lower）**：比照 `#278` 的 `badVersion` 模式，新增測資欄位如 `guessPick` 注入 `ns["guess"]`（注意 LC #374 的正負號定義：猜測值 `num > pick` 回傳 `-1`、`num < pick` 回傳 `1`、`num == pick` 回傳 `0`）。
   - **非確定性／隨機輸出與鏈結串列建構子（`#380`、`#381` Insert Delete GetRandom O(1)、`#382` Linked List Random Node、`#384` Shuffle an Array）**：
     - `#382` 需要於 `run_class_commands` 新增 `constructorLinkedListArgs`（將陣列轉為 `ListNode` 傳入 `Solution(head)`）；
     - `#380, #381, #382, #384` 的 `getRandom()` 與 `shuffle()` 每次回傳具隨機性，無法直接以單一靜態 `expected` 比對。建議於 `validate_solution.py` 支援 `classCommandValidators` 或每步彈性規格（例如：`getRandom` 檢查回傳值落於當前有效集合內、可設定固定 `randomSeed` 驗證或檢查多輪 `shuffle()` 排序後等於原陣列且 `reset()` 還原順序）。
2. **補齊 `validate_solution.py` 靜態防護（連續兩次審查未落地，本次列為 P0 必清）**：
   - 將 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` 納入 `REQUIRED_FIELDS`，並禁止出現多餘 `"contest"` 鍵；
   - 驗證 `devPreview == build_dev_preview(annotatedCode)` 強制同步；
   - 加入未閉合 `[` 檢查（攔截 `#76` 類括號截斷）、組合資料夾字母序與 `patternIds`/`templateVariant` 對齊檢查；
   - 對非 `misc` 解題的複合 `variableMapping` 鍵名（含 `/` 或 `,`，如 `#307`）與純 ASCII 英文值（如 `#160..#210`），以及 `summary` 殘留「建議新增／收錄」（如 `#208, #295`）發出明確警告或錯誤。
3. **抓題指令維持 `--next 5 --update-skipped`**：本區間最大連續跳題僅 4 題，現行 [fetch_problem.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/fetch_problem.py#L218) 上限已綽綽有餘。

### 5.2 P1 — 下一階段模板缺口補齊、既有模板活化與前端對齊

1. **優先活化既有零使用 `user` 模板**：
   - **`graph/hierholzer`（[hierholzer_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/hierholzer_1.py)）已存在於模板庫中**，且 [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L521-L524) 已明確標註對應 **`#332` Reconstruct Itinerary**（Hard）！無須另立 `graph/eulerian`，可直接由 `#332` 首度活化（僅須依字典序逆排鄰接串列以 `.pop()` 取最小字典序機場，並固定起點為 `"JFK"`）；
   - **`dp/lis_2.py`** 將由 `#354` Russian Doll Envelopes（Hard）再度複用；**`dp/knapsack_1.py`** 將由 `#322` Coin Change 直接複用。
2. **補齊 `#316–#385` 核心模板缺口**：
   - **`graph/dfs`（`dfs_1.py` 鄰接表 + `dfs_2.py` 2D 網格／記憶化矩陣 DFS）**：自 `audit_150.md` 延宕至今，應於開啟 `#316` 前優先建立（可參考 [dfs.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/graph/dfs.ts) 與 [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L287-L289)），直接承接 **`#329` Longest Increasing Path in a Matrix（Hard）** 與 `#386`／後續 `#399`。
   - **`fenwick-tree/standard`（或 `segment-tree/fenwick_1.py`）**：為 **`#327` Count of Range Sum（Hard）** 預備樹狀陣列（Binary Indexed Tree）標準前綴和／單點增量模板（可對照既有 [fenwick-tree.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/segment-tree/fenwick-tree.ts) 及 [number-of-lis_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/number-of-lis_2.py) 之 `BIT` 類別；若採歸併排序分治解 `#327`，仍強烈建議補齊 `fenwick-tree` 供區間計數題長期複用）。
   - **`dp/tree`（`tree_1.py`）**：對應 **`#337` House Robber III** 並填補 Cheetsheet `On Tree *(TODO)*`（可對照既有 [tree-dp.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/tree-dp.ts) 的 `rob, not_rob = dfs(node)` 後序樹形轉移）。
   - **`dp/knapsack` 補充 0-1 背包變體（`knapsack_2.py`）**：完成與 `knapsack_1.py`（完全背包）的配對（可對照 [knapsack-01.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/knapsack-01.ts) 反向遍歷寫法），並評估以組合數／完全背包變體覆蓋 `#377` Combination Sum IV（注意 `#377` 求排列數須外層遍歷容量、內層遍歷物品）。
   - **`bit/tricks`（或 `math/bit-tricks`）**：正式將 `#136, #191, #201, #231, #260, #268` 收斂為 `tricks_1.py`（XOR 抵銷／`x & -x`）與 `tricks_2.py`（Kernighan `n & (n - 1)`），提前承接 `#338, #342, #389`。
   - **評估 `heap/k-way-merge_2.py`**：觀察 `#373` Find K Pairs with Smallest Sums 與 `#378` Kth Smallest Element in a Sorted Matrix（配合 `#313`），評估是否新增陣列索引型 k-路最小堆變體。
   - **同步 Cheetsheet 與前端分類**：將新成熟的 `knapsack_1`、`digit_1`、`two-heaps_1` 及新增的 `graph/dfs`、`dp/tree` 回填至 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 的 `*(TODO)*`；並為 `monotonic-queue/standard`（及規劃中的 `bit/tricks`）補齊前端分類映射與 `public/patterns/*.png` 資產。

### 5.3 P2 — Registry 批次轉正與兩階段累積衛生債清倉

- **批次轉正 `patterns/registry.json`**：將已驗證成熟的 `21` 個 `auto_added` Pattern（含更名後之 `dp/linear` → `"1D Linear DP"`、`hashmap/lookup` → `"HashMap Lookup & Grouping"`，以及本階段新增的 `dp/digit`, `monotonic-queue/standard`, `dp/knapsack`, `heap/two-heaps`, `prefix-sum/range-sum`）與 `3` 個獨立 Variant 一併轉正為 `origin: "user"`；僅對 `dp/interval`（確認 `interval_1`/`_2` 命名邊界後）同步轉正，徹底清空累積 250 題的審查佇列。
- **清倉舊題債務（自 `audit_150.md`／`audit_200.md` 累積）**：修復 `#76` 的 `s[right`／`s[left` 括號截斷；將 `#84`、`#85` 改指 `patterns/monotonic-stack/standard_2.py`；移除 `#105–#149` 共 `12` 檔多餘 `"contest": null`；將 `#160, #162, #200, #202, #203, #206, #207, #210` 共 `8` 題英文 `variableMapping` 轉為繁體中文；修正 `#130, #149, #200` 複合鍵名與 `#3..#69` 過時映射；改寫 `#208` `summary` 之「建議收錄」語氣；重評估 `#166` 歸類或合併標註。
- **清理 `#225–#315` 微量新債（僅 6 處）**：合併 `#301` `is_valid()` 的 8 行細碎標註並對齊 `src`/`n`/`graph` 鍵名；拆分 `#307` 的 3 個複合 `/` 鍵名；補齊 `#315` `SegmentTree` 模板 `variableMapping` 並消除 `r` 撞名；修正 `#295` `summary`「建議新增」語氣；移除 `#233` 的 2 處冗餘標註使之與 `digit_1.py` 達 `0` 標註；將 `#242`（`misc`）由 `[[core|` 統一為 `[[new|`。
