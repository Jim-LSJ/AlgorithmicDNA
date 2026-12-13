# AlgorithmicDNA 950 題里程碑品質審查報告（LC #1–#1235，聚焦 #1141–#1235）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `950` 題、共 `951` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 1236`；`skipped` 累計 `285` 題，其中 `#1141–#1235` 新增 `45` 題跳題，含 `25` 題 `paid_only`、`17` 題 `non_algorithm:Database`、`3` 題 `non_algorithm:Concurrency` `#1188, #1195, #1226`；全庫累計 `192` 題 `paid_only`、`82` 題 `Database`、`4` 題 `Shell`、`7` 題 `Concurrency`；`failed = {}`）。
  - *視窗邊界說明*：前次 [audit_900.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_900.md)（提交 `5359392`）已審查至 `#1140`（累計 `900` 題／`901` 份），故 950 題里程碑之**新增實作視窗為 LC `#1141–#1235`（`50` 題）**；自 `5359392` 至 `HEAD`（`256953b`）共異動 `53` 檔（`50` 份新解、`progress.json`、`PATTERN_INDEX.md` 與 `scripts/validate_solution.py`），既有 `<= #1140` 解題檔零異動。
- **本視窗統計（LC `#1141–#1235`）**：共 `50` 題新解（`32` 題非 `misc`、`18` 題 `misc`，`misc` 佔比 `36.0%`；難度分布為 `11` 題 Easy、`25` 題 Medium、`14` 題 Hard，Hard 數量較上期倍增）；累計 `338` 筆測資（平均每題 `6.76` 筆，範圍 `4–10` 筆）。**`47/50`（`94.0%`）收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1182.0–2418.6`、平均 `1683.6`，涵蓋 `Weekly Contest 148` 至 `Weekly Contest 159`；`3` 題無評分題目 [#1143](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/1143.json)、[#1206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1206.json)、[#1227](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1227.json) 均正確設定 `"rating": null` 並省略 `contest` 欄位）。本視窗含 **`4` 題 `Rating >= 2200` 高難度題目**（全數為 Hard：`#1203` `2418.6`、`#1187` `2315.6`、`#1178` `2234.0`、`#1157` `2205.4`）、**`7` 題 `2000–2199` 準高難度題目**（`6` 題 Hard + `1` 題 Medium）、`3` 題 `< 2000` Hard 與 `1` 題無評分 Hard（`#1206`）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。全庫零引用資源維持 **`1` 個 `user` Pattern（`graph/mst`）與 `6` 支 `user` Variant**；全部 **`24/24`（`100%`）`auto_added` Pattern 與 `40/40`（`100%`）`auto_added` Variant 維持 100% 實戰引用率**。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`951/951` 全數 `[PASS]`**（`validate_file` 實測總耗時 `4868.45 ms`，歷史最慢仍為 `#479` `2657.45 ms` 與 `#488` `944.77 ms`；本視窗 `47/50` 皆 `< 1 ms`，僅 `3` 題含極限測資之 DP 題目略高：`#1155` `30.84 ms`、`#1220` `21.54 ms`、`#1223` `16.79 ms`）；`npx tsc --noEmit --incremental false` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 推導輸出**完全逐字元一致**（`950` 題／`951` 筆／`285` 跳題／`61` 個 Pattern）；本次審查嚴格遵守唯讀限制，僅寫入本報告 [audit_950.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_950.md)。

