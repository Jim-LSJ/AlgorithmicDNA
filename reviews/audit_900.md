# AlgorithmicDNA 900 題里程碑品質審查報告（LC #1–#1140，聚焦 #1040–#1140）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `900` 題、共 `901` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 1141`；`skipped` 累計 `240` 題，其中 `#1040–#1140` 新增 `51` 題跳題，含 `28` 題 `paid_only`、`19` 題 `non_algorithm:Database`、`4` 題 `non_algorithm:Concurrency` `#1114–#1117`；全庫累計 `167` 題 `paid_only`、`65` 題 `Database`、`4` 題 `Shell`、`4` 題 `Concurrency`；`failed = {}`）。
  - *視窗邊界說明*：前次 [audit_850.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_850.md)（提交 `02c9093`）已審查至 `#1039`（累計 `850` 題／`851` 份），故 900 題里程碑之**新增實作視窗為 LC `#1040–#1140`（`50` 題）**；本次同步對 `#1035–#1039`（自 `02c9093` 後零異動）執行靜態衛生複檢，確認 `#1035–#1140` 全區段無任何退化。
- **本視窗統計（LC `#1040–#1140`）**：共 `50` 題新解（`32` 題非 `misc`、`18` 題 `misc`，`misc` 佔比 `36.0%`；難度分布為 `11` 題 Easy、`32` 題 Medium、`7` 題 Hard）；累計 `378` 筆測資（平均每題 `7.56` 筆，範圍 `5–11` 筆）。**`49/50`（`98.0%`）收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1084.1–2455.8`、平均 `1692.7`；僅 [#1061](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1061.json) 無競賽評分並正確省略 `contest` 欄位），其中含 **`4` 題 `Rating >= 2200` 高難度題目**（`#1040` `2455.8`、`#1044` `2428.8`、`#1096` `2348.5`、`#1125` `2250.9`）、**`6` 題 `2000–2199` 準高難度題目**（`#1074` `2189.4`、`#1081` `2184.5`、`#1049` `2092.5`、`#1131` `2059.4`、`#1140` `2035.0`、`#1105` `2014.3`），另有 **`3` 題 `< 2000` 的 Hard 題目**（`#1092` `1976.7`、`#1106` `1880.4`、`#1095` `1827.1`）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。全庫零引用資源維持 **`1` 個 Pattern（`graph/mst`）與 `6` 支 `user` Variant**；全部 **`24/24`（`100%`）`auto_added` Pattern 與 `40/40`（`100%`）`auto_added` Variant 維持 100% 實戰引用率**。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`901/901` 全數 `[PASS]`**（總耗時 `4599.60 ms`，歷史最慢仍為 `#479` `2687.75 ms`、`#488` `909.16 ms`、`#629` `102.09 ms`；本視窗全部 `50/50` 題皆 `< 1 ms`，最慢為 `#1093` `0.86 ms`）；`npx tsc --noEmit` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題與內容與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 推導輸出完全逐字元一致（`900` 題／`901` 筆／`240` 跳題／`61` 個 Pattern）；本次審查嚴格維持對 `patterns/`、`solutions/`、`scripts/`、`progress.json` 與 `src/` 之唯讀限制，僅寫入本報告 [audit_900.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_900.md)。

