# AlgorithmicDNA 1,200 題里程碑品質審查報告（LC #1–#1560，聚焦 #1494–#1560）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `1,200` 題、共 `1,201` 份解題 JSON，全庫仍僅 `#42` 採雙解；`nextProblemId = 1561`；`skipped` 累計 `360` 題，其中 `#1494–#1560` 新增 `17` 題跳題，包含 `9` 題 `non_algorithm:Database` `#1495, #1501, #1511, #1517, #1527, #1532, #1543, #1549, #1555` 與 `8` 題 `paid_only` `#1500, #1506, #1516, #1522, #1533, #1538, #1548, #1554`；全庫累計 `223` 題 `paid_only`、`124` 題 `Database`、`4` 題 `Shell`、`9` 題 `Concurrency`；`failed = {}`）。
  - *視窗邊界說明*：前次 [audit_1150.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_1150.md)（基於 `f735366`／`35a9a08`）已完整審查至 `#1493`（累計 `1,150` 題／`1,151` 份，`nextProblemId = 1494`），故 1,200 題里程碑之**新增 50 題實作視窗為 LC `#1494–#1560`（`50` 題新解）**；自 `35a9a08` 至 `HEAD`（`6bd3edd`，橫跨 `8aa2ce4` 至 `6bd3edd` 共 `10` 個批次 Commit）共異動 `52` 檔（`50` 份新解、`progress.json` 與 `PATTERN_INDEX.md`），既有 `<= #1493` 解題檔、`patterns/`、`scripts/` 與 `src/` 全數零異動（工作區僅存先前提報之 `Code Interview Cheetsheet.*` 既有追蹤狀態）。
- **本視窗統計（LC `#1494–#1560`）**：共 `50` 題新解（`14` 題非 `misc`、`36` 題 `misc`，`misc` 佔比由上期 `58.0%` 升至 `72.0%`；難度分布為 `13` 題 Easy、`24` 題 Medium、`13` 題 Hard）；累計 `323` 筆測資（平均每題 `6.46` 筆，範圍 `4–8` 筆）。**`50/50`（`100.0%`）全數收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1154.8–2576.0`、平均 `1701.0`，橫跨 `Biweekly Contest 29–33` 與 `Weekly Contest 195–203` 共 `14` 場競賽；全庫 `1,201` 份檔案與評分表 `0` 筆誤差）。本視窗高難度題目密度顯著攀升，含 **`7` 題 `Rating >= 2200` 超高難度題目**（`#1531` `2576.0`、`#1499` `2456.4`、`#1521` `2383.8`、`#1520` `2362.6`、`#1505` `2336.5`、`#1498` `2276.4` Medium、`#1542` `2221.7`）、**`4` 題 `2000–2199`**（`#1515` `2157.0`、`#1547` `2116.5`、`#1494` `2081.8`、`#1553` `2048.1`），以及 **`3` 題 `< 2000` Hard**（`#1537` `1961.5`、`#1526` `1872.0`、`#1510` `1786.9`）。
- **模板庫規模與活化維持**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。全庫持續保持 **`61/61`（`100%`）已註冊 Pattern 零引用歸零**；零引用資源僅餘原有 `5` 支 `user` Variant（`mst_2`, `number-of-lis_2`, `dijkstra_2`, `max-overlap_2`, `partition_1`）；全部 **`24/24`（`100%`）`auto_added` Pattern 與 `40/40`（`100%`）`auto_added` Variant 持續維持 100% 實戰引用率**，本視窗實際取用 `5` 個 `auto_added` Pattern（`5` 題）與 `5` 支 `auto_added` Variant（`5` 題）。
- **自動驗證結果**：於系統環境 `Python 3.9.6` 執行 `python3 -m py_compile patterns/*/*.py`（退出碼 `0`）與 `python3 scripts/validate_solution.py --all`，**`1201/1201` 全數 `[PASS]`**（`validate_file` 實測總耗時 `4697.15 ms`，歷史最慢仍為 `#479` `2541.37 ms` 與 `#488` `900.68 ms`；本視窗 **`48/50` `< 1 ms`**、最慢僅 `#1494` `20.32 ms` 與 `#1531` `3.96 ms`）；`npx tsc --noEmit --incremental false` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 全文 `661` 行與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 推導輸出**完全逐字元一致**；本次審查嚴格遵守唯讀限制，僅寫入本報告 [audit_1200.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_1200.md)。

