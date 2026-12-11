# AlgorithmicDNA 200 題里程碑品質審查報告（LC #1–#224，聚焦 #151–#224）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `200` 題、共 `201` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 225`；`skipped` 共 `24` 題，全數落於 `#156–#197` 區間，含 `8` 題 `paid_only`、`12` 題 `non_algorithm:Database`、`4` 題 `non_algorithm:Shell`；`failed = {}`）
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `54` 個 Pattern（`37` 個 `user`、`17` 個 `auto_added`）、`91` 個 Variant（`66` 個 `user`、`25` 個 `auto_added`）
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`201/201` 全數 `[PASS]`；`devPreview` 同步率 `100%`（`201/201`）；非 `misc`（`161` 份）之 `[[core|` 數量維持 `0`；全庫嚴格維持唯讀審查，未改動 `patterns/`、`solutions/`、`scripts/` 或 `progress.json`

> [!NOTE]
> **`audit_150.md` 追蹤摘要**：
> - **已落地項目**：[fetch_problem.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/fetch_problem.py#L218) 已將掃描上限放寬至 `max(args.next * 25, 50)`，順利跨越 `#175–#186`（連跳 12 題）與 `#192–#197`（連跳 6 題）；[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已落地 `constructorTreeArgs`（`#173`）、`build_intersecting_lists`（`#160`）與 `expectedAny`（`#162`、`#210`）；新增 `trie/standard`（[standard_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/trie/standard_1.py)）；LC `#151–#224` 新產出的 `50` 份 JSON 已達成 `0` 筆 `"contest": null` 與 `0` 筆括號截斷缺陷。
> - **未落地項目（累積債務）**：`graph/dfs`（含 2D 網格 Flood-Fill）仍未補齊，直接導致 `#200 Number of Islands` 標註密度高達 `0.68` 並重演複合鍵名問題；`dp/linear` 尚未更名、`dp/interval` 尚未拆分；既有 `16` 個 `auto_added` Pattern 與 `3` 個獨立 `auto_added` Variant 仍未轉正；舊題債務（`#76` 截斷、`#84/#85` 改指 `standard_2.py`、`#3/#11/#30/#37/#42/#49/#51/#52/#69` 過時 `variableMapping`、`#105–#149` 共 `12` 檔殘留 `"contest": null`）及 `validate_solution.py` 靜態防護升級仍待第 5 節排程清倉。

---

## 1. `auto_added` Pattern／Variant 跨里程碑與新增審查

### 1.1 LC #151–#224 新增：`trie/standard`（[standard_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/trie/standard_1.py)）

本階段僅新增 **`1` 個 `auto_added` Pattern（`1` 個 Variant）**，模板庫收斂度極佳：

- **覆蓋題目與複用成效**：由 [#208](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/208.json)（`0` 標註，1-to-1 完全吻合）誕生，隨即被 [#211](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/211.json)（密度 `0.36`，將 `_find_node` 改為支援 `.` 萬用字元的遞迴 `dfs`）與組合題 [#212](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking-grid+trie-standard/212.json)（Hard，密度 `0.30`，結合 `backtracking/grid_1`）直接複用，實戰重用價值高。
- **Cheetsheet 與專案風格一致性**：
  - 採用具體命令式 Python 類別設計（`TrieNode` 含 `dict[str, TrieNode]` 與 `is_end: bool`；`Trie` 含 `insert`、`_find_node`、`search`、`startsWith`），與 [lru-cache_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/design/lru-cache_1.py) 同採 Python 3.9+ 內建泛型型別註解（`dict[str, TrieNode]` 搭配 `Optional[TrieNode]`），無任何抽象回呼。
  - `_find_node(prefix)` 成功消除 `search` 與 `startsWith` 之間的重複遍歷邏輯；以 `dict` 取代固定長度 `[None] * 26` 陣列，兼顧可讀性與泛用性。
  - 命名選用 `trie/standard` 而非 [audit_150.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_150.md#L108) 原先建議的 `trie/basic`，更符合全庫 `binary-search/standard`、`palindrome/standard`、`monotonic-stack/standard`、`segment-tree/standard` 的命名慣例；且前端資源 [trie.png](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/public/patterns/trie.png)、[HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx#L85)（`"Trie": "cat_trie"`）與 [i18n.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/i18n.ts#L35) 皆已就緒。
- **細微建議**：無須為 `#211` 或 `#212` 增設 `standard_2.py`（兩題改寫密度均 `<= 0.36`，保留單一精簡骨幹即可）；僅需修正 `#208` `summary` 中殘留的未來式措辭「建議收錄為 trie/standard 模板」。**建議直接轉正為 `origin: "user"`**。

### 1.2 全庫既有 `auto_added` 項目總體複查（共 17 Pattern、25 Variant）

經追蹤全庫 `201` 份解題 JSON 對所有 `auto_added` 項目的實際複用情形，LC `#151–#224` 進一步驗證了多數自動收錄模板的高品質：

| 處置分類 | 涵蓋 Pattern / Variant | 全庫覆蓋題號（含 `#151–#224` 新複用） | 處置建議 |
| :--- | :--- | :--- | :--- |
| **直接轉正 (`user`)**<br>（`14` Pattern ＋ `3` 獨立 Variant） | `two-pointers/converging` (`_1, _2`)、`stack/matching` (`_1`)、`heap/k-way-merge` (`_1`)、`two-pointers/same-direction` (`_1`)、`backtracking/constraint` (`_1`)、`array/cyclic-sort` (`_1`)、`math/fast-pow` (`_1`)、`dp/kadane` (`_1`)、`dp/grid` (`_1`)、`backtracking/grid` (`_1`)、`binary-tree/construct` (`_1, _2`)、`dp/state-machine` (`_1, _2`)、`design/lru-cache` (`_1`)、`trie/standard` (`_1`)；獨立 Variant `sliding-window/variable_2, _3`、`monotonic-stack/standard_2` | 本階段高頻複用：`variable_3`（`#209` **0 標註**）、`state-machine_2`（`#188` `0.33`）、`matching_1`（`#224` `0.33`）、`kadane_1`（`#152` `0.31`）、`grid_1`（`#174, #221`）、`converging_1/_2`（`#167, #189`）、`backtracking/grid_1`（`#212`） | **批次轉正為 `user`**（其中 `constraint_1.py` 本身已重構完成，僅須同步舊題 JSON；`standard_2` 目前因 `#84/#85` 尚未改指而呈現 `0` 引用，應併同修復轉正） |
| **微調名稱後轉正**（`2` Pattern） | `dp/linear`（`linear_1, _2`）、`hashmap/lookup`（`lookup_1, _2`） | `linear_1` 覆蓋 `#70, #91, #198, #213`、`linear_2` 覆蓋 `#139`；`lookup_1` 覆蓋 `#1, #128, #149, #166, #217, #219, #220`、`lookup_2` 覆蓋 `#49` | 將 `dp/linear` 由 `"1D Linear DP (Rolling State)"` 更名為 `"1D Linear DP"`；將 `hashmap/lookup` 更名為 `"HashMap Lookup & Grouping"`（或拆出 `hashmap/grouping`）後轉正 |
| **暫緩轉正（須拆分重構）**（`1` Pattern） | `dp/interval`（[interval_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/interval_1.py)） | `#87, #95, #96` | 仍高度綁定 `#87` 雙字串 `(i1, i2, length)` + `Counter` 剪枝，建議拆為通用 `[left, right]` 區間切分 `interval_1.py`（亦利於即將到來的 `#241`）與 `#87` 專用 `interval_2.py` 後再轉正 |

---

## 2. `solutions/misc/` 審查（聚焦 LC #151–#224 共 14 題）

LC `#151–#224` 的 `misc` 佔比反彈至 **`28.0%`（`14/50`）**（前三個 50 題里程碑依序為 `23.5%` → `20.0%` → `8.0%`；全庫累計 `40/201`，佔 `19.9%`）。檢視全部 `14` 題後，主因並非演算法模板缺漏，而是此區間密集出現經典數學推導、位元技巧與字串／幾何模擬題；全部 `14` 題均統一使用 `[[new|...]]` 標註與單一識別字 `variableMapping` 鍵名，格式乾淨一致。

| 題號 | 題目（難度） | 解法核心 | 歸類結論與原因 |
| :---: | :--- | :--- | :--- |
| [#151](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/151.json) | Reverse Words in a String（Medium） | 由右至左雙指標跳空白擷取單字 | **維持 `misc`**（Ad-hoc 字串解析） |
| [#155](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/155.json) | Min Stack（Medium） | `(val, curr_min)` 二元組狀態堆疊（12 行） | **暫留 `misc`**（與 `LRU Cache` 51 行雙向鏈表複雜度不同；待後續 `design/` 題累積後再評估是否獨立） |
| [#164](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/164.json) | Maximum Gap（Medium） | 鴿籠原理桶寬 `ceil((max-min)/(n-1))` 記錄桶極值 | **維持 `misc`**（特定數學定理＋桶排序應用） |
| [#165](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/165.json) | Compare Version Numbers（Medium） | 雙指標同步解析 `.` 分隔修訂號（`O(1)` 空間） | **維持 `misc`**（Ad-hoc 版本字串比較） |
| [#168](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/168.json) | Excel Sheet Column Title（Easy） | 雙射 26 進位 `columnNumber -= 1` ＋ `divmod`（8 行） | **維持 `misc`**（領域特定進位轉換數學） |
| [#169](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/169.json) | Majority Element（Easy） | Boyer-Moore 摩爾投票 `candidate / count`（9 行） | **維持 `misc`**（全庫僅與即將到來的 `#229` 相關，且 `#229` 須雙候選人＋二次驗證，另立模板投資報酬率低） |
| [#171](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/171.json) | Excel Sheet Column Number（Easy） | 雙射 26 進位由左至右累乘累加（6 行） | **維持 `misc`**（與 `#168` 成對的領域特定算術轉換） |
| [#172](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/172.json) | Factorial Trailing Zeroes（Medium） | 勒讓德公式 `n //= 5` 統計質因數 5 次數（7 行） | **維持 `misc`**（純數論技巧） |
| [#179](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/179.json) | Largest Number（Medium） | `cmp_to_key` 比較 `a + b` 與 `b + a` 字典序 | **維持 `misc`**（題目專屬自訂排序比較器，無跨題通用骨幹） |
| [#190](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/190.json) | Reverse Bits（Easy） | 固定 32 次 `(res << 1) + (n & 1)` 逐位反轉（7 行） | **維持 `misc`**（固定位寬逐位模擬，與 `#89`/`#137` 同屬特定公式／模擬） |
| [#191](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/191.json) | Number of 1 Bits（Easy） | Brian Kernighan `n &= n - 1` 清除最低位 1（7 行） | **待評估升格 `bit/tricks`**（與 `#201` 及即將到來的 `#231` 共用 `x &= x - 1`） |
| [#201](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/201.json) | Bitwise AND of Numbers Range（Medium） | Brian Kernighan `right &= right - 1` 求共同前綴（5 行） | **待評估升格 `bit/tricks`**（與 `#191` 同核心） |
| [#205](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/205.json) | Isomorphic Strings（Easy） | `s_to_t` / `t_to_s` 雙向雙射雜湊表（10 行） | **維持 `misc`**（雙射檢查僅與 `#290` 共用，與補數查詢 `lookup_1` 結構不同，暫不另拆模板） |
| [#223](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/223.json) | Rectangle Area（Medium） | 排容原理 `max(0, min(...) - max(...))` 算重疊（7 行） | **維持 `misc`**（基礎幾何公式） |

- **Bit Manipulation（`#190, #191, #201` 併同 `#89, #136, #137`）專項評估**：
  - 全庫至今已累積 `6` 題 Bit Manipulation `misc` 題（`#89, #136, #137, #190, #191, #201`），且進入 LC `#225–#275` 後緊接著還會遇到 `#231 Power of Two`、`#260 Single Number III`、`#268 Missing Number`。
  - 然而此類題目可明確切分為兩條輕量具體骨幹與一組 Ad-hoc：
    1. **XOR 抵銷與低位分割**：`#136`（`ans ^= num`）、`#268`、`#260`（`lowbit = xor & -xor`）。
    2. **Brian Kernighan 清除最低位 `1`**：`#191`（`n &= n - 1`）、`#201`（`right &= right - 1`）、`#231`（`n > 0 and (n & (n - 1)) == 0`）。
    3. **特定公式／模擬（應維持 `misc`）**：`#89`（格雷碼 `i ^ (i >> 1)`）、`#137`（模 3 狀態機 `ones, twos`）、`#190`（32 次固定位元反轉）。
  - **建議決策**：不應把 6–9 題全部硬塞進單一 `bit/` 模板；建議依 [audit_150.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_150.md#L54) 節奏，待完成 **`#231, #260, #268`** 後（於 `#250` 里程碑）正式評估建立輕量雙變體 **`bit/tricks`**（或歸入現有 `Math` 分類為 `math/bit-tricks` 以免前端需補圖與 i18n 鍵），收錄 `tricks_1.py`（XOR 抵銷／`x & -x`）與 `tricks_2.py`（Kernighan `n & (n - 1)`），其餘 `#89, #137, #190` 續留 `misc`。
- **反向檢討（應降入 `misc` 或減標者）**：[#166](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/166.json)（Fraction to Recurring Decimal）被歸入 `hashmap/lookup`，卻包含長達 `15` 行的長除法前置／商餘處理，導致密度高達 **`0.87`（20/23，全庫 201 題最高）**。建議評估將其移回 `misc`，或將前置算術邏輯合併為語義區塊標註。

---

## 3. Hard 與 Rating >= 2200 題目深度審查（LC #151–#224）

> [!NOTE]
> **Rating 覆蓋說明**：經檢查 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)（收錄 `2656` 筆，最小題號為 `746`，範圍 `746–4128`），全庫 `201` 份解題 JSON 之 `rating` 皆為 `null`，故 LC `#151–#224` 不存在可查之 Rating >= 2200 紀錄，本節針對此區間**全部 `8` 題 Hard** 進行逐題深度檢查。

| 題號 | 題目 | 套用模板（密度） | 正確性／複雜度／邊界檢查 | 審查發現與建議 |
| :---: | :--- | :--- | :--- | :--- |
| [#154](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/rotated-array/154.json) | Find Minimum in Rotated Sorted Array II | `rotated-array_2` (`0.58`, 7/12) | **無誤**：改以 `nums[right]` 三路比較（`>` 時 `left = mid + 1`、`<` 時 `right = mid`、`==` 時 `right -= 1`），`mid < right` 保證保留 `nums[mid]` 不遺漏最小值；亦正確處理未旋轉陣列 `[1, 3, 5]`、全重複 `[2, 2, 2, 2, 2]`、負數與單元素（10 組測資）。時間 `O(log N)` 平均／`O(N)` 最壞、空間 `O(1)` 精確 | 寫法為 LC #154 標準最優解；因模板原搜尋 `target` 而改用收斂求極值，`0.58` 密度合理 |
| [#174](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/174.json) | Dungeon Game | `dp/grid_1` (`0.67`, 6/9) | **無誤**：反向 DP 定義精確（無後效性），`(m+1)×(n+1)` `inf` 表配合 `dp[m][n-1] = dp[m-1][n] = 1` 虛擬哨兵完美統一邊界與 `1×1` 單格情境（含 `[[0]]`, `[[-5]]`, `[[100]]`, `1×N`, `M×1` 共 8 組測資）。時間／空間 `O(M * N)` 正確 | 可於 `summary` 補充「滾動 1D 空間可壓至 `O(N)`」；短碼結構改為反向填表，`6/9` 標註合理 |
| [#188](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/188.json) | Best Time to Buy and Sell Stock IV | `state-machine_2` (`0.33`, 5/15) | **無誤**：補齊 `k == 0 or not prices` 與 `k >= n // 2` 退化貪心優化（涵蓋 `n = 1` 時 `n // 2 = 0` 的 `range(1, 1)` 空總和邊界），一般情況完全 0 標註對齊 `state-machine_2.py`；時間 `O(N * min(k, N))`、空間 `O(min(k, N))` 精確（10 組測資） | **Hard 典範實作**；唯一小細節是 `return 0` 與前一行 `if` 分拆為 2 條 `[NEW]`，可合併 |
| [#212](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking-grid+trie-standard/212.json) | Word Search II | `backtracking/grid_1` ＋ `trie/standard_1` (`0.30`, 11/37) | **無誤**：`TrieNode.word` 收集後立即置 `None` 兼顧 `O(1)` 輸出與去重；`board[r][c] = "#"` 搭配 `not in node.children` 自動剪枝；回溯結束後 `if not next_node.children: del node.children[ch]` 葉節點剪枝安全無迭代器失效風險（因 `next_node` 子分支與自身單字皆已窮舉完畢）。複雜度 `O(S + M * N * 3^L)` / `O(S)` 正確（5 組測資含重疊前綴 `oath*` 與 `a`/`aa`） | **架構瑕疵**：`variableMapping` 鍵方向顛倒（使用題目變數 `board, words, ch, next_node` 作鍵映射回 `grid, saved`，與主流「模板變數 → 題目意義」方向相反） |
| [#214](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/rolling-hash/214.json) | Shortest Palindrome | `rolling-hash_1` (`0.69`, 11/16) | **功能正確，存在碰撞理論風險**：同步維護前綴正向 `h` 與反向 `rev_h`（`power = base^i % mod`），對 `""` 回傳 `""` (`best = -1`)、`aacecaaa` 等 8 組測資皆正確；時間 `O(n)`、總空間 `O(n)`（輔助 `O(1)`）正確 | **實務提醒**：使用固定 `base = 131313`、`mod = 10**9 + 7` 單雜湊屬 Monte Carlo 演算法，若遇刻意構造碰撞測資有極低誤判機率（面試可補述雙雜湊或 KMP `s + "#" + s[::-1]` 確定性 `O(n)`）；另 `variableMapping` 含複合說明鍵 `"counts": "rev_h / best (...)"` 且略去模板變數 `k` |
| [#218](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-overlap/218.json) | The Skyline Problem | `max-overlap_1` (`0.42`, 8/19) | **無誤**：起點 `(left, -height, right)` 與終點 `(right, 0, 0)` 的排序鍵完美解決同起點遮蔽、相接建築不斷裂（`-height < 0` 先入堆並於後續延遲彈出舊樓）、同終點下降三類平手問題；地面哨兵 `(0, float("inf"))` 確保堆永不為空，且沉底過期建築不會影響 `curr_max = -heap[0][0]`。時間／空間 `O(n log n)` / `O(n)` 正確（6 組測資） | **對齊瑕疵**：`variableMapping` 幾乎全以解題變數作鍵（`buildings, heap, skyline, x, neg_h, right, curr_max`），缺少 `max-overlap_1.py` 原本的 `intervals, start, end, count, max_count, val` 映射 |
| [#220](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/220.json) | Contains Duplicate III | `lookup_1` (`0.56`, 10/18) | **無誤**：`indexDiff <= 0 or valueDiff < 0` 提前防呆；以 `width = valueDiff + 1` 搭配 Python 向下取整 `num // width` 確保負數亦嚴格每桶 `width` 個連續整數，檢查同桶與 `±1` 相鄰桶後才入桶並於 `i >= indexDiff` 刪除舊桶（同桶命中已早退，故每桶至多一元素）。時間 `O(n)`、空間 `O(min(n, indexDiff))` 精確（7 組測資含負數與 `indexDiff = 0`） | `variableMapping` 使用新變數作鍵而省略模板 `target`、`complement` 對照說明 |
| [#224](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/224.json) | Basic Calculator | `stack/matching_1` (`0.33`, 8/24) | **無誤**：`(res, sign)` 推棧順序與右括號先 `* stack.pop()` 再 `+ stack.pop()` 順序精準；自然支援開頭／括號後一元負號（`- (3 + (4 + 5))`、`1-(     -2)`）、多位數與 `2147483647` 尾端結算 `res + sign * num`（8 組測資）。時間／空間 `O(n)` 正確 | **Hard 標註與對照典範**：密度僅 `0.33`，且 `variableMapping` 同時完整保留模板鍵（`s, ch, stack, pairs`）與新增變數（`res, num, sign`） |

---

## 4. 模板對齊、標註紀律、組合資料夾與 Schema 健康度（LC #151–#224）

### 4.1 跨里程碑量化指標對照

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`23.5%`) | `0.293` | `5.05` | `8` | `11` |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` |
| **LC #101–#150** | `50` | `46` | `4` (`8.0%`) | `0.308` | `5.00` | `9` | `16` |
| **LC #151–#224** | `50` | `36` | `14` (`28.0%`) | **`0.377`** | **`5.61`** | `4` | **`16`** (`44.4%`) |
| **全庫合計** | **`201`** | **`161`** | **`40` (`19.9%`)** | **`0.318`** | **`5.07`** | **`28`** | **`55`** |

> *(註：`audit_150.md` 曾將 `#1–#50` 佔比四捨五入誤記為 `24.0%`、`12/50`，實際該區間因 `#42` 雙解共 `51` 份檔案，精確值為 `23.5%` (`12/51`)。)*

### 4.2 標註紀律與高密度成因分析（LC #151–#224）

- **正向表現**：非 `misc` 題目之 `[[core|` 違規維持 `0`；`0` 標註題新增 `4` 題（[#203](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/203.json)、[#206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/reverse/206.json)、[#208](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/208.json)、[#209](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/209.json)）；近零標註佳作包括 `#215`（`0.03`, `1/30`）、`#210`（`0.06`, `1/18`）、`#167`（`0.08`, `1/12`）、`#207`（`0.11`, `2/18`）、`#199`（`0.12`, `2/16`）；全階段測資共 `350` 筆（每題 `4–10` 筆，平均 `7.0` 筆），無括號截斷缺陷。
- **平均密度攀升至 `0.377`（`16/36` 題 `> 0.40`）之三大成因**：
  1. **模板缺口所致膨脹**：[#200](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/200.json)（`0.68`, 13/19）因缺乏 `graph/dfs`（2D 網格 Flood-Fill）模板，被迫將網格連通分量外層迴圈硬套於單源鄰接表 `graph/bfs_1.py`。
  2. **過度標註與逐行拆標（Over-annotation）**：[#166](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/166.json)（`0.87`, 20/23）將長除法前置與商餘邏輯逐行標 `[NEW]`（連 `return "0"` 亦單獨標註）；[#217](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/217.json)（`0.75`, 6/8）僅將 `dict` 改為 `set` 卻對 `8` 行中的 `6` 行逐一標 `[MOD]`；[#188](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/188.json)、[#213](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/213.json)（`0.64`）、[#216](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/216.json)（`0.44`）則將早退 `return` / `break` 與其外層 `if` 分拆為兩條 `[NEW]`。
  3. **短碼大改寫（合理高比例）**：`#174`（`0.67`, 6/9）、`#221`（`0.73`, 8/11）、`#214`（`0.69`, 11/16）、`#154`（`0.58`, 7/12）、`#189`（`0.58`, 7/12）、`#160`（`0.50`, 4/8）、`#204`（`0.44`, 4/9）、`#198`（`0.43`, 3/7）、`#218`（`0.42`, 8/19）、`#187`（`0.45`, 10/22）、`#220`（`0.56`, 10/18）均屬主體短小且核心轉移實質改寫。
- **語法提醒**：`#155, #174, #187, #218, #221` 出現雙層中括號片段（如 `[[mod|dp = [[0] * ...]|...]]`），目前 `ANNO_RE` 非貪婪比對可正確抽離（因程式碼內不含連續 `]]`），但仍建議維持外層標註整句且避免在解說中以 `]` 結尾（`#204` 中文解說含半開區間 `[i*i, n)` 屬成對括號與圓括號收尾，未影響解析）。

### 4.3 `variableMapping` 一致性、組合資料夾命名與 Schema 健康度

1. **語言漂移回退（`8/36` 題使用純英文）**：[#160](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/160.json)、[#162](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/162.json)、[#200](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/200.json)、[#202](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/202.json)、[#203](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/203.json)、[#206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/reverse/206.json)、[#207](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/207.json)、[#210](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/210.json) 的 `variableMapping` 說明文字全為英文（而同階段 `summary` 已 `50/50` 為繁體中文），與前端繁中對照體系不一致。
2. **複合鍵名與鍵方向漂移**：
   - **複合鍵名**：僅 `#200` 沿用 `#130` 的 `"n / graph"` 與 `"node / neighbor"`。
   - **鍵方向分裂**：多數題目嚴格以「模板變數為 key」（如 `#153, #154, #160, #162, #167, #189, #199, #202–#210, #214, #215, #217`）或「模板鍵＋新增題目變數」（如 `#173, #174, #187, #188, #198, #211, #213, #216, #219, #221, #222, #224`）；但 `#212`、`#218`、`#166`、`#220`、`#152` 改以解題變數作 key 或省略原模板 key（尤以 `#212` `"board": "grid (...)"`、`#218` 遺漏 `intervals, start, end, count, max_count` 最明顯）。
3. **組合模板資料夾檢查**：LC `#151–#224` 新增 `1` 題組合題 [212.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking-grid+trie-standard/212.json)，目錄名 `backtracking-grid+trie-standard` 嚴格符合字母序（`backtracking-grid` < `trie-standard`），且 `patternIds`（`["backtracking/grid", "trie/standard"]`）與 `templateVariant`（`["patterns/backtracking/grid_1.py", "patterns/trie/standard_1.py"]`）順序 100% 對齊。
4. **Schema 健康度（重大改善）**：LC `#151–#224` 的 **`50/50` 檔全數精確收斂為標準 17 欄位**（`0` 筆夾帶 `"contest"`、`0` 筆缺漏 `devPreview`、`100%` 同步）；惟 `#105–#149` 區間的 `12` 份舊檔（`#105, #106, #108, #109, #123, #126, #131, #139, #143, #146, #148, #149`）仍維持 `18` 欄並殘留 `"contest": null`。

---

## 5. 下一階段（LC #225–#275，實際將推進至約 #309）行動建議（P0 / P1 / P2）

接下來將遭遇 **`#243–#256` 連續 14 題付費牆**，以及 `#259, #261, #262 (Database), #265–#267, #269–#272` 等總計約 `24` 題跳題；因此完成下一個 `50` 題里程碑（累計 `250` 題）時，題號實際將推進至約 **`LC #300–#309`**。建議依以下優先級預先部署：

### 5.1 P0 — 進入 LC #225 前必補的驗證器與防呆工程

1. **升級 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 以涵蓋下一波特殊介面題**：
   - **`TreeNode` 指標引數與回傳驗證（`#235` LCA of BST、`#236` LCA of Binary Tree）**：現行 `treeInputs` 會為每個參數建構獨立樹，導致 [lca_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/lca_1.py) 的 `node == p` 物件參考比對與 `treeOutput` 整棵子樹序列化皆不適用。須新增「依節點值於 `root` 樹內定位實體 `TreeNode` 指標」（如 `treeNodePtrArgs: ["p", "q"]`）及「驗證回傳節點值／身分」（如 `treeNodeValOutput: true`）。
   - **鏈結串列中間節點原地刪除（`#237` Delete Node in a Linked List）**：`deleteNode(node)` 僅接收目標節點指標且無回傳值。須新增建構完整 `head` 串列、取出目標索引／值之 `ListNode` 傳入函式、並以 `linked_to_list(head)` 驗證整條串列結果的測試模式（如 `linkedNodeTarget`）。
   - **類別方法級 `TreeNode` 往返驗證（`#297` Serialize and Deserialize Binary Tree）**：現行 `run_class_commands` 僅支援建構子轉換 `constructorTreeArgs`，無法執行 `Codec().deserialize(Codec().serialize(root))` 的跨方法樹結構等價檢查。建議擴充 `commandTreeArgs` / `commandTreeOutputs` 或專設 `codecRoundTrip` 檢驗模式。
   - **外部環境 API 注入（`#278` First Bad Version 的 `isBadVersion(version)`、`#284` Peeking Iterator 的 `Iterator` 包裝）**：在 `validate_solution.py` 的執行命名空間 `ns` 支援測資級模擬注入（如 `mockApi`），避免須手改題解簽名才能通過本地驗證。
2. **補全 `validate_solution.py` 靜態防護**：
   - 將 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` 納入 `REQUIRED_FIELDS` 並禁止多餘 `"contest"` 鍵；
   - 加入組合題目錄名／`patternIds`／`templateVariant` 順序一致性檢查、未閉合 `[` 檢查（防止 `#76` 類截斷）、非 `misc` 複合 `variableMapping` 鍵名警告，以及非 `misc` `variableMapping` 全 ASCII 英文值警告。
3. **執行 `fetch_problem.py` 指令紀律**：面對 `#243–#256` 連跳 `14` 題（目前 `scanned` 上限為 `max(args.next * 25, 50)` 可順利通過），務必搭配 `--next 5 --update-skipped` 批次推進，避免重複請求。

### 5.2 P1 — 下一階段缺失模板預備與既有缺口補齊

1. **補齊 `graph/dfs`（`dfs_1.py` 鄰接表 + `dfs_2.py` 2D Grid Flood-Fill）**：自 `audit_150.md` 延宕至今，應優先於開啟下一波前建立，終結 `#130`/`#200` 級別的結構硬套。
2. **拆分重構 `dp/interval`（為 `#241` Different Ways to Add Parentheses 鋪路）**：拆出通用 `[left, right]` 區間／分治切分模板 `interval_1.py`（將 `#87` 雙字串切分移為 `interval_2.py`）。
3. **新增單調佇列 `monotonic-stack/sliding-window_1.py`（或 `monotonic-queue/standard_1.py`）對應 `#239` Sliding Window Maximum（Hard）**：可參考舊前端既有 [sliding-window-max.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/monotonic-stack/sliding-window-max.ts) 建立純 Python 骨架，避免硬套純堆疊 `monotonic-stack/standard_1.py`。
4. **前瞻高難度模板缺口（對應推進至 `#275–#309`）**：
   - **`dp/digit`（`#233` Number of Digit One，Hard）**：補齊 Cheetsheet `Digit DP *(TODO)*`（可對照既有 [digit-dp.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/digit-dp.ts)）。
   - **`dp/knapsack`（`#279` Perfect Squares、後續 `#322`/`#416`）**：補齊 Cheetsheet `Knapsack *(TODO)*`（對照 [coin-change.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/coin-change.ts) 與 [knapsack-01.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/dp/knapsack-01.ts)）。
   - **`heap/two-heaps`（`#295` Find Median from Data Stream，Hard）**：對頂雙堆積中位數維護（`heap/` 目前僅有 `k-way-merge_1.py`）。
   - **`bit/tricks`（待 `#231, #260, #268` 完成後）**：視需要收錄 `xor` 與 `kernighan` 雙變體。
5. **活化既有零使用 `user` 模板**：`#235/#236` 將首度啟用 `binary-tree/lca_1.py`；`#300` 將啟用 `dp/lis_1/2.py`；`#307` 將啟用 `segment-tree/standard_1.py`。

### 5.3 P2 — 雙向技術債收斂與 Registry 批次轉正

- **批次轉正 `registry.json`**：將第 1.2 節確認無爭議的 `14` 個 `auto_added` Pattern、`3` 個獨立 Variant，連同更名後的 `dp/linear`（`"1D Linear DP"`）與 `hashmap/lookup`（`"HashMap Lookup & Grouping"`）一併轉正為 `origin: "user"`，僅留待拆分的 `dp/interval` 觀察。
- **修復舊題累積錯誤**：修復 `#76` 的 `s[right`／`s[left` 括號截斷；將 `#84`、`#85` 改指 `patterns/monotonic-stack/standard_2.py`；清除 `#105–#149` 共 `12` 檔殘留 `"contest": null`；同步 `#3, #11, #30, #37, #42, #49, #51, #52, #69` 過時 `variableMapping`。
- **清洗 `#151–#224` 輕微衛生債**：將 `#160, #162, #200, #202, #203, #206, #207, #210` 共 `8` 題之英文 `variableMapping` 轉為繁體中文；修正 `#200` 複合鍵名、統一 `#212/#218` 之鍵名對應方向；合併 `#166`、`#217` 過細標註（或重評估 `#166` 歸類），並微調 `#208` `summary` 之「建議收錄」語氣。