> [!NOTE]
> **`audit_850.md` 追蹤落地總結與本視窗核心發現**：
> - **本視窗已兌現項目**：
>   1. **#996 繁體化修正落地**：提交 `aecc33d` 已將 [#996](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/permutation/996.json#L5) `titleZh` 改回 `"正方形陣列的數目"`；本視窗 `#1040–#1140` 繁體化達成 **`50/50` 零簡體殘留**。
>   2. **預告 5 項驗證器如期上線並擴充 3 項**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L490-L505)（及 [L1258–L1353](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1258-L1353)）已實作 `gardenNoAdjTest`（`#1042`）、`longestDupSubstringTest`（`#1044`）、`distantBarcodesTest`（`#1054`）、`shortestCommonSupersequenceTest`（`#1092`）、`MountainArray`（`#1095`），並額外補齊 `maxDepthAfterSplitTest`（`#1111`）、`smallestSufficientTeamTest`（`#1125`）與 `alphabetBoardPathTest`（`#1138`），全數通過測資驗收。
>   3. **`binary-tree/dfs` 紀律推進至連續 `30/30` 零誤選**：`#1080` 與 `#1110` 均精準對位 `dfs_3`（Postorder）。
> - **本視窗新發現問題（P0/P1/P2）**：
>   1. **下視窗 `#1141–#1199` 驗證器缺口（P0）**：GraphQL 實掃盤點出 **`#1192 Critical Connections in a Network`**（無向圖橋邊可任選 `[u, v]`/`[v, u]` 且順序任意，既有 `unordered` 無法正規化邊內方向）與 **`#1171 Remove Zero Sum Consecutive Nodes from Linked List`**（鏈結串列多重合法解），須於實作前補齊性質驗證器；另 **`#1143 Longest Common Subsequence`** 無 Rating／Contest，建檔時須比照 `#1061` 省略 `contest`。
>   2. **本視窗驗證器健壯性、鍵序與模板歸屬（P1）**：`MountainArray.get()` 未擋負索引繞回；`longestDupSubstringTest` 等 5 支新驗證器僅接受 `int` 型別 `expected` 而不相容字串／陣列範例型 `expected`；[#1044](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json#L27-L28) 將 `entryPoint` 置於 `variableMapping` 之前；[#1109](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/1109.json) 實作差分陣列卻暫掛 `prefix-sum/range-sum_1`（已連同 `#798`、`#995` 累積 3 題，建議正式萃取 `prefix-sum/diff-array_1`）；另 `audit_850` 所列歷史項目（`#855`/`#879` 簡體、`#1012` 歸 `dp/digit`、`#1001` 查詢零鍵、`#1032` 裸屬性鍵、`#1011` 鍵序與歷史驗證器待辦）仍待收尾。
>   3. **紅字標註密度顯著反彈（P2）**：本視窗非 `misc` 平均標註密度由上期 `0.276` 反彈至 **`0.426`**（`> 0.40` 佔比由 `17.6%` 升至 **`50.0%` (`16/32`)**），主因 `#1124`（`10/13 = 0.769`）、`#1110`（`15/20 = 0.750`）等題逐行標註過細，宜回歸「僅標註模板關鍵偏離」原則。

---

## 1. `#1040–#1140` 品質稽核、評分校準與模板對齊

### 1.1 全庫衛生與 `#1035–#1140` 靜態檢驗結果

透過唯讀靜態掃描檢驗全庫 `901` 份解題 JSON、`#1035–#1140`（`55` 份，含上期最後 5 題複核）與本視窗 `#1040–#1140`（`50` 份），結果如下：

| 稽核項目 | 全庫 (`901`) | `#1035–#1140` (`55`) | `#1040–#1140` (`50`) | 實測明細與定位 |
| :--- | :---: | :---: | :---: | :--- |
| `validate_solution.py --all` | **901/901 `[PASS]`** | **55/55 `[PASS]`** | **50/50 `[PASS]`** | 全庫耗時 `4599.60 ms`；新視窗 `50/50` 皆 `< 1 ms` |
| `[[core\|` 違規標記 | **`0` 筆** | **`0` 筆** | **`0` 筆** | 完全合規 |
| 殘留未剝離標記／語法破損 | **`0` 檔** | **`0` 筆** | **`0` 筆** | 剝離後無任何 `[[core/new/mod\|` 殘留 |
| 標註程式碼欄含 `\|` 拆欄 | **`1` 檔** | **`0` 筆** | **`0` 筆** | 僅歷史題 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 殘留 `Σ\|)` |
| 標註第 3/4 欄中英分離 | **901/901 合規** | **55/55 合規** | **50/50 合規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字、無空白欄位 |
| 註解括號截斷 | **`1` 檔** | **`0` 筆** | **`0` 筆** | 僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 殘留 `s[right` / `s[left` |
| `variableMapping` AST 對齊 | `826/901` 實存識別字/屬性 | **55/55 嚴格對齊** | **50/50 嚴格對齊** | 新區間無任何未出現鍵或裸屬性鍵；歷史餘 `75` 題舊鍵（含 `#1032`） |
| `devPreview` 與 `annotatedCode` 同步 | **901/901 同步** | **55/55 同步** | **50/50 同步** | 與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py#L21-L37) `build_dev_preview` 逐行一致 |
| JSON 鍵序、Schema 與 `contest` | `901/901` 無漏欄 | `54/55` 標準鍵序 | `49/50` 標準鍵序 | **0** 筆 `contest: null`；僅 [#1044](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json#L27-L28) 將 `entryPoint` 置於 `variableMapping` 之前（歷史另餘 `#1011`） |
| Zerotrac `rating`／繁體化 | `2` 筆歷史簡體待修 | **55/55 繁中、`100%` 校準** | **50/50 繁中、`100%` 校準** | `#996` 已修；全庫僅餘歷史 [#855](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/855.json#L5) `"考场就座"`、[#879](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/879.json#L5) `"盈利计划"` |

### 1.2 Zerotrac `rating`、`contest` 與 `titleZh` 資料校準

逐題比對 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與 `#1040–#1140` 共 `50` 份解題 JSON：
- **校準結果**：全部 `49/49` 有競賽評分題目之 `rating`（四捨五入至小數點後一位）與 `contest`（`Weekly Contest 135` 至 `Weekly Contest 147`）與官方 Zerotrac 資料源 **100% 精確一致**；無競賽評分的 [#1061 Lexicographically Smallest Equivalent String](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1061.json#L6-L9) 亦正確設定 `"rating": null` 並省略 `contest` 鍵（放寬至全庫 `901` 份亦 `100%` 校準）。繁體化掃描顯示 `#1035–#1140` 全部 `titleZh`、`summary`、`variableMapping` 與 `annotatedCode` 中文欄均無任何簡體殘留（附註：[#1072](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1072.json#L5) `titleZh` `"按列翻轉得到最大值等行數"` 係直接承襲 Zerotrac 原始 `TitleZH` `"按列翻转得到最大值等行数"` 之譯名，字面雖可讀但語意略拗口）。
- **評分級距分布（`50` 題）**：
  - **無 Rating**：`1` 題（`#1061` Medium）
  - **`< 1600`**：`21` 題（全部 `11` 題 Easy `1084.1–1397.9`，及 `10` 題 Medium `1410.5–1599.3`）
  - **`1600–1999`**：`18` 題（`15` 題 Medium `1607.0–1919.2`，及 `3` 題 Hard：`#1095` `1827.1`、`#1106` `1880.4`、`#1092` `1976.7`）
  - **`2000–2199`**：`6` 題（`5` 題 Medium：`#1105` `2014.3`、`#1140` `2035.0`、`#1131` `2059.4`、`#1049` `2092.5`、`#1081` `2184.5`；`1` 題 Hard：`#1074` `2189.4`）
  - **`>= 2200`**：**`4` 題**（`1` 題 Medium `#1040` `2455.8`；`3` 題 Hard：`#1125` `2250.9`、`#1096` `2348.5`、`#1044` `2428.8`）

### 1.3 `binary-tree/dfs` 變體紀律、模板對齊與標註密度（`32` 題非 `misc`）

1. **`binary-tree/dfs` 紀律推進至連續 `30/30` 零誤選**：
   - **`dfs_3.py`（Postorder，2 題）**：
     - [#1080 Insufficient Nodes in Root to Leaf Paths](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1080.json)：內部節點須等左右子樹遞迴修剪完成並重新掛接後，方能在後序位置檢查 `not node.left and not node.right` 決定是否剪除（同時於遞迴前先處理原葉節點避免語意混淆），完美對位 `dfs_3`。
     - [#1110 Delete Nodes And Return Forest](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1110.json)：必須先後序修剪 `node.left` 與 `node.right` 斷開被刪子孫，方能於當前節點命中 `delete_set` 時安全將存活的左右直系子點收入 `forest` 並回傳 `None`，完美對位 `dfs_3`。
   - 連同 `#589–#1038` 之 `28` 題，`binary-tree/dfs` 達成**連續 `30/30`（100%）零誤選**；另外 [#1123](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/lca/1123.json) 精準歸入 `binary-tree/lca_2.py`。
2. **其餘模板貼合度與歸屬檢討**：
   - **精準範例**：[#1040](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1040.json)（`variable_1`）、[#1043](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1043.json) 與 [#1105](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1105.json)（`linear_2`）、[#1044](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json)（雙標 `["binary-search/solution-space", "sliding-window/rolling-hash"]` 配 `solution-space_2`）、[#1047](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1047.json) 與 [#1111](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1111.json)（`matching_1`）、[#1048](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/1048.json)（`lis_1` 字串前驅轉移）、[#1049](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/1049.json)（`knapsack_2` 0-1 背包）、[#1052](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1052.json)（`variable_1`）、[#1061](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1061.json)（`union-find_1` 字典序導向合併）、[#1071](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/math/prime-gcd/1071.json)（`prime-gcd_2`）、[#1079](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/permutation/1079.json)（`permutation_2` 同層去重計前綴）、[#1081](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/1081.json) 與 [#1130](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/1130.json)（`standard_1`）、[#1089](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/1089.json)（`same-direction_1` 逆向覆寫）、[#1091](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1091.json) 與 [#1129](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1129.json)（`bfs_2` 八方向原地標記與雙色狀態分層 BFS）、[#1094](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-overlap/1094.json)（`max-overlap_1` 加權掃描線）、[#1124](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1124.json)（`subarray-sum_1` 前綴和首次索引）、[#1137](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1137.json)（`linear_1` 三狀態滾動）、[#1139](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/1139.json)（`grid_1` 雙表水平/垂直連續 1 長度）、[#1140](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/1140.json)（`interval_2` 後綴和極小極大記憶化）。
   - **模板歸屬提醒**：[#1109 Corporate Flight Bookings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/1109.json#L43-L51) 實作為標準 1D 差分陣列（`diff[first - 1] += seats; diff[last] -= seats` 后做前綴還原），目前比照 [#798](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/798.json) 與 [#995](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/995.json) 暫掛 `prefix-sum/range-sum_1.py`；此類題在該目錄已達 **3 題**，已具備充分實例可萃取獨立模板 `prefix-sum/diff-array_1.py`。
3. **紅字標註密度顯著反彈（`0.276 -> 0.426`）**：
   - 非 `misc`（`32` 題）平均密度從上期 `0.276` 升至 **`0.426`**，平均每題 `[MOD/NEW]` 增至 **`6.94`** 筆（上期 `4.50`）。僅 **`1` 題為 `0` 標註**（[#1123](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/lca/1123.json) 原樣套用 `lca_2.py` 合理），但密度 `> 0.40` 佔比躍升至 **`16/32`（`50.0%`）**（上期僅 `17.6%`），其中 **`8` 題超過 `0.55`**：[#1124](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1124.json)（`10/13 = 0.769`）、[#1110](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1110.json)（`15/20 = 0.750`）、[#1130](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/1130.json)（`8/12 = 0.667`）、[#1080](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1080.json)（`9/14 = 0.643`）、[#1081](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/1081.json)（`8/13 = 0.615`）、[#1105](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1105.json)（`9/15 = 0.600`）、[#1111](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1111.json)（`7/12 = 0.583`）、[#1129](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1129.json)（`15/26 = 0.577`）、[#1139](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/1139.json)（`9/16 = 0.562`）。
   - 相較之下，[#1044](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json)（`6/35 = 0.171`）、[#1079](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/permutation/1079.json)（`4/21 = 0.190`）與 [#1040](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1040.json)（`5/18 = 0.278`）維持克制且焦點明確；而 `#1124` 幾乎將迴圈每行皆標 `[MOD]`、`#1110` 對單純 `return node`/`forest.append(...)` 逐行標 `[NEW]`，使視覺重心被稀釋。
   - `misc`（`18` 題）平均標註密度為 **`0.266`**（平均 `3.39` 筆），僅 `1/18`（`#1046` `6/11 = 0.545`）超過 `0.40`。

### 1.4 跨里程碑量化趨勢（LC #1–#1140）

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`23.5%`) | `0.293` | `5.05` | `8` | `11` (`28.2%`) |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` (`30.0%`) |
| **LC #101–#150** | `50` | `47` | `3` (`6.0%`) | `0.312` | `4.96` | `9` | `17` (`36.2%`) |
| **LC #151–#224** | `50` | `38` | `12` (`24.0%`) | `0.388` | `5.50` | `4` | `18` (`47.4%`) |
| **LC #225–#315** | `50` | `30` | `20` (`40.0%`) | `0.239` | `3.90` | `6` | `5` (`16.7%`) |
| **LC #316–#387** | `50` | `25` | `25` (`50.0%`) | `0.334` | `5.04` | `1` | `8` (`32.0%`) |
| **LC #388–#447** | `50` | `23` | `27` (`54.0%`) | `0.378` | `6.61` | `2` | `8` (`34.8%`) |
| **LC #448–#506** | `50` | `22` | `28` (`56.0%`) | `0.455` | `7.86` | `1` | `15` (`68.2%`) |
| **LC #507–#581** | `50` | `26` | `24` (`48.0%`) | `0.478` | `7.38` | `3` | `19` (`73.1%`) |
| **LC #582–#667** | `50` | `28` | `22` (`44.0%`) | `0.435` | `6.64` | `0` | `15` (`53.6%`) |
| **LC #668–#725** | `50` | `31` | `19` (`38.0%`) | `0.422` | `8.77` | `2` | `19` (`61.3%`) |
| **LC #726–#788** | `50` | `30` | `20` (`40.0%`) | `0.314` | `5.37` | `0` | `5` (`16.7%`) |
| **LC #789–#839** | `50` | `26` | `24` (`48.0%`) | `0.325` | `5.65` | `0` | `2` (`7.7%`) |
| **LC #840–#889** | `50` | `29` | `21` (`42.0%`) | `0.314` | `4.69` | `2` | `9` (`31.0%`) |
| **LC #890–#939** | `50` | `31` | `19` (`38.0%`) | `0.302` | `4.87` | `0` | `6` (`19.4%`) |
| **LC #940–#989** | `50` | `35` | `15` (`30.0%`) | `0.295` | `4.74` | `0` | `4` (`11.4%`) |
| **LC #990–#1039** | `50` | `34` | `16` (`32.0%`) | `0.276` | `4.50` | `2` | `6` (`17.6%`) |
| **LC #1040–#1140** | **`50`** | **`32`** | **`18` (`36.0%`)** | **`0.426`** | **`6.94`** | **`1`** | **`16` (`50.0%`)** |
| **全庫合計** | **`901`** | **`566`** | **`335` (`37.2%`)** | **`0.343`** | **`5.62`** | **`48`** | **`195` (`34.5%`)** |

---

## 2. 高難度題組深度審查（Rating >= 2200 與全部 Hard + 2000–2199 重點）

### 2.1 Rating >= 2200 梯隊全數深度檢驗（`4` 題）

本視窗包含 **`4` 題 `Rating >= 2200`** 高難度題目（`1` 題 Medium + `3` 題 Hard，共 `36` 筆測資），逐行檢驗演算法正確性、邊界條件、複雜度與模板對齊：

1. **[#1040 Moving Stones Until Consecutive II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1040.json#L36-L57)（Rating `2455.8` 本視窗最高分, Medium, `sliding-window/variable_1.py`, 18L, `D=0.278`）**：
   - **端點空隙與 `n - 1` 緊密孤點不變量**：先排序 `stones`；計算 `max_moves = max(stones[-1] - stones[1], stones[-2] - stones[0]) - n + 2` 精確對應第一步必須放棄一端最外側空隙，之後逐格填滿其餘空位（依題設 `n >= 3`，索引不越界）。滑動視窗維護座標跨度 `stones[right] - stones[left] + 1 <= n`，特判 `window_size == n - 1 and stones[right] - stones[left] + 1 == n - 1`（例如 `[1, 2, 3, 10]`）：此時若將孤點直接移至連續段旁會使其仍為端點而違法，故必為 `2` 步（反例 `[1, 2, 4, 10]` 跨度為 `4 == n` 則落入 `else` 分支正確給出 `1` 步）。
   - **複雜度與測資覆蓋**：`time: O(n log n)`、`space: O(1) auxiliary (O(n) for sorting)` 誠實精確（`0.16 ms`）；`11` 筆測資涵蓋連續 `0` 步、孤點 `[1, 100, 101, 102]`、`n - 1` 缺口 `1` 步 `[1, 2, 3, 5]` 與 `10^9` 大座標邊界，零瑕疵。
2. **[#1044 Longest Duplicate Substring](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json#L50-L87)（Rating `2428.8`, Hard, `binary-search/solution-space_2.py`＋雙標 `sliding-window/rolling-hash`, 35L, `D=0.171`）**：
   - **雙模數 Rabin-Karp 與 `best_start` 單調收斂不變量**：字母映射至 `1..26` 避開 `'a' = 0` 前導零碰撞（如 `"a"` vs `"aa"`），採用 `base = 131` 搭配雙質數模數 `(10^9 + 7, 10^9 + 9)` 消除碰撞風險。二分搜尋區間設為 `[1, n - 1]`（若 `n == 1` 則 `left = 1 > right = 0`，`max_len = 0` 安全回傳 `""`）。`best_start` 僅在 `key in seen` 成功命中時寫入並立刻 `return True`，因此最後一次失敗嘗試不會覆寫先前較短可行長度的 `best_start`，迴圈結束時 `s[best_start : best_start + (left - 1)]` 必對應最大可行長度。
   - **複雜度、測資與微瑕**：`time: O(n log n)`、`space: O(n)` 嚴格最優（`0.39 ms`）；`9` 筆測資搭配 `longestDupSubstringTest` 涵蓋重疊重複（`"aaaaa" -> 4`、`"ababa" -> 3`、`"abcabcabc" -> 6`）與無重複（`"abcd" -> 0`）。**唯一 P1 格式微瑕為 [L27–L28](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json#L27-L28) 將 `entryPoint` 置於 `variableMapping` 之前**。
3. **[#1096 Brace Expansion II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1096.json#L41-L62)（Rating `2348.5`, Hard, `stack/matching_1.py`, 20L, `D=0.300`）**：
   - **作用域堆疊與半環（Union / Cartesian Concatenation）求值**：每層維護已完成逗號聯集 `res` 與當前串接項次 `cur`（初值 `{""}` 作為串接單位元）；遇 `'{'` 推入外層 `(res, cur)` 並重置內層；遇 `','` 將 `cur` 併入 `res` 並重置 `cur = {""}`；遇 `'}'` 完成內層聯集 `res.update(cur)`，彈出外層 `(prev_res, prev_cur)` 計算笛卡兒積 `{a + b for a in prev_cur for b in res}` 賦給 `cur` 並還原 `res = prev_res`；字母則後綴附著至 `cur` 全元素。實測驗證巢狀逗號 `{a,{b,c}}`、連續乘積 `{a,b}{c,d}` 與後綴字元 `{{a,b}}e` 皆無誤。
   - **複雜度與測資**：`time: O(M * N + M log M)`、`space: O(M * N)`（`summary` 已註明 `M` 含中間步驟最大相異字串數；`0.16 ms`，`8` 筆測資），邏輯與標註克制度俱佳。
4. **[#1125 Smallest Sufficient Team](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1125.json#L42-L64)（Rating `2250.9`, Hard, `dp/bitmask_1.py`, 20L, `D=0.500`）**：
   - **字典前向位元遮罩背包**：因 `n <= 16`，以 `skill_to_bit` 將候選人技能壓縮為 `person_mask`；`person_mask == 0` 直接跳過無效人員，對 `list(dp.items())` 快照執行 0/1 轉移並跳過 `next_mask == used_mask` 的冗餘狀態；`len(team) + 1 < len(dp[next_mask])` 更新最短團隊列表。
   - **複雜度與測資**：`time: O(m * n * 2^n)`、`space: O(n * 2^n)` 精準反映最壞狀態複製成本（每組團隊長度至多 `n`、`0.44 ms`）；`8` 筆測資搭配 `smallestSufficientTeamTest` 涵蓋空技能人員 `[]`、`n = 1` 與單人全包邊界。僅標註偏密（`10/20 = 0.500`）。

### 2.2 其餘 Hard 與 `2000–2199` 重點題組檢驗（`#1074, #1092, #1095, #1106` 及 `#1081, #1049, #1131, #1140, #1105`）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與風險深度評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#1074](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1074.json) | Number of Submatrices That Sum to Target（`2189.4`, Hard） | `prefix-sum/subarray-sum_1`（19L, `0.368`） | 枚舉上下邊界 `(r1, r2)` 壓縮為一維欄總和 `col_sums`，完全復用 `subarray-sum_1`（含負數與 `0` 矩陣全覆蓋）；`O(m^2 * n)` / `O(n)` 準確對齊 `m, n <= 100` 題限（`0.24 ms`，`8` 筆含 `1x1`、單列、單欄與全零矩陣）。 | **降維清晰，零瑕疵** |
| [#1092](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/1092.json) | Shortest Common Supersequence（`1976.7`, Hard） | `dp/lcs_1`（30L, `0.300`） | 完整沿用 `lcs_1` 建表後從 `(m, n)` 反向回溯並補齊殘餘前綴；`str1[i-1] == str2[j-1]` 優先對角單輸出、`dp[i-1][j] >= dp[i][j-1]` 保優收斂，恆得長度 `m + n - LCS`；`O(M * N)` / `O(M * N)`（`0.35 ms`，`8` 筆經 `shortestCommonSupersequenceTest` 驗證）。 | **結構標準，回溯嚴密** |
| [#1095](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/1095.json) | Find in Mountain Array（`1827.1`, Hard） | `binary-search/bound_1`（28L, `0.357`） | 三段式下界二分：先於 `[0, n-1]` 藉 `get(mid) < get(mid+1)` 找唯一峰頂 `peak`（`left < right` 保證 `mid+1 < n`），次搜左遞增坡 `[0, peak]` 保證最小索引，未命中再搜右嚴格遞減坡 `[peak+1, n-1]`（反轉條件 `get(mid) > target`）。`n <= 10^4` 最多約 `58` 次 `get()` 遠低於 `100` 上限；`O(log n)` / `O(1)`（`0.21 ms`，`8` 筆）。 | **互動介面安全高效** |
| [#1106](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1106.json) | Parsing A Boolean Expression（`1880.4`, Hard） | `stack/matching_1`（25L, `0.280`） | 省略 `','` 與 `'('` 而以邏輯運算子 `'!'/'&'/'|'` 充當作用域界標；遇 `')'` 彈出層內 `'t'/'f'` 至運算子並即時歸約推回，單一字面值 `'t'/'f'` 亦自然收斂；`O(N)` / `O(N)`（`0.19 ms`，`10` 筆）。 | **簡潔無冗餘狀態** |
| [#1081](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/1081.json) | Smallest Subsequence of Distinct Characters（`2184.5`, Medium） | `monotonic-stack/standard_1`（13L, `0.615`） | `last_idx` + `in_stack` 單調遞增棧（同 LC `#316`）；`O(n)` / `O(1)`（固定 26 小寫字母；`0.17 ms`，`8` 筆）。僅標註偏密（`8/13`）。 | **演算法最優；可精簡標註** |
| [#1049](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/1049.json) | Last Stone Weight II（`2092.5`, Medium） | `dp/knapsack_2`（12L, `0.417`） | 等價轉化為子集差最小化 `target = total // 2` 0-1 背包；反向遍歷容量防重複選取；`O(n * target)` / `O(target)`（`0.17 ms`，`9` 筆含單元素與全偶數差）。 | **標準 0-1 背包變形** |
| [#1131](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1131.json) | Maximum of Absolute Value Expression（`2059.4`, Medium） | `misc`（12L, `0.250`） | 絕對值展開對稱性去重，僅枚舉 `(s1, s2) in {(±1, ±1)}` 固定 `+i` 符號（變號三項等同互換 `i, j`），求 `max(val) - min(val)`；`O(n)` / `O(1)`（`0.17 ms`，`6` 筆）。 | **數學對稱性化簡極佳** |
| [#1140](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/1140.json) | Stone Game II（`2035.0`, Medium） | `dp/interval_2`（17L, `0.471`） | 後綴和 `suffix[i]` + `@lru_cache(None)` Minimax `suffix[i] - dfs(i+x, max(m, x))`；`i + 2*m >= n` 早停全取；`O(n^3)` / `O(n^2)`（`0.24 ms`，`6` 筆）。 | **記憶化賽局狀態嚴謹** |
| [#1105](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1105.json) | Filling Bookcase Shelves（`2014.3`, Medium） | `dp/linear_2`（15L, `0.600`） | 倒序掃描同層書籍維護 `width` 與 `max_h`，超寬即 `break`；`O(n^2)` / `O(n)`（`0.18 ms`，`6` 筆）。僅標註偏密（`9/15`）。 | **前綴切分正確無誤** |

---

## 3. `solutions/misc/` 審查、零引用盤點與 `auto_added` 覆蓋率

### 3.1 `#1040–#1140` 共 `18` 題 `misc` 歸類逐題檢視（`0` 題明確錯置，附聚類建議）

本視窗 `misc` 佔比為 **`36.0%`（`18/50`）**，延續近九個視窗的穩定低檔；全庫累計 `335/901`（`37.2%`）。逐題檢視全數 `18` 題，對照現有 `61` 個模板皆無明確錯置（惟 `#1128` 與 `hashmap/lookup` 高度鄰近，見下述），分類如下：

- **數學構造、位元進位與數值對稱（`6` 題）**：
  - `#1041 Robot Bounded In Circle`（`1521.2`, Medium）：四向向量模擬一輪後檢查回到原點或朝向改變。
  - `#1073 Adding Two Negabinary Numbers`（`1806.6`, Medium）：負二進位加法 `rem = total & 1; carry = -(total >> 1)` 去前導零。
  - `#1103 Distribute Candies to People`（`1287.1`, Easy）：餘數輪轉發放模擬。
  - `#1104 Path In Zigzag Labelled Binary Tree`（`1544.8`, Medium）：`bit_length()` 求層高＋層內鏡像映射 `(3 * (1 << level) - 1 - label) // 2`。
  - `#1131 Maximum of Absolute Value Expression`（`2059.4`, Medium）：4 組符號展開求極差。
  - `#1138 Alphabet Board Path`（`1410.5`, Medium）：5 欄 `divmod` 座標定位＋固定 `U -> L -> R -> D` 移動順序避開 `'z'` 第 5 列空位。
- **計數排序、字串掃描與直方統計（`7` 題）**：
  - `#1051 Height Checker`（`1303.0`, Easy）與 `#1122 Relative Sort Array`（`1188.6`, Easy）：兩題皆採有界計數陣列（`[0] * 101` / `[0] * 1001`）線性展開比對，與過往 `#164, #274, #451` 等共同指向待萃取模板 `sorting/counting-sort_1`（或 `bucket-sort_1`）。
  - `#1053 Previous Permutation With One Swap`（`1633.2`, Medium）：右往左尋降序樞紐並取最大合法小於元的最左位置交換。
  - `#1078 Occurrences After Bigram`（`1274.8`, Easy）：`text.split()` 三連詞掃描。
  - `#1093 Statistics from a Large Sample`（`1471.6`, Medium）：`256` 桶直方圖計算極值、加權平均、眾數與 `(total_cnt + 1) // 2`／`(total_cnt + 2) // 2` 雙順位中位數（`O(K)`）。
  - `#1108 Defanging an IP Address`（`1084.1`, Easy）：`address.replace(".", "[.]")`。
  - `#1128 Number of Equivalent Domino Pairs`（`1332.6`, Easy）：以 `key = min(a, b) * 10 + max(a, b)` 正規化並用 `counts = [0] * 100` 單趟累計 `pairs += counts[key]`。本題單趟統計模式極類似已歸入 `hashmap/lookup_1` 之 [#1010](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/1010.json)，但因 `lookup_1.py` 定義為補數配對（`complement = target - num`），而本題屬「規範化鍵值配對計數」（同 `#1072`、`#447`），故維持 `misc` 屬合理邊界；未來若擴增 `hashmap/lookup_3`（canonical-key counting）可一併收編 `#447, #1072, #1128`。
- **貪婪、堆積模擬與圖著色（`5` 題）**：
  - `#1042 Flower Planting With No Adjacent`（`1712.4`, Medium）：度數 `<= 3` 保證 4 色貪心一次成立，無須 DFS/BFS 遞迴搜尋，維持 `misc` 合理。
  - `#1046 Last Stone Weight`（`1172.7`, Easy）：`heapq` 負值模擬最大堆積反覆取出兩最重石頭（全庫 `misc` 累積已達 **`18` 題含 Heap 標籤**，如 `#347, #502, #621, #692, #703, #767, #1046, #1054`，為下一批高優先新模板萃取候選）。
  - `#1054 Distant Barcodes`（`1701.6`, Medium）：僅找最高頻眾數後偶／奇索引交錯填寫（`O(n)` 免排序，結構與 `#767` 一致）。
  - `#1072 Flip Columns For Maximum Number of Equal Rows`（`1797.6`, Medium）：各列與首元 XOR 正規化後取最高頻次。
  - `#1090 Largest Values From Labels`（`1501.1`, Medium）：依數值降序排序後受限 `useLimit` 貪心選取。

### 3.2 零引用 Pattern／Variant 盤點與 `auto_added` 覆蓋率

1. **零引用 Pattern（維持僅 `1` 個 `user` 預備模板）**：
   - **`graph/mst`**（含 `mst_1.py` Kruskal、`mst_2.py` Prim）— 後續於 `#1489`、`#1584` 等免費題可啟用（註：`#1168` 雖為 MST 但屬 `paid_only`）。
2. **零引用 Variant（維持 `6` 支，全為 `user` 變體）**：
   - `graph/mst_1`, `graph/mst_2`, `dp/number-of-lis_2`（BIT 版）, `graph/dijkstra_2`（限步版）, `interval/max-overlap_2`（Min-Heap 版）, `quick-select/partition_1`（Lomuto 版）。
3. **`auto_added` 覆蓋率**：**`24/24`（`100%`）** `auto_added` Pattern 與 **`40/40`（`100%`）** `auto_added` Variant 皆有活躍解題實例引用（最低引用數皆為 `1`）。

---

## 4. 驗證器現況覆核與 `#1141–#1199` 前瞻實掃

### 4.1 本視窗驗證器實裝覆核與細節檢視（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）

本視窗自 `02c9093` 起共新增 `1` 個互動類別與 `7` 支性質驗證器，實測全數正確運作，惟細節檢視仍發現 `3` 項可補強點：
1. **已上線之互動類別與 7 支性質驗證器**：
   - **`MountainArray`**（[L490–L505](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L490-L505), [L604](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L604), [L950–L951](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L950-L951)）：精準追蹤 `.get()` 次數並於超過 `maxGetCalls`（預設 `100`）拋出 `AssertionError`。
   - **`gardenNoAdjTest`**（[L1258–L1266](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1258-L1266)）：逐邊檢查 `1..4` 嚴格整數花色與相鄰不等條件，嚴密無漏。
   - **`longestDupSubstringTest`**（[L1267–L1275](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1267-L1275)）：透過 `_s.find(actual, _first + 1) != -1` 正確相容重疊型重複子字串（如 `"banana"` 之 `"ana"` 與 `"aaaaa"` 之 `"aaaa"`）。
   - **`distantBarcodesTest`**（[L1276–L1284](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1276-L1284)）：驗證整數型別、`sorted` 多重集等價性與相鄰條碼不等。
   - **`shortestCommonSupersequenceTest`**（[L1285–L1295](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1285-L1295)）：以單指標疊代器 `_is_subseq` 檢驗 `str1`、`str2` 雙雙為子序列且長度等於最小超序列長度 `expected`。
   - **`maxDepthAfterSplitTest`**（[L1296–L1315](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1296-L1315)）：實時追蹤兩組子序列括號平衡度 `_bal`（禁負值且終態皆為 `0`）與最大巢狀深度 `max(_max_d) == expected`。
   - **`smallestSufficientTeamTest`**（[L1316–L1325](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1316-L1325)）：檢查索引合法性（`type(i) is int`、無重複且在範圍內）、團隊人數等於 `expected` 且技能聯集覆蓋 `_req`。
   - **`alphabetBoardPathTest`**（[L1326–L1353](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1326-L1353)）：逐步模擬移動並於每步立即檢查 `0 <= _r < len(_board) and 0 <= _c < len(_board[_r])`，確保經由 `'z'`（`(5, 0)`）時絕不踏出第 5 列空位，同時比對總長度與輸出字串等於 `_target`。
2. **新驗證器微瑕（P1）與歷史延續待辦**：
   - **`MountainArray.get(index)` 負索引未擋（[L496–L502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L496-L502)）**：目前直接回傳 `self._arr[index]`，若錯誤解傳入 `-1` 會靜默回傳最末項而非拋出越界錯誤；應先檢查 `if not (0 <= index < len(self._arr)): raise IndexError(...)`。
   - **新驗證器 `expected` 型別相容性**：`longestDupSubstringTest`、`shortestCommonSupersequenceTest`、`maxDepthAfterSplitTest`、`smallestSufficientTeamTest` 與 `alphabetBoardPathTest` 目前皆假設 `expected` 為 `int`（長度／深度／人數；且 `expected == 0` 未以 `type(expected) is int` 排除 `False`），若日後有人填入範例字串／陣列型 `expected` 會直接判定失敗；宜比照標準支援 `(expected if type(expected) is int else len(expected))`（`maxDepthAfterSplitTest` 亦可從範例陣列推導深度）。
   - **[L850](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L850) 輔助符號排除清單**：自上期建議後新增了 `MountainArray`，該清單仍未排除 `Employee`、`Master`、`NestedInteger` 與 `MountainArray`。
   - **歷史延續項目**：`#888`/`#889`/`#927` 性質驗證器、`advantageShuffleTest`/`shortestSuperstringTest` 範例型 `expected` 相容、`linked_to_list`（[L273–L280](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L273-L280)）成環斷言、`run_class_commands` `methodTreeOutputs`／鏈表回傳、`treeNodeLookupArgs` `None` 斷言、`ns` `try ... finally` 清理、統計容差與靜態規則納入自動化檢查。

### 4.2 `#1141–#1199` 全區題庫前瞻實掃（`28` 題免費演算法題 + `12` Database + `2` Concurrency + `17` `paid_only`）

結合 GraphQL 與 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 對 `#1141–#1199` 共 `59` 個題號進行唯讀實掃：
- **跳題清單（共 `31` 題）**：
  - **`non_algorithm:Database`（`12` 題）**：`#1141, #1142, #1148, #1149, #1158, #1159, #1164, #1173, #1174, #1179, #1193, #1194`。
  - **`non_algorithm:Concurrency`（`2` 題）**：`#1188, #1195`。
  - **`paid_only`（`17` 題）**：`#1150, #1151, #1152, #1153, #1165, #1166, #1167, #1168, #1176, #1180, #1181, #1182, #1183, #1196, #1197, #1198, #1199`。
- **免費演算法題（共 `28` 題）**：`#1143–#1147, #1154–#1157, #1160–#1163, #1169–#1172, #1175, #1177–#1178, #1184–#1187, #1189–#1192`。其中 **`#1143 Longest Common Subsequence` 無 Rating（亦無 Contest，建檔時須比照 `#1061` 設定 `"rating": null` 並省略 `contest` 欄位）**，其餘 `27` 題皆有完整 Rating。

#### A. P0 必備之多重合法解與邊界驗證器（`2` 題）

| 優先級 | 題號與題目（難度 / Rating） | 多重合法解／特殊輸出特性 | 建議實作規格（`validate_solution.py`） |
| :---: | :--- | :--- | :--- |
| **P0** | **#1171 Remove Zero Sum Consecutive Nodes from Linked List**（Medium / `1782.3`） | Linked List 輸入／輸出且**允許多組等效刪除結果**（如 `[1,2,-3,3,1]` 可回 `[3,1]` 或 `[1,2,1]`） | 新增 **`removeZeroSumSublistsTest`**：於 `linkedListOutput: true` 轉回陣列後，驗證 (1) `actual` 中無任何非空連續子陣列總和為 `0`（前綴和無重複）；(2) `head` 可分割保留出 `actual` 且其餘移除片段可劃分為零和連續子區段（或對小測資輔以 `expectedAny`） |
| **P0** | **#1192 Critical Connections in a Network**（Hard / `2084.7`） | 回傳無向圖橋邊清單 `list[list[int]]`，**順序任意且每條邊 `[u, v]` 與 `[v, u]` 皆合法**（既有 `unordered: true` 無法正規化邊內順序） | 新增 **`criticalConnectionsTest`**（或通用 **`unorderedEdgePairs`**）：驗證 `actual` 每一項皆為長度 `2` 之 `int` 列表，且將每條邊正規化為 `[min(u, v), max(u, v)]` 後排序比對等於正規化排序後的 `expected` |

#### B. 既有驗證器支援與高難／模板預警（`#1141–#1199`）

- **既有驗證器可直接支援之設計類、樹類與無序題目（`6` 題）**：
  - `classCommands: true` 設計題（`3` 題）：`#1146 Snapshot Array`（Medium / `1770.9`）、`#1157 Online Majority Element In Subarray`（Hard / `2205.4`）、`#1172 Dinner Plate Stacks`（Hard / `2110.0`）— 既有 `run_class_commands` 直接支援（均為基本型別傳參與回傳）。
  - `treeInputs: ["root"]`（`2` 題）：`#1145 Binary Tree Coloring Game`（Medium / `1741.5`）、`#1161 Maximum Level Sum of a Binary Tree`（Medium / `1249.9`）。
  - `unordered: true`（`1` 題）：`#1169 Invalid Transactions`（Medium / `1658.7`，回傳 `list[str]` 順序任意，支援重複字串 `sorted(actual) == sorted(expected)`）。
- **高難題組與模板預警（`Rating >= 2000` 共 `5` 題，全為 Hard）**：
  - `Rating >= 2200`（`3` 題）：`#1187 Make Array Strictly Increasing`（`2315.6`, 排序＋二分置換狀態 DP）、`#1178 Number of Valid Words for Each Puzzle`（`2234.0`, 位元遮罩子集枚舉）、`#1157 Online Majority Element In Subarray`（`2205.4`, 值域索引二分＋摩爾投票線段樹／隨機採樣）。
  - `2000–2199`（`2` 題）：`#1172 Dinner Plate Stacks`（`2110.0`, 雙堆／最小堆追蹤未滿棧與非空最右棧）、`#1192 Critical Connections in a Network`（`2084.7`, Tarjan 橋邊 DFS）。另有 `#1143`（無 Rating，適配 `dp/lcs_1` 或 `lcs_2`）及 `#1162`（`1666.3`，多源 `graph/bfs_2`）。

---

## 5. 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 `#1141–#1199` 實作前優先補齊之驗證器
1. **實作 `#1171` 與 `#1192` 性質驗證器（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 新增 **`removeZeroSumSublistsTest`**（`#1171` 鏈結串列零和消除多重合法解）與 **`criticalConnectionsTest`**／`unorderedEdgePairs`（`#1192` 無向邊方向正規化＋集合排序比對），確保進入 `#1141–#1199` 時不因多重合法解卡關。
   - **建檔提醒**：預先標記 **`#1143 Longest Common Subsequence`** 為無評分題（`"rating": null` 且省略 `contest` 鍵）。
2. **收尾歷史驗證器與安全網缺口（延續自 `audit_800`/`audit_850`）**：
   - 補齊 `fairCandySwapTest`（`#888`）、`constructPrePostTest`（`#889`）、`threeEqualPartsTest`（`#927`）、`advantageShuffleTest`（[L1125](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1125)）與 `shortestSuperstringTest`（[L1206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1206)）相容性；為 `linked_to_list`（[L273–L280](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L273-L280)）補成環拋錯斷言；補齊 `methodTreeOutputs`、`treeNodeLookupArgs` `None` 斷言、[L850](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L850) 排除清單（含 `Employee`/`Master`/`NestedInteger`/`MountainArray`）與 `try ... finally` 清理 `ns`。

#### P1 — 本視窗驗證器微修、格式對齊與新模板萃取
1. **修補本視窗驗證器與 JSON 細節**：
   - 在 `MountainArray.get(index)`（[L496–L502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L496-L502)）加入 `0 <= index < len(self._arr)` 邊界斷言，防止負索引靜默繞回；使 `longestDupSubstringTest`、`shortestCommonSupersequenceTest`、`maxDepthAfterSplitTest`、`smallestSufficientTeamTest` 與 `alphabetBoardPathTest` 以 `type(expected) is int` 同時相容整數與範例字串／陣列型 `expected`。
   - 調整 [#1044](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json#L27-L28)（與歷史 [#1011](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1011.json#L17-L20)）鍵序，將 `entryPoint` 移至 `summary` 之後；同步收尾歷史 [#855](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/855.json#L5)／[#879](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/879.json#L5) 簡體 `titleZh`、[#1012](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1012.json) 改歸 `dp/digit`、[#1001](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/1001.json#L63) `.get(..., 0)` 避免零鍵膨脹及 [#1032](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/1032.json#L22-L34) 屬性前綴。
   - 於 `validate_solution.py` 納入簡體字符、`variableMapping` AST 存在性與 `devPreview` 同步檢查，從源頭自動化把關。
2. **正式萃取已累積 3+ 題之高價值新模板**：
   - 優先萃取 **`prefix-sum/diff-array_1.py`**（收編 `#798`, `#995`, `#1109` 三題），並續推 **`heap/top-k_1.py`**（或 `heap/greedy`，收斂 `misc` 中 `#347, #692, #703, #767, #1046, #1054` 等 18 題堆積應用）、**`sorting/counting-sort_1.py`**（收編 `#164, #274, #451, #1051, #1122`）、`dp/grid_2.py` 與 `design/ring-buffer_1.py`。

#### P2 — 紅字標註克制回穩與知識庫收尾
1. **收斂紅字標註密度（針對 `> 0.55` 高密題回調至 `0.25–0.38` 目標帶）**：檢視 `#1124`（`0.769`）、`#1110`（`0.750`）、`#1130`（`0.667`）、`#1080`（`0.643`）、`#1081`（`0.615`）、`#1105`（`0.600`）等過度逐行標註案例，後續批次應僅對「與原模板之語意／狀態／流程偏離」加註 `[MOD]`/`[NEW]`，避免替單純 `return` 或輔助條件逐行上色。
2. **統計容差收緊與知識庫收尾**：補齊 `rectPointTest`、`circlePointTest`、`rand10Test` 嚴格型別檢查；修復歷史 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 與 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 標註微瑕；補齊 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) `36` 個 `user` Pattern 空 `devNote` 及 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `11` 處 `TODO`。