> [!NOTE]
> **`audit_900.md` 追蹤落地總結與本視窗核心結論（0 個 P0 阻礙）**：
> - **本視窗已兌現項目**：
>   1. **紅字標註密度控制達標（`0.426 -> 0.243`，100% 合規 `<= 35%`）**：非 `misc` 平均密度由上期 `0.426` 大幅回落至 **`0.243`**（中位數 `0.263`、最大值 `0.333`），`> 0.35` 與 `> 0.40` 佔比雙雙歸零（**`0/32`**，上期 `> 0.40` 高達 `50.0%`）。
>   2. **預告 P0 性質驗證器如期上線並擴充 1 支**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1354-L1422) 已實作 `removeZeroSumSublistsTest`（`#1171`）、`criticalConnectionsTest`（`#1192`）與 `sortItemsTest`（`#1203`），數學判定邏輯嚴密；`#1143` 亦依預警正確設定 `"rating": null` 且省略 `contest`。
>   3. **繁體中文、鍵序與 `binary-tree/dfs` 紀律維持零退化**：`#1141–#1235` 達成 **`50/50` 零簡體洩漏**、**`50/50` 標準鍵序**、**`50/50` `devPreview` 同步**，且 [#1145](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1145.json) 精準對位 `dfs_3.py`，將 `binary-tree/dfs` 連續零誤選紀錄推進至 **`31/31`（`#589–#1145`）**。
> - **本視窗新發現項目（P0 = 0 / P1 = 3 / P2 = 1，另有延續自 `audit_900` 之歷史收尾項目）**：
>   1. **P0（本視窗 `0` 項）**：新區間 `#1141–#1235` 無任何演算法錯誤、驗證失敗、幻影變數鍵或簡體字洩漏。
>   2. **P1（本視窗 `3` 項）**：(a) [#1234](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1234.json#L17) 實作為最短合法視窗（收縮同時更新 `min_len`），應對齊 `patterns/sliding-window/variable_3.py` 而非 `variable_1.py`；(b) `5` 題類別／節點設計題（`#1146, #1157, #1172, #1206, #1233`）於 `variableMapping` 使用裸屬性鍵（如 `"history"`、`"stacks"`、`"children"`）而未帶 `self.`/`node.` 前綴（嚴格 AST 對齊率 `45/50`，雖無任何不存在的幻影鍵）；(c) `audit_900` 提出之 `MountainArray.get` 負索引越界防護、新驗證器 `expected` 型別相容性與 `L850` 輔助符號排除清單尚未套用至 `validate_solution.py`。
>   3. **P2（本視窗 `1` 項＋歷史延續）**：[#1202](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1202.json#L33) 使用無 rank/size 合併之路徑減半並查集（承襲 `union-find_1.py`），理論最壞複雜度寫 `O((n + m) * log n)` 較 `alpha(n)` 更嚴謹；另延續 `audit_900` 之 `prefix-sum/diff-array_1` 萃取與歷史 JSON／Cheatsheet 收尾。

---

## 1. 里程碑增量總覽（`900 -> 950`，LC `#1141–#1235`）

### 1.1 進度狀態、跳題分布與評分校準

1. **進度與檔案結構對帳（[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)）**：
   - `completed`：`950` 題（較 900 里程碑 `+50` 題）；解題 JSON 總檔數 `951` 份（僅 `#42` 採雙解）。
   - `nextProblemId`：`1236`；`failed`：`{}`。
   - `skipped`：累計 `285` 題（`+45` 題），本視窗新增明細：
     - `paid_only`：`25` 題（`#1150–#1153, #1165–#1168, #1176, #1180–#1183, #1196–#1199, #1213–#1216, #1228–#1231`；全庫累計 `192` 題）。
     - `non_algorithm:Database`：`17` 題（`#1141–#1142, #1148–#1149, #1158–#1159, #1164, #1173–#1174, #1179, #1193–#1194, #1204–#1205, #1211–#1212, #1225`；全庫累計 `82` 題）。
     - `non_algorithm:Concurrency`：`3` 題（`#1188, #1195, #1226`；全庫累計 `7` 題；另 `Shell` 維持 `4` 題）。
2. **Zerotrac `rating` 與 `contest` 校準**：
   - 逐一比對 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與全庫 `951` 份 JSON：**`951/951`（`100%`）完全精確一致**，且全庫 **0 筆** `"contest": null` 或多餘 `contest` 欄位。
   - 本視窗 `50` 題難度與評分級距分布（`47` 題有評分、`3` 題無評分）：
     - **無 Rating（`3` 題）**：`#1143`（Medium）、`#1206`（Hard）、`#1227`（Medium）— 均設 `"rating": null` 並省略 `contest`。
     - **`< 1600`（`20` 題）**：`11` 題 Easy（`1182.0–1489.0`）與 `9` 題 Medium（`1249.9–1597.2`）。
     - **`1600–1999`（`16` 題）**：`13` 題 Medium（`1653.7–1877.9`）與 `3` 題 Hard（`#1220` `1729.6`、`#1163` `1864.1`、`#1147` `1912.1`）。
     - **`2000–2199`（`7` 題）**：`1` 題 Medium（`#1201` `2039.1`）與 `6` 題 Hard（`#1223` `2008.4`、`#1210` `2022.5`、`#1235` `2022.9`、`#1224` `2050.7`、`#1192` `2084.7`、`#1172` `2110.0`）。
     - **`>= 2200`（`4` 題，全為 Hard）**：`#1157`（`2205.4`）、`#1178`（`2234.0`）、`#1187`（`2315.6`）、`#1203`（`2418.6`）。

### 1.2 模板庫覆蓋率與 `auto_added` 利用率（[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json)）

| 資源類型 | 總數 | `user` 數量 | `auto_added` 數量 | 全庫零引用數 | `auto_added` 實戰引用率 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pattern** | `61` | `37` | `24` | `1`（`graph/mst`） | **`24/24`（`100%`）**（最低引用 `1` 次：`design/lru-cache`） |
| **Variant** | `106` | `66` | `40` | `6`（全為 `user`：`mst_1`, `mst_2`, `number-of-lis_2`, `dijkstra_2`, `max-overlap_2`, `partition_1`） | **`40/40`（`100%`）**（最低引用 `1` 次：`array/cyclic-sort_1` 等） |

---

## 2. 標註紀律與紅字高亮密度（LC `#1141–#1235`）

### 2.1 `<= 35%` 紅字密度控制驗收（`0.426 -> 0.243`）

以與 [audit_900.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_900.md) 完全相同的定義（含 `[[mod|...]]` 或 `[[new|...]]` 之程式碼行數 ／ 非空白程式碼總行數）進行測量，結果顯示上期 P2 提出的標註密度收斂目標已徹底落實：

| 指標（非 `misc` 解題） | `#990–#1039` (`34`) | `#1040–#1140` (`32`, 上期反彈) | **`#1141–#1235` (`32`, 本期)** | 變化與驗收結論 |
| :--- | :---: | :---: | :---: | :--- |
| **平均紅字密度（Mean）** | `0.276` | `0.426` | **`0.243`** (`0.2428`) | 較上期下降 **`-0.183`（-43.0%）**，創近年最低水準 |
| **中位數紅字密度（Median）** | — | — | **`0.263`** (`0.2632`) | 分佈高度集中於 `0.20–0.31` 目標帶 |
| **最高紅字密度（Max）** | — | `0.769` (`#1124`) | **`0.333`** (`#1190`, `#1220`) | 全面低於 `35%` 紅線 |
| **平均 `[MOD/NEW]` 筆數** | `4.50` | `6.94` | **`4.44`** | 回歸克制精準 |
| **`0` 標註題數** | `2` | `1` | **`1`**（[#1143](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/1143.json) 原樣套用 `lcs_1.py`） | 合理保留零偏離基準 |
| **密度 `> 0.35` 題數（佔比）** | — | — | **`0/32`（`0.0%`）** | **`<= 35%` 控制 100% 達標** |
| **密度 `> 0.40` 題數（佔比）** | `6` (`17.6%`) | `16` (`50.0%`) | **`0/32`（`0.0%`）** | 較上期 `50.0%` 徹底歸零 |

- 本視窗密度最高前五名仍保持在 `0.300–0.333` 健康區間：[#1190](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1190.json)（`4/12 = 0.333`）、[#1220](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/1220.json)（`4/12 = 0.333`）、[#1162](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1162.json)（`7/22 = 0.318`）、[#1145](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1145.json)（`5/16 = 0.312`）、[#1235](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1235.json)（`4/13 = 0.308`）；高難度長碼如 [#1203](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/1203.json)（`5/41 = 0.122`）與 [#1233](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/1233.json)（`4/27 = 0.148`）更僅針對核心結構偏離標註，可讀性極佳。
- `misc`（`18` 題）平均紅字密度為 **`0.288`**（中位數 `0.289`、最高 `0.500`、平均 `3.72` 筆），全庫 `951` 筆合計非 `misc` 平均密度同步降至 **`0.338`**（`> 0.40` 佔比由 `34.5%` 降至 **`32.6%`**）。

### 2.2 標註語法衛生檢驗（`#1141–#1235` vs 全庫 `951` 筆）

| 檢驗項目 | `#1141–#1235` (`50`) | 全庫 (`951`) | 實測明細 |
| :--- | :---: | :---: | :--- |
| `[[core\|...]]` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| 殘留未剝離標記／語法破損 | **`0` 檔** | **`0` 檔** | `strip_annotations` 後零殘留 |
| 欄位內含字面 `\|` 拆欄 | **`0` 筆** | **`1` 檔** | 僅歷史 [#242](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 殘留 `Σ\|)` |
| 說明欄（第 3／4 欄）含巢狀 `]]` | **`0` 筆** | **`0` 筆** | 程式碼欄（第 2 欄）另有 `7` 筆含 Python 巢狀索引／型別註解 `]]`（如 `#1187` `next_dp[arr2[idx]]`、`#1190` `stack = [[]]`），因 `ANNO_RE` 與 [shiki.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/shiki.ts#L26) 皆須匹配三組 `\|` 後方閉合 `]]`，實測編譯與前端規則皆安全解析 |
| 第 3 欄純英文、第 4 欄含繁中漢字 | **50/50 合規** | **951/951 合規** | 零空欄、第 3 欄零 CJK、第 4 欄全含 CJK |
| 註解方括號截斷 | **`0` 筆** | **`1` 檔** | 僅歷史 [#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 殘留 `s[right` / `s[left` |

---

## 3. `solutions/misc/` 審查與模板聚類盤點

### 3.1 `misc` 總量與 `#1141–#1235` 共 `18` 題逐題檢視

全庫 `misc` 累計 **`353/951`（`37.1%`）**（較 900 里程碑 `37.2%` 微降 `0.1%`），本視窗為 **`18/50`（`36.0%`）**。逐題審視全部 `18` 題程式碼與標籤，對照現有 `61` 個模板確認**無明確錯置**，分類與聚類評估如下：

1. **數學、幾何、機率與陣列性質（`6` 題）**：
   - [#1154](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1154.json) *Day of the Year*（`1199.4`, Easy）：格里高利曆閏年判斷與月日累計（`O(1)`）。
   - [#1184](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1184.json) *Distance Between Bus Stops*（`1234.4`, Easy）：環狀總和 `min(cw, total - cw)`。
   - [#1185](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1185.json) *Day of the Week*（`1382.5`, Easy）：以 `1971-01-01`（週五）基準計算天數取餘。
   - [#1217](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1217.json) *Minimum Cost to Move Chips to The Same Position*（`1407.5`, Easy）：奇偶位置同餘免費聚集後取 `min(even_cnt, odd_cnt)`。
   - [#1227](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1227.json) *Airplane Seat Assignment Probability*（`null`, Medium）：對稱性腦筋急轉彎 `1.0 if n == 1 else 0.5`。
   - [#1232](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1232.json) *Check If It Is a Straight Line*（`1247.3`, Easy）：向量外積 `(x - x0) * dy != (y - y0) * dx` 避開除零與浮點誤差。
2. **計數、貪心與模擬（`9` 題）**：
   - [#1144](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1144.json) *Decrease Elements To Make Array Zigzag*（`1558.7`, Medium）：奇／偶索引波谷獨立貪心計算 `moves[i & 1]`。
   - [#1160](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1160.json) *Find Words That Can Be Formed by Characters*（`1205.7`, Easy）：`Counter` 字元頻率包含比對。
   - [#1169](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1169.json) *Invalid Transactions*（`1658.7`, Medium）：以 `by_name` 雜湊分桶進行雙迴圈交叉比對並按原索引保留重複無效交易（雖使用 `defaultdict(list)`，但目的為兩兩條件校驗而非 `hashmap/lookup_2` 的正規化分組輸出，維持 `misc` 尚屬合理邊界）。
   - [#1189](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1189.json) *Maximum Number of Balloons*（`1182.0`, Easy）：瓶頸計數 `min(b, a, l//2, o//2, n)`。
   - [#1200](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1200.json) *Minimum Absolute Difference*（`1198.6`, Easy）：排序後單趟蒐集相鄰最小差值數對。
   - [#1207](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1207.json) *Unique Number of Occurrences*（`1195.8`, Easy）：`len(counts) == len(set(counts.values()))`。
   - [#1221](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1221.json) *Split a String in Balanced Strings*（`1219.5`, Easy）：貪心零點切分。
   - [#1222](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1222.json) *Queens That Can Attack the King*（`1391.7`, Medium）：由王出發八方向射線撞擊即停。
   - [#1224](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1224.json) *Maximum Equal Frequency*（`2050.7`, Hard）：雙層頻率桶 `count` + `freq` 單趟校驗三種等頻削除條件（詳見第 4.2 節）。
3. **高價值未來模板候補題目（`3` 題）**：
   - [#1172](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1172.json) *Dinner Plate Stacks*（`2110.0`, Hard）：`self.stacks` + 惰性清理 `min-heap` 追蹤最左未滿堆疊；使 `misc` 中 `Heap (Priority Queue)` 標籤累積至 **`19` 題**、`Design` 累積至 **`25` 題**。
   - [#1178](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1178.json) *Number of Valid Words for Each Puzzle*（`2234.0`, Hard）：`sub = (sub - 1) & rest_mask` 位元遮罩子集枚舉；使 `misc` 中 `Bit Manipulation` 累積至 **`24` 題**，未來可評估萃取 `bit/submask_1` 或併入 `bit/tricks`。
   - [#1206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1206.json) *Design Skiplist*（`null`, Hard）：多層機率跳表資料結構設計。
   - 另提醒 `prefix-sum/range-sum` 目錄內已有 `#798, #995, #1109` 三題差分陣列仍暫掛 `range-sum_1.py`（本視窗新增的 [#1177](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/1177.json) 則為正統 1D XOR 前綴區間查詢，確屬 `range-sum_1.py`）。

---

## 4. 高難度題組深度審查（`Rating >= 2200` 與全部 Hard + `2000–2199`）

### 4.1 `Rating >= 2200` 梯隊全數深度檢驗（`4` 題）

1. **[#1203 Sort Items by Groups Respecting Dependencies](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/1203.json#L43-L94)（Rating `2418.6` 本視窗最高分, Hard, `graph/topo-sort_1.py`, 41L, `D=0.122`）**：
   - **雙層 Kahn's BFS 拓撲與跨組重複邊安全處理**：先將未分組項目（`group[i] == -1`）指派獨立編號 `m .. group_id - 1`，確保跨組依賴圖涵蓋所有節點；隨後同步建置項目圖 `item_graph` 與跨組有向圖 `group_graph`（僅在 `group[prev] != group[curr]` 時加邊）。縱使不同項目對產生相同跨組平行邊，每次加邊均同步累加 `group_indegree` 並在出隊時逐一扣減，不影響 Kahn's BFS 正確性。兩層皆以 `len(order) == len(graph)` 嚴格判環；最後依 `item_order` 分桶再依 `group_order` 串接，保證同組相鄰且滿足全部依賴。
   - **複雜度、測資與標註**：`time: O(n + m + E)`、`space: O(n + m + E)` 精確無誤；`6` 筆測資經 `sortItemsTest` 驗收涵蓋組內成環、跨組成環、單項目與純 `-1` 組；僅對 `5` 處核心偏離標註（`0.122`），極度克制。
2. **[#1187 Make Array Strictly Increasing](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1187.json#L39-L64)（Rating `2315.6`, Hard, `dp/linear_2.py`, 19L, `D=0.263`）**：
   - **滾動字典 DP 與貪心上界二分不變量**：先對 `arr2` 執行 `sorted(set(arr2))` 消除重複值；以 `dp = {-1: 0}` 作為哨兵（依 LC #1187 題設 `0 <= arr1[i], arr2[i] <= 10^9`，`-1` 嚴格小於一切合法元素）。每步枚舉 `(prev, ops)` 並分支「保留 `x`（若 `x > prev`）」與「替換為 `arr2[bisect_right(arr2, prev)]`（貪心保留後續最大可行空間）」，中途 `not dp` 即早停回傳 `-1`。
   - **複雜度與測資**：`time: O(n^2 log m)`（實際每層狀態數受 `min(n, m)` 約束）、`space: O(n + m)` 準確；`8` 筆測資覆蓋全零 `[0, 0, 0]`、無解 `-1`、單元素 `0` 步與首項替換。
3. **[#1178 Number of Valid Words for Each Puzzle](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1178.json#L41-L70)（Rating `2234.0`, Hard, `misc`, 23L, `D=0.217`）**：
   - **字母集合壓縮與 `2^6` 子遮罩枚舉**：預處理每個 `word` 為 26 位元遮罩並過濾 `popcount > 7` 之無效單字，避免冗餘鍵膨脹。查詢每個 7 字元 `puzzle` 時固定或入首字母位元 `first_bit`，利用 `sub = (sub - 1) & rest_mask` 不重不漏走訪其餘 `6` 字母的所有 `63` 個非空子集並加上空子集 `first_bit`。
   - **複雜度與測資**：`time: O(W * L + P * 2^6)`、`space: O(W)` 精確；`4` 筆測資含重複單字與全不匹配 `0`。
4. **[#1157 Online Majority Element In Subarray](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/1157.json#L51-L101)（Rating `2205.4`, Hard, `segment-tree/standard_1.py`, 41L, `D=0.293`）**：
   - **具結合律之 Boyer-Moore 線段樹＋二分頻率驗算**：依 LC #1157 題設 `1 <= arr[i] <= 2 * 10^4` 及 `2 * threshold > right - left + 1`，以 `(0, 0)` 作為不相交區間單位元安全無碰撞（當兩區間票數抵銷歸零時返回 `(c1, 0)`，後續 `bisect_right - bisect_left` 必因 `occ < threshold` 安全回傳 `-1`）；查詢期藉 `self.pos[cand]` 兩次二分在 `O(log n)` 精確驗證出現次數，達成 100% 確定性 `O(n)` 建樹、`O(log n)` 查詢（不依賴隨機抽樣機率成功）。
   - **唯一微瑕**：[L25–L27](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/1157.json#L25-L27) `variableMapping` 鍵 `"n"`, `"tree"`, `"pos"` 未加 `self.` 前綴。

### 4.2 其餘全部 Hard 與 `2000–2199` 題組檢驗（`11` 題）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與風險深度評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#1172](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1172.json) | Dinner Plate Stacks（`2110.0`, Hard） | `misc`（33L, `0.212`） | `stacks` + 惰性刪除最小堆積 `avail`；嚴格維持「僅在 `capacity -> capacity - 1` 推回 `avail`、`>= len(stacks)` 或滿時惰性彈出」不變量，對 `capacity == 1` 亦正確；`O(log n)` 均攤（`5` 筆測資）。僅 `variableMapping` 缺 `self.` 前綴。 | **狀態不變量嚴密** |
| [#1192](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/1192.json) | Critical Connections in a Network（`2084.7`, Hard） | `graph/dfs_1`（25L, `0.280`） | 標準 Tarjan 找橋 DFS，略過直系 `parent` 邊、樹邊回溯取 `min(low[node], low[neighbor])` 並以 `low[neighbor] > disc[node]` 判橋、回邊取 `disc[neighbor]`；`O(V + E)` / `O(V + E)`（`6` 筆經 `criticalConnectionsTest` 驗證）。 | **教科書級實作** |
| [#1224](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1224.json) | Maximum Equal Frequency（`2050.7`, Hard） | `misc`（24L, `0.292`） | 雙層計數 `count` + `freq` 單趟校驗三種刪除一項後等頻條件，含全相同 `[1,1,1,1]`（落入情況三 `freq[4] == 1` 且 `freq[3] * 3 + 4 == 4`）與全相異（情況一）；`O(n)` / `O(n)`（`9` 筆測資）。 | **三條件完備無漏** |
| [#1201](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1201.json) | Ugly Number III（`2039.1`, Medium） | `binary-search/solution-space_1`（24L, `0.208`） | 三集合排容原理 + `lcm` 預計算 + `[1, 2*10^9]` 下界二分；Python 大整數無溢位風險；`O(log(max(a,b,c)) + log(2*10^9))` / `O(1)`（`8` 筆含 `n=10^9` 與 `a=b=c`）。 | **邊界與溢位安全** |
| [#1235](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1235.json) | Maximum Profit in Job Scheduling（`2022.9`, Hard） | `dp/linear_2`（13L, `0.308`） | 依結束時間排序後以 `bisect_right(ends, s, 0, i - 1)` 找最大相容前綴 `j`（即使 `i = 1` 邊界傳入 `hi = 0` 仍安全回 `0`）；`O(n log n)` / `O(n)`（`8` 筆含同端點與 `10^9` 時間）。 | **加權排程極簡精準** |
| [#1210](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1210.json) | Minimum Moves to Reach Target with Rotations（`2022.5`, Hard） | `graph/bfs_2`（33L, `0.273`） | `(r, c, ori)` 雙態逐層 BFS，旋轉時同步驗證斜對角與鄰格兩格皆為 `0`，完整覆蓋水平／垂直移動與順逆時針旋轉；`O(n^2)` / `O(n^2)`（`7` 筆含 `2x2` 與死路 `-1`）。 | **狀態轉移無死角** |
| [#1223](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/1223.json) | Dice Roll Simulation（`2008.4`, Hard） | `dp/state-machine_1`（15L, `0.267`） | `dp[face][k]` 狀態切片右移 `[other_ways] + dp[face][:-1]`，對 `rollMax == 1`（`[:-1]` 為空串列）及 `n == 1` 均自然正確；`O(n * M)` / `O(M)`（`8` 筆含 `n = 5000`）。 | **切片轉移極簡優雅** |
| [#1147](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1147.json) | Longest Chunked Palindrome Decomposition（`1912.1`, Hard） | `two-pointers/converging_1`（16L, `0.250`） | 最短前後綴貪心對向收斂，`left == right or left_chunk` 補中央單段；`O(n^2)` / `O(n)`（`8` 筆含單字元與全同字元）。 | **貪心切分無誤** |
| [#1163](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/1163.json) | Last Substring in Lexicographical Order（`1864.1`, Hard） | `two-pointers/same-direction_1`（15L, `0.267`） | 最大後綴同向雙指標＋偏移量 `k`（Duval 思想），失配時一次淘汰 `[i, i + k]` 或 `[j, j + k]`；真線性 `O(n)` / `O(1)`（`8` 筆）。 | **最優線性演算法** |
| [#1220](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/1220.json) | Count Vowels Permutation（`1729.6`, Hard） | `dp/state-machine_1`（12L, `0.333`） | 5 狀態固定轉移表 `moves` 滾動取模；`O(n)` / `O(1)`（`7` 筆含 `n = 20000`）。 | **對位精準** |
| [#1206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1206.json) | Design Skiplist（`null`, Hard） | `misc`（53L, `0.170`） | `MAX_LEVEL=16, P=0.5` 哨兵頭跳表，`erase` 以 `is not node` 依物件身分精準斷開單一重複節點並收縮空頂層；期望 `O(log n)` / `O(n)`（`5` 筆含重複值多刪與 `0` 值邊界）。僅 `variableMapping` 缺 `self.`/`node.` 前綴。 | **重複值刪除嚴謹** |

---

## 5. 一致性、迴歸檢查與驗證器覆核

### 5.1 繁體中文、AST `variableMapping` 與 `binary-tree/dfs` 紀律

1. **繁體中文純淨度（ICU `Hans-Hant` 全庫掃描）**：
   - `#1141–#1235`（`50` 題）跨 `titleZh`、`summary`、`variableMapping`、`annotatedCode` 與 `devPreview` 達成 **`50/50` 零簡體字洩漏**（ICU 僅將 `#1145`「獨占」與 `#1157`「占絕大多數」之標準台灣正體「占」字列為異體對應，無簡體誤用）。全庫仍僅餘歷史 [#855](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/855.json#L5)（「考场就座」）與 [#879](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/879.json#L5)（「盈利计划」）兩筆待修。
2. **AST `variableMapping` 對齊檢驗（`50/50` 零幻影鍵；`45/50` 嚴格前綴對齊）**：
   - 以 Python `ast` 解析剝離標記後的程式碼：本視窗 `50/50` **無任何不存在於程式碼中的幻影／遺留模板鍵**（全庫實存識別字／屬性達 `876/951`，其餘 `75` 題皆為歷史遺留）。
   - 然而，本視窗有 **`5` 題類別／節點設計題（`10` 個鍵）** 將實例／節點屬性以「裸屬性鍵」寫入 `variableMapping`，未加 `self.` 或 `node.` 前綴（同歷史 [#1032](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/1032.json#L24-L25)）：
     - [#1146](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/1146.json#L24)：`"history"`（應為 `self.history`）
     - [#1157](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/1157.json#L25-L27)：`"n"`, `"tree"`, `"pos"`（應為 `self.n`, `self.tree`, `self.pos`）
     - [#1172](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1172.json#L22-L23)：`"stacks"`, `"avail"`（應為 `self.stacks`, `self.avail`）
     - [#1206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1206.json#L20-L22)：`"head"`, `"forward"`（應為 `self.head`, `node.forward`）
     - [#1233](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/1233.json#L22-L23)：`"children"`, `"is_end"`（應為 `node.children`, `node.is_end`）
3. **`binary-tree/dfs` 變體紀律與其餘 `32` 題非 `misc` 模板對齊**：
   - [#1145 Binary Tree Coloring Game](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1145.json#L18) 須後序彙總左右子樹節點數 `1 + left + right` 並於節點 `x` 擷取 `left_size, right_size`，精準歸入 **`dfs_3.py`（Postorder）**，將 `#589–#1145` 之 `binary-tree/dfs` 零誤選紀錄推升至 **連續 `31/31`（`100%`）**。
   - 檢視本視窗其餘 `31` 題非 `misc` 歸屬：`30/31` 均精準對位（含 [#1155](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/1155.json) 分組背包歸 `knapsack_3`、[#1171](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1171.json) 兩趟前綴和哈希跳轉歸 `subarray-sum_1`、[#1177](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/1177.json) XOR 前綴奇偶查詢歸 `range-sum_1`、[#1186](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/kadane/1186.json) 與 [#1191](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/kadane/1191.json) 歸 `kadane_1`、[#1218](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1218.json) 與 [#1235](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1235.json) 歸 `linear_2`）；**惟一變體偏差為 [#1234 Replace the Substring for Balanced String](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1234.json#L17)**：其程式碼在條件合法時進入 `while` 迴圈收縮左界並於迴圈內更新 `min_len`，實為標準 `patterns/sliding-window/variable_3.py`（Min length valid window，同 `#76`, `#209`），卻誤掛 `variable_1.py`。
   - 另檢視 [#1202](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1202.json#L33)：實作承襲 `union-find_1.py`（路徑減半但未實作 union by rank/size），`complexity.time` 寫作 `alpha(n)` 略嫌樂觀（理論最壞均攤為 `O((n + m) * log n + n log n)`）。
4. **鍵序與 `devPreview` 同步**：`#1141–#1235` 達成 **`50/50` 標準鍵序**（歷史 `entryPoint` 前置異常維持 `12` 筆至 `#1044` 止）與 **`951/951` `devPreview` 逐行完全同步**。

### 5.2 `900 -> 950` 新增性質驗證器覆核（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1354-L1422)）

本視窗於 `scripts/validate_solution.py` 共新增 `3` 支性質驗證器，皆已完成結構審閱並通過全庫測試：
1. **`removeZeroSumSublistsTest`（[L1354–L1377](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1354-L1377)，用於 `#1171`）**：
   - 先檢驗 `actual` 前綴和 `_q` 互異（保證結果不含任何非空零和連續子串列）且總和 `_p[-1] == _q[-1]`；再以單調指標 `_pos` 逐一對齊保留元素並滿足 `_p[_pos] == _q[_t]`，由歸納法保證相鄰保留元素之間與尾端被刪除片段的總和皆精確為 `0`，同時正確相容多組等效合法解與全消 `[]`。
2. **`criticalConnectionsTest`（[L1378–L1390](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1378-L1390)，用於 `#1192`）**：
   - 嚴格檢查每條邊為長度 `2` 之 `int` 列表、依 `(min(u, v), max(u, v))` 正規化邊內方向後去重比對（`len(_act_edges) == len(set(_act_edges))`），防止 `[u, v]` 與 `[v, u]` 重複輸出。
3. **`sortItemsTest`（[L1391–L1422](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1391-L1422)，用於 `#1203`）**：
   - 無解時要求 `actual == []`；有解時驗證為 `0..n-1` 排列、滿足所有 `beforeItems` 有向依賴 `_pos[u] < _pos[v]`，並以 `_seen_groups` 驗證每個非 `-1` 群組在結果中佔據單一連續區間，完整支援多重合法拓撲序。
- **既有待修覆核**：`audit_900` 所列 `MountainArray.get()` 負索引防禦（[L496–L502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L496-L502)）、`longestDupSubstringTest` 等 `5` 支驗證器 `expected` 型別相容性（[L1267–L1353](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1267-L1353)）與 [L850](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L850) 輔助符號排除清單尚未補齊。

---

## 6. 分級行動建議（P0 / P1 / P2）與 `950 -> 1000` 展望

#### P0 — 本視窗零阻礙；下區間高難預警與歷史驗證器收尾
- **確認本視窗（`#1141–#1235`）有 `0` 個 P0 阻礙**：所有新解皆通過驗證、無簡體洩漏、無幻影鍵、標註密度全面壓低至 `<= 35%`。
- **歷史延續 P0 安全網**：仍建議補齊 `audit_800/850/900` 追蹤之 `fairCandySwapTest`（`#888`）、`constructPrePostTest`（`#889`）、`threeEqualPartsTest`（`#927`）、`linked_to_list` 成環斷言、`methodTreeOutputs`、`treeNodeLookupArgs` `None` 斷言與 `ns` `try ... finally` 清理。
- **下視窗（`950 -> 1000`）高難前瞻**：依 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 預覽，即將遭遇 **`#1240 Tiling a Rectangle with the Fewest Squares`（`2241.5`）**、**`#1246 Palindrome Removal`（`2203.2`）** 與 **`#1263 Minimum Moves to Move a Box to Their Target Location`（`2297.1`）**，建檔前若遇多重合法解題目應先補對應性質驗證器。

#### P1 — 本視窗模板對齊、AST 屬性前綴規範與驗證器硬化
1. **修正 [#1234](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1234.json#L17) 變體歸屬**：將 `templateVariant` 由 `patterns/sliding-window/variable_1.py` 改對齊 `patterns/sliding-window/variable_3.py`（最短合法視窗）。
2. **補齊 `5` 題類別／節點題之 `variableMapping` 前綴並納入自動化檢查**：為 [#1146](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/1146.json#L24)、[#1157](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/1157.json#L25-L27)、[#1172](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1172.json#L22-L23)、[#1206](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1206.json#L20-L22)、[#1233](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/1233.json#L22-L23)（及歷史 `#1032`）補上 `self.`/`node.` 前綴，並於 `validate_solution.py` 納入「AST 識別字／含前綴屬性存在性」、「簡體字元掃描」與「`devPreview` 同步」自動檢查。
3. **驗證器健壯性修補**：於 `MountainArray.get(index)` 加入 `0 <= index < len(self._arr)` 邊界檢查、於 `longestDupSubstringTest`..`alphabetBoardPathTest` 支援 `type(expected) is int` 雙型別相容，並於 [L850](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L850) 排除 `Employee`/`Master`/`NestedInteger`/`MountainArray`。
4. **模板萃取**：優先萃取 **`prefix-sum/diff-array_1.py`**（收編 `#798, #995, #1109`）與 **`heap/top-k_1.py`**（收斂 `misc` 累計 `19` 題堆積題目），續推 `sorting/counting-sort_1.py`。

#### P2 — 細節微調、密度維持與知識庫收尾
1. **維持 `<= 35%` 紅字密度紀律**：`950 -> 1000` 持續保持本期 `0.24–0.33` 精簡標註水準；另可視需要將 [#1202](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1202.json#L33) `complexity.time` 由 `alpha(n)` 微調為 `log n`（以貼合無 rank/size 合併實作）。
2. **歷史遺留收尾**：清理 [#855](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/855.json#L5)／[#879](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/879.json#L5) 簡體 `titleZh`、[#1011](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1011.json#L17-L20)／[#1044](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1044.json#L27-L28) 鍵序、[#1012](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1012.json) 改歸 `dp/digit`、[#1001](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/1001.json#L63) `.get(..., 0)`、[#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49)／[#242](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 標註微瑕，以及 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) `36` 個空 `user` `devNote` 與 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `11` 處 `TODO`。