> [!NOTE]
> **Milestone 1,200 核心結論（`0` 個新 P0／`4` 個新 P1／`4` 項視窗 P2 觀察；歷史遺留依原級追蹤）**：
> - **構建、語法與標註密度連續三期達標（`0` 個新 P0）**：`1,201/1,201` 解題 JSON 與 `patterns/*/*.py` 於 `Python 3.9.6` 通過語法編譯與全量測試、`npx tsc --noEmit` 通過、`61/61` Pattern 維持 `100%` 實戰覆蓋。四大基礎紀律全面過關：(1) **高亮密度 `<= 35%`**：本視窗 `50/50` 全部合規（**`0/50` 超標**，非 `misc` 最高 `0.333`、平均 `0.257`；`misc` 最高 `0.333`、平均 `0.255`；全視窗平均 `0.256`）；(2) **`misc` `[[mod|...]]` 禁用**：`0/36`（`100%` 嚴守 `[[new|...]]`）；(3) **AST `variableMapping` 對齊**：`50/50` 無幻影鍵、無裸屬性鍵（本視窗 `0` 題 `Design` 類別題）；(4) **語系與 Python 3.9 規範**：`0` 筆 `[[core|...]]`、`0` 筆第 2 欄字面 `|`、`0` 筆純簡體字元、`0` 筆 Python 3.10+ 語法。
> - **`binary-tree/dfs` 嚴格映射推進至連續 `44/44` 零誤選**：本視窗唯一樹上 DFS 題 [#1530](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1530.json#L19) 精準採用由下而上回傳距離計數陣列之 `dfs_3`（Postorder），將 `#589–#1530` 零誤選連勝紀錄延續至 **`44/44`（`100%`）**。
> - **深度審查檢出 `4` 項本視窗 P1（建議於下輪合併／修正前收斂）**：
>   1. **演算法邊界缺陷**：[#1515](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1515.json#L40-L72)（`2157.0`, Hard）僅沿 4 個正交方向做座標搜尋，若質心或搜尋軌跡落入顧客資料點（不可微尖點）且滿足 $|g_x|, |g_y| \le 1 < \|g\|_2$，搜尋將過早停滯，實測誤差高達 **`0.12755`**（遠超 `1e-5` 容差）。
>   2. **高共識模板誤置 `misc`（`3` 題）**：[#1542](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1542.json)（`2221.7`, Hard，10-bit 前綴 XOR 奇偶遮罩）與 `#1371` 完全同構卻遺落 `misc`，應歸入 `prefix-sum/subarray-sum_1`；[#1544](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1544.json)（堆疊相鄰大小寫抵銷）與 `#1047` 完全同構，應歸入 `stack/matching_1`；[#1508](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1508.json)（最小堆 $n$ 路子陣列和歸併）顯式實作 K 路歸併，應歸入 `heap/k-way-merge_1`。
> - **視窗微瑕（`4` 項 P2）**：[#1531](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1531.json#L22-L36) 寫作「游程編碼」未依前期 `audit_1150.md` 提醒改為「遊程編碼」或「連串長度編碼」（另 `#1514/#1515/#1557` 含「算法」與 `#1514` 含「變量」）；[#1520](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1520.json#L71-L78) Phase 2 對應 `interval/max-non-overlapping_1`（唯 Phase 1 字元閉包佔主導）；`4` 處第 2 欄程式碼含雙重閉括號 `]]`（均安全通過 `ANNO_RE` 與 `shiki.ts`）；[#1559](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1559.json#L50-L58) 並查集僅含路徑壓縮而無按秩合併之理論標註細節。

---

## 1. 里程碑增量總覽（`1150 -> 1200`，LC `#1494–#1560`）

### 1.1 進度狀態、跳題分布與評分校準

1. **進度與檔案結構對帳（[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)）**：
   - `completed`：`1,200` 題（較 1,150 里程碑 `+50` 題，題號跨度 `1..1560`）；解題 JSON 總檔數 `1,201` 份（全庫僅 `#42` 採雙解：`monotonic-stack/standard/42.json` 與 `two-pointers/converging/42.json`）。
   - `nextProblemId`：`1561`；`failed`：`{}`。
   - `skipped`：累計 `360` 題（`+17` 題），本視窗新增包含 `9` 題 `non_algorithm:Database`（`#1495, #1501, #1511, #1517, #1527, #1532, #1543, #1549, #1555`）與 `8` 題 `paid_only`（`#1500, #1506, #1516, #1522, #1533, #1538, #1548, #1554`）。全庫跳題分類明細：`paid_only` `223` 題、`Database` `124` 題、`Concurrency` `9` 題、`Shell` `4` 題。
   - 驗證：`1,200 + 360 = 1,560`，與 `nextProblemId = 1561` 完全吻合；`1494..1560` 區間計 `67` 題（`50` 題 `completed` ＋ `17` 題 `skipped`），無任何遺漏或重複。
2. **Zerotrac `rating` 與 `contest` 校準**：
   - 逐一比對 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與全庫 `1,201` 份 JSON：**`1,201/1,201`（`100%`）完全精確一致**，且全庫 **0 筆** `rating` 誤差、**0 筆** `contest` 誤差或 `"contest": null`、**0 筆**無評分題目多餘 `contest` 欄位。
   - 本視窗 `50` 題難度與評分級距分布（`50/50` 全數具競賽評分，跨 `Biweekly Contest 29–33` 與 `Weekly Contest 195–203` 共 `14` 場競賽，平均分 `1701.0` 較上期 `1570.4` 明顯升高）：
     - **無 Rating**：`0` 題。
     - **`< 1600`（`21` 題）**：`13` 題 Easy（`1154.8–1508.1`）與 `8` 題 Medium（`1293.5–1512.3`）。
     - **`1600–1999`（`18` 題）**：`15` 題 Medium（`#1524` `1610.6`、`#1503` `1618.6`、`#1540` `1631.3`、`#1558` `1637.0`、`#1509` `1653.0`、`#1530` `1745.7`、`#1541` `1759.0`、`#1497` `1787.2`、`#1519` `1808.8`、`#1559` `1837.8`、`#1504` `1845.0`、`#1514` `1846.4`、`#1546` `1855.4`、`#1536` `1880.6`、`#1552` `1919.7`）與 `3` 題 Hard（`#1510` `1786.9`、`#1526` `1872.0`、`#1537` `1961.5`）。
     - **`2000–2199`（`4` 題，全為 Hard）**：`#1553`（`2048.1`）、`#1494`（`2081.8`）、`#1547`（`2116.5`）、`#1515`（`2157.0`）。
     - **`>= 2200`（`7` 題：`6` Hard ＋ `1` Medium）**：`#1542`（`2221.7`）、`#1498`（`2276.4`, Medium）、`#1505`（`2336.5`）、`#1520`（`2362.6`）、`#1521`（`2383.8`）、`#1499`（`2456.4`）、`#1531`（`2576.0`）。

### 1.2 模板庫覆蓋率與 `auto_added` 利用率（[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json)）

| 資源類型 | 總數 | `user` 數量 | `auto_added` 數量 | 全庫零引用數 | `auto_added` 實戰引用率 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pattern** | `61` | `37` | `24` | **`0`（`100%` 活化）** | **`24/24`（`100%`）**（最低引用 `1` 次：`design/lru-cache`） |
| **Variant** | `106` | `66` | `40` | `5`（全為 `user`：`mst_2`, `number-of-lis_2`, `dijkstra_2`, `max-overlap_2`, `partition_1`） | **`40/40`（`100%`）**（最低引用 `1` 次：`array/cyclic-sort_1`, `binary-tree/construct_2`, `design/lru-cache_1`, `graph/dfs_2`） |

- **本視窗 `auto_added` 實戰取用與活化狀態**：本視窗（`1150 -> 1200`）未新增 Pattern 或 Variant；`auto_added` 資源共取用 **`5` 個 `auto_added` Pattern（覆蓋 `5` 題）** 與 **`5` 支 `auto_added` Variant（覆蓋 `5` 題）**：
  - `monotonic-queue/standard`（`standard_1`，累計升至 `5` 題）：[#1499](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/1499.json)（`2456.4`）以代數改寫結合單調遞減雙端佇列維護 `(yi - xi, xi)` 最大值，成功如上期預警再度活化低頻 `auto_added` Pattern。
  - `two-pointers/converging`（`converging_1`，累計升至 `25` 題／該 Variant `19` 題）：[#1498](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1498.json)（`2276.4`）排序後以 `while left <= right:` 累計滿足極值總和上限之非空子序列數。
  - `dp/linear`（`linear_2`，累計升至 `34` 題／該 Variant `21` 題）：[#1510](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1510.json)（`1786.9`）改寫前綴切分迴圈為枚舉完全平方數步長 `k * k <= i` 判定博弈勝敗。
  - `graph/dfs`（`dfs_1`，累計升至 `21` 題／該 Variant `10` 題）：[#1519](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/1519.json)（`1808.8`）以無向樹 DFS 回傳 26 字母頻率表並自底向上合併。
  - `dp/interval`（`interval_2`，累計升至 `16` 題／該 Variant `9` 題）：[#1547](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/1547.json)（`2116.5`）補上頭尾端點 `0, n` 後套用頂向下 `@lru_cache(None)` 區間記憶化 DP。
- **整併評估**：全部 `24` 個 `auto_added` Pattern 與 `40` 支 `auto_added` Variant 持續維持 `100%` 實戰引用率，暫無須合併或淘汰。另有 `3` 題誤置 `misc` 題目（`#1542`, `#1544`, `#1508`）本應直接取用現有 `user` Pattern（詳第 3 節與第 5 節 P1）。
- [PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 全文 `661` 行經記憶體重建比對，與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 邏輯**逐字元 100% 一致**（`1200` 題／`1201` 筆／`360` 跳題／`61` 個 Pattern）；全庫 `1,201` 份解題檔之 `devPreview` 亦 **`1,201/1,201` 完全同步**。

---

## 2. 標註紀律、紅字高亮密度與語法／相容性檢驗

### 2.1 `<= 35%` 紅字密度控制驗收（`#1494–#1560` 與歷期比較）

沿用既有計算口徑（含 `[[mod|...]]` 或 `[[new|...]]` 之程式碼行數 ／ 剝離標記後非空白程式碼總行數）測量本視窗與全庫：

| 指標（非 `misc` 解題） | `#1311–#1368` (`22`, 1050) | `#1370–#1431` (`17`, 1100) | `#1432–#1493` (`21`, 1150) | **`#1494–#1560` (`14`, 本期)** | 變化與驗收結論 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **平均紅字密度（Mean）** | `0.229` (`0.2285`) | `0.265` (`0.2647`) | `0.259` (`0.2588`) | **`0.257` (`0.2571`)** | 連兩期微降，精簡穩定 |
| **中位數紅字密度（Median）** | `0.218` (`0.2183`) | `0.267` (`0.2667`) | `0.267` (`0.2667`) | **`0.264` (`0.2638`)** | 穩定維持 `0.26` 區間 |
| **最高紅字密度（Max）** | `0.417` (`#1325`: `5/12`) | `0.333` (`#1372`: `5/15`) | `0.316` (`#1463`: `6/19`) | **`0.333` (`#1524`: `4/12`)** | **全數嚴守 `<= 33.3%`，低於紅線** |
| **平均 `[MOD/NEW]` 筆數** | `4.36` | `4.82` | `5.05` | **`4.79`** | 僅標註核心轉移與初始化 |
| **`0` 標註題數** | `0` | `0` | `0` | **`0`** | 全數保留關鍵改寫標註 |
| **密度 `> 0.35` 題數（佔比）** | `1/22` (`4.5%`) | `0/17` (`0.0%`) | `0/21` (`0.0%`) | **`0/14` (`0.0%`)** | **連續三期零超標** |
| **密度 `> 0.40` 題數（佔比）** | `1/22` (`4.5%`) | `0/17` (`0.0%`) | `0/21` (`0.0%`) | **`0/14` (`0.0%`)** | **連續三期零超標** |

- **本視窗密度分布明細**：
  - **非 `misc`（`14` 題）**：無任何超標個案，最高僅 [#1524](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1524.json)（`4/12 = 0.333`）、[#1494](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1494.json)（`8/27 = 0.296`）與 [#1499](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/1499.json)（`5/17 = 0.294`）；高難或較長解法如 [#1559](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1559.json)（`4/22 = 0.182`）、[#1552](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/1552.json)（`4/20 = 0.200`）、[#1514](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/1514.json)（`6/24 = 0.250`）與 [#1547](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/1547.json)（`4/16 = 0.250`）皆高度節制。
  - **`misc`（`36` 題）**：平均紅字密度 **`0.255`（`0.2552`）**（中位數 `0.250`、平均 `3.31` 筆、最大值 **`0.333`**：`#1502` `3/9`、`#1509` `3/9`、`#1518` `1/3`、`#1523` `1/3`、`#1529` `3/9`、`#1545` `4/12`、`#1551` `1/3`；**`0/36` 超出 `35%`**）；`>= 2200` 各題如 `#1505`（`6/33 = 0.182`）、`#1520`（`6/32 = 0.188`）、`#1531`（`6/32 = 0.188`）、`#1521`（`3/13 = 0.231`）與 `#1542`（`5/18 = 0.278`）全數控制在 `28%` 以下。
  - **視窗合計與全庫總計**：本視窗全體 `50` 題平均密度 **`0.256`（`0.2557`）**（中位數 `0.261`、平均 `3.72` 筆、最大值 `0.333`、**`0/50` 超標**）。全庫 `1,201` 筆合計：非 `misc`（`704` 筆）平均續降至 **`0.324`（`0.3239`）**（`> 0.35` 佔比降至 `266/704 = 37.8%`、`> 0.40` 降至 **`196/704 = 27.8%`**），`misc`（`497` 筆）平均續降至 **`0.390`（`0.3897`）**（`> 0.35` 佔比降至 `210/497 = 42.3%`），全庫總平均由 `0.355` 續降至 **`0.351`（`0.3511`）**。

### 2.2 標註語法衛生、Python 3.9 相容性與繁體中文純淨度

| 檢驗項目 | `#1494–#1560` (`50`) | 全庫 (`1,201` + 模板/腳本) | 實測明細 |
| :--- | :---: | :---: | :--- |
| `[[core\|...]]` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| `misc` 誤用 `[[mod\|...]]` | **`0` 筆** | **`3` 檔（歷史）** | 本視窗 `36/36` 嚴守 `[[new\|...]]`；僅餘歷史 `#1346, #1356, #1362` |
| 殘留未剝離標記／破損 | **`0` 檔** | **`0` 檔** | Python `ANNO_RE` 與 JS [shiki.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/shiki.ts#L26) 剝離後零殘留 |
| 欄位內含字面 `\|` 拆欄 | **`0` 筆** | **`1` 檔** | 第 2/3/4 欄皆零 `\|`（僅歷史 [#242](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 殘留 `Σ\|)`） |
| 第 3／4 欄含巢狀 `]]` | **`0` 筆** | **`0` 筆** | 第 2 欄程式碼本視窗含 `4` 處雙重閉括號 `]]`（`#1496` `Set[Tuple[int, int]]`、`#1504` `heights[stack[-1]] >= h`、`#1505` `List[Deque[int]]`、`#1557` `not has_incoming[node]]`；全庫 `89` 處），經 Python 與 Node 實測均安全通過 `ANNO_RE` 與 `shiki.ts` |
| 第 3 欄純英文／第 4 欄含中文 | **`50/50` 合規** | **`1,201/1,201` 合規** | 第 3 欄 `0` 筆 CJK、第 4 欄 `100%` 含 CJK、零空欄 |
| 註解方括號截斷 | **`0` 筆** | **`1` 檔** | 僅含 `[1, max_gap + 1)`（`#1552`）與 `(prev, c]`（`#1504`）等數學半開區間記號；實際截斷僅餘歷史 [#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) |
| Python 3.9 相容性 | **`50/50` 合規** | **`100%` 合規** | AST 與正規掃描確認全庫解題、`patterns/**/*.py`、`scripts/*.py` 零 `X \| Y` 型別聯集、零 `int.bit_count()`、零 `match/case`、零 `pairwise`／`bisect(key=)`／`zip(strict=)`，且於 `Python 3.9.6` 全數編譯與執行通過 |
| 繁體中文純淨度（字元掃描＋Swift ICU `Hans-Hant`） | **`0` 純簡體字元**<br>（`1` 題術語待潤飾） | **`0` 視窗新漏**<br>（歷史 `#855, #879`） | 本視窗 `706` 個相異漢字字元掃描 **0 個純簡體字碼位**（`#1529` 「干擾」屬 ICU 誤報）；唯 Swift ICU 詞組層級檢出 [#1531](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1531.json#L31) `6` 處寫作「游程編碼」（`游->遊`，P2 術語微瑕） |

### 2.3 AST `variableMapping`、`devPreview`、`entryPoint` 與 `binary-tree/dfs` 嚴格映射檢查

1. **AST `variableMapping`、鍵序與 `entryPoint`（`50/50` 全項目滿分）**：
   - 以 Python `ast` 解析所有 `1,201` 份解題剝離碼：`#1494–#1560` **`50/50` 零幻影／遺留鍵**（`VAR_KEY_RE` 100% 合法，全庫歷史遺留鍵維持既有積壓）、**`50/50` 標準鍵序**（含全面補齊 `officialTags`）、**`50/50` `entryPoint` 潔淨**（全庫皆對應 `Solution` 方法或類別名稱），且 **`1,201/1,201` `devPreview` 逐行完全同步**。
   - **設計類別 `self.<attr>` 前綴紀律**：本視窗共 `0` 題 `Design` 類別題（`#1500` 依預期為 `paid_only` 跳題），故本視窗新增裸屬性鍵 `0` 筆（全庫歷史裸屬性鍵維持未新增狀態）。
2. **`binary-tree/dfs` 嚴格映射驗證（`#1530` 精準映射 -> 連勝 `44/44`）**：
   - [#1530 Number of Good Leaf Nodes Pairs](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1530.json#L19)（`1745.7`, Medium）：定義 `postorder(node)`，先處理空節點與葉節點（回傳 `counts[1] = 1`），再依序遞迴 `left = postorder(node.left)` 與 `right = postorder(node.right)`，於後序階段雙迴圈累加 `d1 + d2 <= distance` 之 `left[d1] * right[d2]` 至 `good_pairs`，並將距離右移一位 `counts[d + 1] = left[d] + right[d]` 向上回傳，嚴格映射 **`dfs_3.py`（Postorder）**。
   - 自 `#589` 至 `#1530` 共 **連續 `44/44`（`100%`）嚴格遵循 `dfs_1 = Inorder`、`dfs_2 = Preorder`、`dfs_3 = Postorder`**（全庫 `binary-tree/dfs` 共 `70` 題；含 `#1008` `preorder_build` 亦屬前序 `dfs_2`）。
3. **其餘 `13` 題非 `misc` 模板對齊核對**：
   - **`13/13` 歸屬與變體全數精準**：
     - `#1494` 課程先修位元遮罩子集枚舉 `dp/bitmask_1`（`O(3^n)` / `O(2^n)`）
     - `#1498` 排序後 `while left <= right:` `two-pointers/converging_1`（`O(n log n)` / `O(n)`）
     - `#1499` 改寫座標差為 `(y + x) + max(yi - xi)` 之單調遞減佇列 `monotonic-queue/standard_1`（`O(n)` / `O(n)`）
     - `#1504` 逐列直方圖高度 `heights[stack[-1]] >= h` 之單調遞增堆疊 `monotonic-stack/standard_1`（`O(m * n)` / `O(n)`）
     - `#1510` 枚舉完全平方數步長 `k * k <= i` 之零和博弈一維 DP `dp/linear_2`（`O(n * sqrt(n))` / `O(n)`）
     - `#1514` 機率取負模擬最大堆 Dijkstra `graph/dijkstra_1`（`O((V + E) log V)` / `O(V + E)`）
     - `#1519` 無向樹同標籤子樹計數 `graph/dfs_1`（`O(n)` / `O(n)`）
     - `#1524` 奇偶雙態前綴和 `prefix-sum/subarray-sum_1`（`O(n)` / `O(1)`）
     - `#1539` 陣列值減索引計算缺失正整數之下界二分 `binary-search/bound_1`（`O(log n)` / `O(1)`）
     - `#1546` 集合重置求最多不重疊目標子陣列 `prefix-sum/subarray-sum_1`（`O(n)` / `O(n)`）
     - `#1547` 排序補端點區間記憶化切割 `dp/interval_2`（`O(m^3)` / `O(m^2)`）
     - `#1552` 貪心間隔驗證之最大化值域二分 `binary-search/solution-space_2`（`O(n log n + n log(max_pos - min_pos))` / `O(1)`）
     - `#1559` 扁平網格右／下鄰居連通判環 `graph/union-find_1`（沿用無 rank 路徑壓縮，詳 P2 註記）。

### 2.4 驗證器安全網狀態（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）

- 本視窗無新增或修改 `scripts/validate_solution.py` 程式碼（與 `1150` 里程碑維持一致）。
- 針對本視窗特殊輸出格式之覆核：
  - **任意順序集合輸出**：[#1520](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1520.json#L81-L160)（`8/8` 測資）與 [#1557](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1557.json#L43-L159)（`5/5` 測資）皆已依上期建議完整補齊 `"unordered": true`。
  - **浮點數輸出**：[#1514](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/1514.json#L78-L277)（`7/7` 測資）與 [#1515](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1515.json#L73-L187)（`6/6` 測資）均透過 `math.isclose(..., rel_tol=1e-5, abs_tol=1e-5)` 驗證通過（惟 `#1515` 演算法本身於特定尖點資料存在收斂缺陷，詳 4.2 節與 P1-1）。
  - **歷史安全網維持狀態**：前期 `audit_1050.md`／`audit_1100.md`／`audit_1150.md` 追蹤之既有待硬化項目（`fairCandySwapTest` #888、`constructPrePostTest` #889、`threeEqualPartsTest` #927、`linked_to_list` 成環斷言、`clonedTreeTargetTest` `None` 防護、`balancedBstOutput` 判環防護、`avoidFloodTest` `type(choice) is not int`、`MountainArray.get()` 負索引防禦、`ns` `try ... finally` 清理等）延續於第 5 節追蹤。

---

## 3. `solutions/misc/` 審查與模板聚類盤點（`36` 題新解／全庫 `497` 題）

本視窗 `misc` 佔比為 **`36/50`（`72.0%`）**（全庫累計 `497/1,201 = 41.4%`），且 **`36/36` 全數嚴守 `[[new|...]]` 唯一標註規範（`0` 筆誤用 `[[mod|...]]`）**。逐題檢視全部 `36` 題如下：

1. **明確可歸入現有註冊模板之誤置題（`3` 題 -> 列為 P1 重分類）**：
   - **[#1542 Find Longest Awesome Substring](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1542.json#L36-L58)**（`2221.7`, Hard）：10-bit 前綴 XOR 奇偶遮罩＋最早出現索引表 `first_pos`（`first_pos[0] = -1`），核查 0 個與 1 個奇數位元翻轉，與 [#1371](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1371.json) 完全同構，應歸入 **`prefix-sum/subarray-sum`（`subarray-sum_1.py`）**。
   - **[#1544 Make The String Great](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1544.json#L29-L43)**（`1344.2`, Easy）：以 `stack` 單趟掃描 `s`，遇 `abs(ord(stack[-1]) - ord(ch)) == 32` 即 `pop()` 連鎖抵銷相鄰衝突字元，結構與 [#1047](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/1047.json) 完全一致，應歸入 **`stack/matching`（`matching_1.py`）**。
   - **[#1508 Range Sum of Sorted Subarray Sums](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1508.json#L39-L58)**（`1402.1`, Medium）：以 `heapq.heapify` 維護 $n$ 條遞增子陣列和鏈頭並逐次彈出延伸 `(curr_sum + nums[idx + 1], idx + 1)`，自身 `summary` 亦明載「K 路歸併」，與虛擬鏈多路歸併題 [#373](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/373.json)／[#786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/786.json) 完全一致，應歸入 **`heap/k-way-merge`（`k-way-merge_1.py`）**（註：另存在 `O(n log(sum(nums)))` 值域二分＋雙指標計數最優解）。
2. **混合型／邊界型候選（`1` 題 -> 列為 P2 權衡）**：
   - **[#1520 Maximum Number of Non-Overlapping Substrings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1520.json#L42-L80)**（`2362.6`, Hard）：Phase 1 擴張最多 26 個字元之自包含區間 `[first[ch], last[ch]]`（約佔主體 22 行），Phase 2 依 `(right, right - left)` 排序後貪心挑選 `left > prev_end`（對應 `interval/max-non-overlapping_1.py`）。鑑於前段字串閉包構造佔比較重且輸出為子字串而非數量，暫留 `misc` 具一定合理性，亦可依團隊慣例決定是否併入 `interval/max-non-overlapping`（詳第 5 節 P2）。
3. **其餘 `32` 題確認適合留置 `misc` 之分類盤點**：
   - **樹狀陣列（BIT）／堆積應用／凸優化／記憶化搜尋（`4` 題）**：
     - [#1505](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1505.json)（`2336.5`, Hard）：10 數位位置佇列＋Fenwick Tree（BIT）計算未移動元素偏移（與全庫既有 `4` 題 BIT 解法 `#406, #493, #1395, #1409` 一致留置 `misc`，累計 `5` 題）。
     - [#1509](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1509.json)（`1653.0`, Medium）：`heapq.nsmallest(4, nums)` 與 `heapq.nlargest(4, nums)[::-1]` 線性求極值，枚舉移除 3 元素之四種極差，`O(n)` / `O(1)`。
     - [#1515](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1515.json)（`2157.0`, Hard）：幾何中位數座標搜尋（詳第 4.2 節檢出 4 方向尖點停滯 P1 缺陷）。
     - [#1553](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1553.json)（`2048.1`, Hard）：`@lru_cache(None)` 除 2 / 除 3 跳步記憶化搜尋，`O(log^2 n)` / `O(log^2 n)`。
   - **序列 DP、位元運算、區間與圖論特化（`7` 題）**：
     - [#1521](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1521.json)（`2383.8`, Hard）：單調遞減子陣列 AND 值集合去重，`O(n log M)` / `O(log M)`。
     - [#1531](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1531.json)（`2576.0`, Hard）：二維分段壓縮長度 DP `dp[i][j]` 向左合併相同字元，`O(n^2 * k)` / `O(n * k)`。
     - [#1526](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1526.json)（`1872.0`, Hard）：差分貪心累加相鄰正向爬升高度，`O(n)` / `O(1)`（未採單調堆疊而以線性差分達成常數空間）。
     - [#1537](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1537.json)（`1961.5`, Hard）：雙遞增陣列分治雙指標同步累積段和，共同元素處取 `max(sum1, sum2)` 並於最終取模，`O(m + n)` / `O(1)`（庫內無 `two-pointers/matching` 模板）。
     - [#1536](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1536.json)（`1880.6`, Medium）：統計每列尾端連續 0 個數並貪心冒泡交換至滿足主對角線條件，`O(n^2)` / `O(n)`。
     - [#1557](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1557.json)（`1512.3`, Medium）：有向無環圖收集入度為 0 的節點，`O(V + E)` / `O(V)`（搭 `"unordered": true`）。
     - [#1558](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1558.json)（`1637.0`, Medium）：逆向位元統計所有元素 1-bit 總和（加一操作）＋最大元素 `bit_length() - 1`（乘二操作），`O(n log M)` / `O(1)`。
   - **貪心、數論、括號計數與雜湊／模擬（`21` 題）**：
     - [#1496](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1496.json)（座標雜湊集合判交）、[#1497](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1497.json)（模 `k` 餘數配對頻率檢驗）、[#1502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1502.json)（排序驗等差）、[#1503](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1503.json)（螞蟻碰撞等效穿透取極值）、[#1507](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1507.json)（日期格式化映射）、[#1512](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1512.json)（單趟相等數對計數，與 `#1128` 同歸 `misc`）、[#1513](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1513.json)（連續 `'1'` 子字串計數）、[#1518](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1518.json)（等價空瓶換水 `O(1)` 公式）、[#1523](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1523.json)（區間奇數個數 `O(1)` 公式）、[#1525](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1525.json)（左右相異字元數前綴掃描）、[#1528](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1528.json)（依索引還原字串）、[#1529](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1529.json)（目標字串狀態翻轉次數貪心掃描）、[#1534](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1534.json)（三元組條件剪枝枚舉）、[#1535](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1535.json)（單趟連勝模擬）、[#1540](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1540.json)（26 循環位移操作編號累計）、[#1541](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1541.json)（`O(1)` 雙計數器平衡一對二括號，未使用顯式堆疊故與 `stack/matching` 區隔）、[#1545](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1545.json)（迭代對稱折疊找第 `k` 位元）、[#1550](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1550.json)（連續三個奇數計數器）、[#1551](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1551.json)（等差數列平均 `(n * n) // 4`）、[#1556](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1556.json)（倒序每三位補點）、[#1560](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1560.json)（圓形賽道首尾扇區直接推導）。

### 3.1 聚類評估結論

- **`Heap (Priority Queue)`（`28` 題官方標籤／`19` 題實作 `heapq`）**：本視窗新增 `#1508`（屬 `heap/k-way-merge_1` 誤置）與 `#1509`（`heapq.nsmallest`/`nlargest`），使 `misc` 內實際呼叫 `heapq` 累計達 `19` 題，持續強化後續萃取 **`heap/top-k_1.py`** 之需求。
- **`Fenwick Tree / BIT`（`5` 題）**：`#406, #493, #1395, #1409` 加上本視窗 `#1505`，全庫累積 `5` 題 BIT 實作，可納入中長期樹狀／區間結構擴充考量。
- **`Design`（`33` 題）**：本視窗無新增 `classCommands` 題目，總數維持 `33` 題。
- **`sliding-window/fixed_1.py`（`6` 題候選）**：本視窗無新增固定長度滑動視窗題，`#438, #567, #1297, #1343, #1423, #1456` 維持 `6` 題候選。

---

## 4. 高難度題組深度審查（`Rating >= 2200`、`2000–2199` 與全數 Hard）

### 4.1 `Rating >= 2200` 梯隊全數深度檢驗（本視窗 `7` 題）

1. **[#1531 String Compression II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1531.json#L33-L70)（Rating `2576.0` 本視窗最高分, Hard, `misc`, 32L, `D=0.188`）**：
   - **演算法與邊界驗證**：採用由底向上二維 DP `dp[i][j]`（前 `i` 個字元最多刪除 `j` 個），以「刪除 `s[i - 1]`（`dp[i - 1][j - 1]`）」與「保留 `s[i - 1]` 作為末段字元並向左掃描至 `m = 1` 合併同字元、刪除中間 `diff` 個異字元（一旦 `diff > j` 立即 `break`）」兩路轉移，正確處理 `count == 1, < 10, < 100, == 100` 四段編碼長度（`1, 2, 3, 4`）與 `k == n` 全刪回 `0` 邊界。
   - **獨立交叉驗證與備註**：`time: O(n^2 * k)`、`space: O(n * k)` 精確無誤。經獨立實作「4D 頂向下記憶化 DP `dp(i, prev, cnt, rem)`」對全部 `8` 筆測資（含 `100` 個 `'a'` 之 `k = 0 -> 4` 與 `k = 1 -> 3`）交叉驗證，`8/8` 完全一致（耗時 `3.96 ms`）。僅存 P2 中文術語微瑕：全檔寫作「游程編碼」而非「遊程編碼」或「連串長度編碼」（見 P2-1）。
2. **[#1499 Max Value of Equation](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/1499.json#L36-L59)（Rating `2456.4`, Hard, `monotonic-queue/standard_1.py`, 17L, `D=0.294`）**：
   - **代數轉換與模板對齊**：因 `points` 依 `x` 嚴格遞增，將目標式展開為 `(yj + xj) + (yi - xi)`；沿用 `standard_1.py` 單調遞減雙端佇列改存 `(yi - xi, xi)` 數對，先清理所有 `x - dq[0][1] > k` 過期隊首，於推入前先取 `dq[0][0]` 更新 `ans = -math.inf`，再維護尾端單調性。每個點進出佇列各至多一次，`O(n)` / `O(n)` 完全最優。經獨立 `O(n^2)` 暴力比對全部 `7` 筆測資（含全負數輸出 `-6, -30` 與 `10^8` 極值），`7/7` 完全一致。
3. **[#1521 Find a Value of a Mysterious Function Closest to Target](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1521.json#L36-L53)（Rating `2383.8`, Hard, `misc`, 13L, `D=0.231`）**：
   - **單調位元集合不變量**：利用固定右端點向左延伸時子陣列位元 AND 僅會消除 `1` 位元、相異結果至多不超過 `O(log M)`（約 20 種）之性質，逐格轉移 `next_ands = {num} | {val & num for val in curr_ands}` 並更新 `min_diff`，達時間 `O(n log M)`、空間 `O(log M)` 最優解。經獨立 `O(n^2)` 枚舉全部子陣列交叉驗證，全部 `5` 筆測資 `5/5` 完全一致。
4. **[#1520 Maximum Number of Non-Overlapping Substrings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1520.json#L42-L80)（Rating `2362.6`, Hard, `misc`, 32L, `D=0.188`）**：
   - **閉包擴張與極短長度排程**：針對最多 `26` 種字母各自從 `[first[ch], last[ch]]` 向右擴張，遇 `first[cur] < left` 立即剪枝捨棄；隨後依 `(iv[1], iv[1] - iv[0])` 排序，先依右端點最早結束最大化不重疊數目、同右端點再優先取較短區間最小化總長度，並為全部 `8` 筆測資補齊 `"unordered": true`。`O(n)`（即 `O(26 * n)`）／`O(n)` 精確。經獨立「枚舉全部分段自包含區間＋回溯求最大數量且最小總長度」交叉驗證，全部 `8` 筆測資 `8/8` 完全一致（P2 備註歸類邊界見第 3 節）。
5. **[#1505 Minimum Possible Integer After at Most K Adjacent Swaps On Digits](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1505.json#L40-L81)（Rating `2336.5`, Hard, `misc`, 33L, `D=0.182`）**：
   - **貪心位移與 BIT 校核**：以 10 個 `deque` 儲存數位 `0..9` 之 1-indexed 位置，並以 Fenwick Tree 統計 `1..orig - 1` 中已被移至前方之字元數，將移動成本精確算作 `swaps = (orig - 1) - query(orig - 1)`，由小到大貪心選定第一個 `swaps <= k` 的數位後立即 `add(orig, 1)`。`O(n log n)` / `O(n)` 最優，涵蓋 `k = 0` 與 `k >= n*(n-1)/2` 全逆序反轉，經獨立 `O(n^2)` 模擬前移交叉驗證，`8/8` 完全一致。
6. **[#1498 Number of Subsequences That Satisfy the Given Sum Condition](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1498.json#L35-L56)（Rating `2276.4`, Medium, `two-pointers/converging_1.py`, 18L, `D=0.278`）**：
   - **排序雙指標與預處理冪次**：排序後預建 `pow2[i] = 2^i % (10^9 + 7)`，將模板迴圈改為 `while left <= right:` 以正確涵蓋單一元素 `[nums[left]]`（`2^0 = 1`），並排除空子序列。`O(n log n)` / `O(n)` 完全正確。經獨立子集枚舉（小陣列）及排序二分搜尋（`n = 35` 長測資 `359738129`）交叉驗證，`8/8` 完全一致。
7. **[#1542 Find Longest Awesome Substring](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1542.json#L36-L58)（Rating `2221.7`, Hard, `misc`, 18L, `D=0.278`）**：
   - **演算法正確性與 P1 歸類瑕疵**：以長度 `1024` 陣列 `first_pos`（初值 `n`，`first_pos[0] = -1`）追蹤 10-bit 數字奇偶遮罩最早出現位置，每步分別檢查相同遮罩（`0` 個奇數數位）及 `10` 個單翻轉遮罩 `mask ^ (1 << d)`（`1` 個奇數數位），時間 `O(n)`（`10 * n`）、空間 `O(1)`（`1024`）精確最優。經獨立 `O(n^2)` 暴力驗證全部 `6` 筆測資 `6/6` 完全一致。**P1**：結構與 `#1371` 完全相同，應重分類至 `prefix-sum/subarray-sum_1`（詳 P1-2）。

### 4.2 `2000–2199` 準高難與其餘 `< 2000` Hard 題組深度檢驗（共 `7` 題：`4` 題 `2000–2199`＋`3` 題 `< 2000` Hard）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與獨立交叉驗證評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#1515](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1515.json) | Best Position for a Service Centre（`2157.0`, Hard） | `misc`（25L, `0.200`） | 採質心起點＋4 方向步長折半座標搜尋（`step = 100.0 -> 1e-7`），`6/6` 現有測資及 30 組隨機幾何測試對比 Weiszfeld 誤差 `< 1e-7`（最大 `9.25e-08`）。**P1 演算法缺陷**：於資料點不可微尖點處若 $|g_x|, |g_y| \le 1$ 但 $\|g\|_2 > 1$（例如質心重疊 `[[17,1],[6,9],[20,8],[17,2],[15,5]]` 或軸向收斂至尖點 `[[2,19],[11,15],[16,13],[18,13]]`），4 個正交方向皆無法改善目標值而提前停滯，誤差達 **`0.12755`** 與 **`0.00248`**（詳 P1-1）。 | **P1：尖點四向停滯缺陷** |
| [#1547](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/1547.json) | Minimum Cost to Cut a Stick（`2116.5`, Hard） | `dp/interval_2`（16L, `0.250`） | 排序 `cuts` 並補端點 `0, n` 後於開區間 `(left, right)` 套用頂向下記憶化區間 DP，`left + 1 >= right` 歸零，累加當前棍長 `points[right] - points[left]`；`O(m^3)` / `O(m^2)`（`4` 筆測資經獨立自底向上區間 DP 交叉驗算 `4/4` 一致）。 | **區間記憶化最優** |
| [#1494](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1494.json) | Parallel Courses II（`2081.8`, Hard） | `dp/bitmask_1`（27L, `0.296`） | 預建先修遮罩 `prereq`，若當學期可修數 `<= k` 貪心全選剪枝，否則 `sub = (sub - 1) & avail` 枚舉大小為 `k` 之子遮罩；`O(3^n)` / `O(2^n)`（`7` 筆含 `n = 11, 12` 交叉比對自底向上遮罩 DP `7/7` 一致，耗時 `20.32 ms`）。 | **子遮罩枚舉正確** |
| [#1553](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1553.json) | Minimum Number of Days to Eat N Oranges（`2048.1`, Hard） | `misc`（11L, `0.273`） | `@lru_cache(None)` 僅分岐 `rem % 2 + 1 + dfs(rem // 2)` 與 `rem % 3 + 1 + dfs(rem // 3)`，`rem <= 1` 歸底；`O(log^2 n)` / `O(log^2 n)`（`7` 筆含 `n = 2*10^9 -> 32` 經獨立狀態 Dijkstra／BFS 交叉驗算 `7/7` 一致）。 | **狀態剪枝雙最優** |
| [#1537](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1537.json) | Get the Maximum Score（`1961.5`, Hard） | `misc`（26L, `0.192`） | 雙指標同步累積兩陣列分段和，於相等切換點取 `max(sum1, sum2) + nums1[i]` 同步，僅於最終回傳才取 `% (10^9 + 7)` 避免大小反轉；`O(m + n)` / `O(1)`（`6` 筆經 DAG 最長路 DP 交叉驗算 `6/6` 一致）。 | **雙指針同步最優** |
| [#1526](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1526.json) | Minimum Number of Increments on Subarrays to Form a Target Array（`1872.0`, Hard） | `misc`（8L, `0.250`） | 由 `ops = target[0]` 出發僅累加正向爬升差值 `max(0, target[i] - target[i - 1])`；`O(n)` / `O(1)`（`8` 筆經最小值分治遞迴交叉驗算 `8/8` 一致）。 | **線性常數空間最優** |
| [#1510](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1510.json) | Stone Game IV（`1786.9`, Hard） | `dp/linear_2`（11L, `0.273`） | 保留 `dp[0] = False` 敗態基底，枚舉完全平方步長 `k * k <= i`，遇 `not dp[i - k * k]` 立即標勝並 `break`；`O(n * sqrt(n))` / `O(n)`（`8` 筆經頂向下記憶化交叉驗算 `8/8` 一致）。 | **博弈轉移精鍊** |

---

## 5. 分級行動建議（P0 / P1 / P2）與 `1200 -> 1250` 展望（`LC #1561–#1626`）

#### P0 — 本視窗零建置／驗證阻礙；持續追蹤歷史安全網
- **確認本視窗（`#1494–#1560`）有 `0` 個 P0 阻礙**：全庫 `1,201/1,201` 於 `Python 3.9.6` 通過驗證、`patterns/*/*.py` 編譯無誤、`npx tsc --noEmit --incremental false` 通過、`61/61` Pattern 全數維持活化、`50/50` 零純簡體字元、零幻影鍵、零密度超標、零 Python 3.10+ 語法、`binary-tree/dfs` 連續 `44/44` 零誤選。**（建議先修復第 4.2 節 `#1515` P1 邊界演算法與重分類 `#1542/#1544/#1508` 後再執行正式合併部署。）**
- **歷史延續 P0 安全網（未異動，待一併收斂）**：仍追蹤前期 `audit_1050.md` 所列 `fairCandySwapTest`（`#888`）、`constructPrePostTest`（`#889`）、`threeEqualPartsTest`（`#927`）、`linked_to_list` 成環斷言、`methodTreeOutputs`、`treeNodeLookupArgs` `None` 斷言與 `ns` `try ... finally` 清理。

#### P1 — 本視窗新增 `4` 項（演算法邊界缺陷 `1` 項＋誤置 `misc` 重分類 `3` 項）；延續歷史積壓
1. **[#1515](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1515.json#L40-L72) 四方向座標搜尋在資料點尖點停滯缺陷（必修）**：
   - 當搜尋路徑或質心落於資料點 $p_k$ 且次梯度滿足 $|g_x|, |g_y| \le 1$ 而 $\|g\|_2 > 1$ 時，4 個正交方向 `(±1, 0), (0, ±1)` 均無法降低歐氏距離總和，實測如 `[[17, 1], [6, 9], [20, 8], [17, 2], [15, 5]]` 誤差達 `0.12755`、`[[2, 19], [11, 15], [16, 13], [18, 13]]` 誤差達 `0.00248`。建議改用具備資料點次梯度終止判斷（$\|g\|_2 \le 1$）與零距離防除之 **修正 Weiszfeld 演算法**（或 8 方向／多擾動起點搜尋），確保全輸入集嚴格收斂至 $< 10^{-7}$ 誤差並補入該兩組邊界測資。
2. **將 [#1542](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1542.json) 重分類至 `solutions/prefix-sum/subarray-sum/1542.json`**：
   - 其 10-bit 前綴 XOR 奇偶遮罩與最早索引表實作完全對齊 `prefix-sum/subarray-sum_1`（與 `#1371` 同構），應遷移並補標 `[[mod|...]]` 與 `templateVariant`。
3. **將 [#1544](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1544.json) 重分類至 `solutions/stack/matching/1544.json`**：
   - 其堆疊相鄰大小寫配對消除迴圈與 `#1047`（`stack/matching_1.py`）完全同構，應遷移以維持堆疊配對模板一致性。
4. **將 [#1508](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1508.json) 重分類至 `solutions/heap/k-way-merge/1508.json`**：
   - 其最小堆積歸併 $n$ 條遞增子陣列和鏈顯式實作 K 路歸併（與 `#373`、`#786` 同構），應遷移至 `heap/k-way-merge_1.py`。
5. **歷史遺留 P1 待補項目（未異動，維持追蹤）**：
   - 單題積壓：`#1325` 高亮超標（`41.7%`）、`#1316` 最壞 `O(n^3)` 複雜度標示、`#1346` 歸入 `hashmap/lookup_1`、`#1356/#1362` 清理 `[[mod|...]]`。
   - 歷史 `self.` 裸屬性鍵回溯補齊，以及 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 自動化檢核規則增設（「禁止 `misc` 使用 `[[mod|`」、「高亮密度 `> 35%` 警示」、「AST 識別字／`self.` 屬性一致性」、「`devPreview` 同步檢查」）、既有驗證器硬化與 **`heap/top-k_1.py`**／**`prefix-sum/diff-array_1.py`**／**`sliding-window/fixed_1.py`**（`6` 題）高頻模板萃取。

#### P2 — 本視窗微調（`4` 項）、歷史收尾與 `LC #1561–#1626` 前瞻準備
1. **本視窗 `4` 項 P2 觀察**：
   - **繁體中文術語潤飾**：將 [#1531](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1531.json#L22-L36) 內 `6` 處「游程編碼」改為臺灣標準譯詞「遊程編碼」或「連串長度編碼」；另 [#1514](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/1514.json#L44)、[#1515](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1515.json#L39)、[#1557](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1557.json#L29) 內之「算法」與 `#1514` 之「變量」可順手統一為「演算法」與「變數」。
   - **混合題歸屬權衡**：評估 [#1520](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1520.json#L71-L78) Phase 2 貪心排程是否獨立萃取或併入 `interval/max-non-overlapping_1.py`，抑或因 Phase 1 字元閉包佔比高而維持 `misc`。
   - **程式碼標記避讓**：本視窗第 2 欄程式碼標記含 `4` 處 `]]`（`#1496, #1504, #1505, #1557`），雖全數安全通過 `ANNO_RE` 與 `shiki.ts`，未來撰寫仍可微縮標記範圍避開雙重閉括號。
   - **理論複雜度細節**：[#1559](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1559.json#L38-L58) 沿用 `union-find_1.py` 僅具路徑壓縮而無按秩合併，嚴格最壞攤銷界為 `O(m * n * log(m * n))`（可選擇性補上 `rank`/`size` 陣列或附註說明）。
   - **歷史 P2 延續追蹤**：`avoidFloodTest` 降雨日 `type(choice) is not int`、`clonedTreeTargetTest` `None` 防護、`balancedBstOutput` 判環防護、`#1456` 固定視窗暫歸 `variable_2`、`#1380`／`#1358`／`#1312`／`#1356`／`#1234`／`#1293`／`#1301`／`#1202` 細節、`#855/#879` `titleZh` 簡體、`12` 筆 `entryPoint` 鍵序、`registry.json` `36` 個空 `devNote` 與 `Code Interview Cheetsheet.md` `11` 處 `TODO`。
2. **下視窗（`LC #1561–#1626`）前瞻規劃與預警**：依 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 檢視下一個 `50` 題競賽視窗（預計覆蓋 `1561..1626`，其間 `16` 題缺號 `#1564, #1565, #1570, #1571, #1580, #1581, #1586, #1587, #1596, #1597, #1602, #1607, #1612, #1613, #1618, #1623` 屬 Database／付費／非競賽題），高難題數續升（**`9` 題 `>= 2200` ＋ `8` 題 `2000–2199`**）：
   - **`Rating >= 2200` 超高難度（`9` 題）**：
     - **`#1595 Minimum Cost to Connect Two Groups of Points`**（**`2537.8`**, Weekly Contest 207）：左部逐列轉移右部連通狀態遮罩 **`dp/bitmask_1.py`**（$O(m \cdot n \cdot 2^n)$）。
     - **`#1622 Fancy Sequence`**（`2476.5`, Biweekly Contest 37）：**`Design` 設計題**（乘加仿射變換懶惰標記＋費馬小定理模逆元，或線段樹），務必嚴守 `self.<attr>` 前綴紀律與反覆取餘精度。
     - **`#1611 Minimum One Bit Operations to Make Integers Zero`**（`2345.3`, Weekly Contest 209）：格雷碼（Gray Code）逆映射 XOR 前綴折疊（`O(log n)`）。
     - **`#1585 Check If String Is Transformable With Substring Sort Operations`**（`2333.0`, Weekly Contest 206）：逆序對位置檢查（同數位順序不變，較小數位不可被後移越過，10 佇列 `O(10 * n)`）。
     - **`#1617 Count Subtrees With Max Distance Between Cities`**（`2308.7`, Weekly Contest 210）：子集位元枚舉連通性檢查＋樹直徑（$n \le 15$）。
     - **`#1591 Strange Printer II`**（`2290.9`, Biweekly Contest 35）：各色矩形外接框依賴建圖＋拓撲判環（直接對應 **`graph/topo-sort_1.py`**！）。
     - **`#1569 Number of Ways to Reorder Array to Get Same BST`**（`2288.2`, Weekly Contest 204）：BST 分治遞迴結合巴斯卡組合數 $\binom{L + R}{L} \bmod (10^9 + 7)$。
     - **`#1606 Find Servers That Handled Most Number of Requests`**（`2275.7`, Biweekly Contest 36）：繁忙最小堆積＋空閒有序環狀搜尋（可採雙堆或有序集合 `bisect` 模擬），注意多最大伺服器需支援 **`"unordered": true`**。
     - **`#1568 Minimum Number of Days to Disconnect Island`**（`2208.6`, Weekly Contest 204）：島嶼連通分量計數＋橋點／割點檢驗（答案必在 `{0, 1, 2}`，可搭 `graph/dfs_1.py` 或 `graph/bfs_1.py`）。
   - **`2000–2199` 高難度（`8` 題）**：`#1621 Number of Sets of K Non-Overlapping Line Segments`（`2198.3`，前綴和最佳化 DP 或組合 $\binom{n + k - 1}{2k}$）、`#1610 Maximum Number of Visible Points`（`2147.2`，極角排序＋`+2*pi` 滑動視窗）、`#1579 Remove Max Number of Edges to Keep Graph Fully Traversable`（`2131.8`，雙併查集先類型 3 後類型 1/2 貪心，極佳 **`graph/union-find_1.py`**）、`#1601 Maximum Number of Achievable Transfer Requests`（`2118.8`，位元遮罩枚舉淨度為零）、`#1563 Stone Game V`（`2087.2`，**`dp/interval_2.py`**）、`#1575 Count All Possible Routes`（`2055.1`，燃料狀態記憶化 DP）、`#1590 Make Sum Divisible by P`（`2038.9`，模 `p` 前綴和同餘雜湊 **`prefix-sum/subarray-sum_1.py`**）、`#1626 Best Team With No Conflicts`（`2027.4`，雙鍵排序後 **`dp/lis_1.py`**！）。
   - **結構與驗證預警**：除 `#1622` 外，**`#1603 Design Parking System`**（`1324.2`）亦為 `Design` 類別題（務必為 `self.<attr>` 加前綴）；**`#1590`** 與同類型子陣列前綴題請直接對齊 `prefix-sum/subarray-sum_1.py` 避免再度落入 `misc`；**`#1606`** 輸出伺服器清單與 **`#1598`/`#1578`/`#1576`** 等若具多解或任意序需求，請提前於測資補上 `"unordered": true` 或性質驗證器。
