# AlgorithmicDNA 1,250 題里程碑品質審查報告（LC #1–#1626，聚焦 #1561–#1626）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `1,250` 題、共 `1,251` 份解題 JSON，全庫仍僅 `#42` 採雙解；`nextProblemId = 1627`；`skipped` 累計 `376` 題，其中 `#1561–#1626` 新增 `16` 題跳題，包含 `8` 題 `non_algorithm:Database` `#1565, #1571, #1581, #1587, #1596, #1607, #1613, #1623` 與 `8` 題 `paid_only` `#1564, #1570, #1580, #1586, #1597, #1602, #1612, #1618`；全庫累計 `231` 題 `paid_only`、`132` 題 `Database`、`4` 題 `Shell`、`9` 題 `Concurrency`；`failed = {}`）。
  - *視窗邊界說明*：前次 [audit_1200.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_1200.md)（基於 `6bd3edd`／`5a515f6`）已完整審查至 `#1560`（累計 `1,200` 題／`1,201` 份，`nextProblemId = 1561`），故 1,250 題里程碑之**新增 50 題實作視窗為 LC `#1561–#1626`（`50` 題新解）**；自 `5a515f6` 至 `HEAD`（`2e927ce`，橫跨 `b29cf91` 至 `2e927ce` 共 `10` 個批次 Commit）共異動 `52` 檔（`50` 份新解、`progress.json` 與 `PATTERN_INDEX.md`），既有 `<= #1560` 解題檔、`patterns/`、`scripts/` 與 `src/` 全數零異動（工作區僅存既有的 `Code Interview Cheetsheet.*` 追蹤狀態）。
- **本視窗統計（LC `#1561–#1626`）**：共 `50` 題新解（`13` 題非 `misc`、`37` 題 `misc`，`misc` 佔比由上期 `72.0%` 微升至 `74.0%`；難度分布為 `12` 題 Easy、`24` 題 Medium、`14` 題 Hard）；累計 `266` 筆測資（平均每題 `5.32` 筆，範圍 `3–8` 筆）。**`50/50`（`100.0%`）全數收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1280.3–2537.8`、平均 `1800.2`，橫跨 `Biweekly Contest 34–37` 與 `Weekly Contest 203–211` 共 `13` 場競賽；全庫 `1,251` 份檔案與評分表 `0` 筆誤差）。本視窗高難題密集度再創新高：全數 `14` 題 Hard 皆落於 `>= 2000` 區間（`0` 題 `< 2000` Hard），包含 **`9` 題 `Rating >= 2200` 超高難度題目**（`#1595` `2537.8`、`#1622` `2476.5`、`#1611` `2345.3`、`#1585` `2333.0`、`#1617` `2308.7`、`#1591` `2290.9`、`#1569` `2288.2`、`#1606` `2275.7`、`#1568` `2208.6`）以及 **`8` 題 `2000–2199`**（`#1621` `2198.3` Medium、`#1610` `2147.2`、`#1579` `2131.8`、`#1601` `2118.8`、`#1563` `2087.2`、`#1575` `2055.1`、`#1590` `2038.9` Medium、`#1626` `2027.4` Medium）。
- **模板庫規模與活化里程碑**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。全庫持續保持 **`61/61`（`100%`）已註冊 Pattern 零引用歸零**；更重要的是，本視窗於 [#1584](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/mst/1584.json) 正式啟用長期零引用的 [mst_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/mst_2.py)（Prim 最小生成樹演算法），使全庫零引用 Variant 由 `5` 支降至僅餘 **`4` 支 `user` Variant**（`number-of-lis_2`, `dijkstra_2`, `max-overlap_2`, `partition_1`）；全部 **`24/24`（`100%`）`auto_added` Pattern 與 `40/40`（`100%`）`auto_added` Variant 持續維持 100% 實戰引用率**，本視窗實際取用 `2` 個 `auto_added` Pattern（`2` 題：`#1594`, `#1616`）與 `2` 支 `auto_added` Variant（`2` 題）。
- **自動驗證結果**：於系統環境 `Python 3.9.6` 執行 `python3 -m py_compile patterns/*/*.py`（退出碼 `0`）與 `python3 scripts/validate_solution.py --all`，**`1251/1251` 全數 `[PASS]`**（`validate_file` 實測總耗時 `5000.00 ms`，歷史最慢仍為 `#479` `2578.44 ms` 與 `#488` `944.77 ms`；本視窗 **`48/50` `< 1 ms`**、最慢僅 `#1625` `1.75 ms` 與 `#1593` `1.02 ms`）；`npx tsc --noEmit --incremental false` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 全文 `698` 行與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 推導輸出**完全逐字元一致**；本次審查嚴格遵守唯讀限制，僅寫入本報告 [audit_1250.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_1250.md)。

> [!NOTE]
> **Milestone 1,250 核心結論（`0` 個新 P0／`2` 個新 P1／`4` 項視窗 P2 觀察；歷史遺留依原級追蹤）**：
> - **演算法正確性、建置與基礎紀律全面達標（`0` 個新 P0）**：`1,251/1,251` 解題 JSON 與 `patterns/*/*.py` 於 `Python 3.9.6` 通過語法編譯與全量測試、`npx tsc --noEmit` 通過、`61/61` Pattern 維持 `100%` 實戰覆蓋，且經獨立演算法對全數 `9` 題 `>= 2200` 及 `8` 題 `2000–2199` 高難題組逐一交叉驗證，**零演算法缺陷**。五大基礎紀律全面滿分：(1) **高亮密度 `<= 35%`**：本視窗 `50/50` 全部合規（**`0/50` 超標**，非 `misc` 最高 `0.333`、平均 `0.252`；`misc` 最高 `0.333`、平均 `0.253`；全視窗平均 `0.253`）；(2) **`misc` `[[mod|...]]` 禁用**：`0/37`（`100%` 嚴守 `[[new|...]]`）；(3) **AST `variableMapping` 與 `Design` `self.` 前綴紀律**：`50/50` 無幻影鍵，且本視窗全部 `3` 題 `Design` 類別題（`#1600`, `#1603`, `#1622`）`100%` 正確採用 `self.<attr>` 帶點號屬性鍵；(4) **語系與標註純淨度**：`0` 筆 `[[core|...]]`、`0` 筆第 2/3/4 欄字面 `|` 與 `]]`、`0` 筆純簡體字元、`0` 筆 Swift ICU `Hans-Hant` 詞組轉換差異、`0` 筆獨立「算法」或「變量」；(5) **Python 3.9 相容性**：全庫 `0` 筆 Python 3.10+ 不相容語法。
> - **`graph/mst_2.py` 正式活化、高難設計題與防禦工程顯著進步**：[#1584](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/mst/1584.json) 成功活化原本零引用的 `mst_2.py`；[#1590](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1590.json) 依前期預警精準對齊 `prefix-sum/subarray-sum_1`；[#1606](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1606.json) 測資完整補齊 `"unordered": true`；[#1622](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1622.json) 採全域延遲仿射變換結合費馬小定理模逆元達到 `O(log MOD)` / `O(1)` 最優實作。
> - **深度審查檢出 `2` 項本視窗 P1（現有高共識模板誤置 `misc`）**：
>   1. [#1567 Maximum Length of Subarray With Positive Product](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1567.json)（`1710.3`, Medium）維護雙滾動長度狀態 `pos_len`/`neg_len` 並於遇負翻轉、遇零重置，與已註冊的 **`dp/state-machine`（`state-machine_1.py`，對照 `#978`）**（或 `dp/kadane_1.py`，對照 `#152`）高度同構，應自 `misc` 重分類。
>   2. [#1624 Largest Substring Between Two Equal Characters](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1624.json)（`1282.0`, Easy）為單趟雜湊表記錄字元首次出現位置 `first_pos[ch] = i` 並計算 `i - first_pos[ch] - 1`，結構與 **`hashmap/lookup`（`lookup_1.py`，對照 `#219`, `#599`）** 完全一致，應自 `misc` 重分類。
> - **視窗微瑕（`4` 項 P2）**：[#1616](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1616.json#L31) `summary` 含 `1` 處「相同下標」（建議改為「相同索引」）；[#1568](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1568.json) 結合二維網格 Tarjan 割點與連通分量定理，列為 `misc` vs `graph/dfs_3` 邊界權衡；[#1579](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1579.json#L38) 僅含路徑壓縮而無按秩合併之 `O(E log V)` 理論複雜度細節、[#1622](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1622.json#L33) 可於 `summary` 補註 `1 <= m <= 100 < MOD` 確保模逆元存在之數論前提、[#1576](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1576.json)/[#1605](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1605.json) 多解測資驗證一般化；[#1609](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/bfs/1609.json)/[#1625](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1625.json)/[#1626](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/1626.json) `variableMapping` 值前綴重複鍵名之批次風格微調。

---

## 1. 里程碑增量總覽（`1200 -> 1250`，LC `#1561–#1626`）

### 1.1 進度狀態、跳題分布與評分校準

1. **進度與檔案結構對帳（[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)）**：
   - `completed`：`1,250` 題（較 1,200 里程碑 `+50` 題，題號跨度 `1..1626`）；解題 JSON 總檔數 `1,251` 份（全庫僅 `#42` 採雙解：`monotonic-stack/standard/42.json` 與 `two-pointers/converging/42.json`）。
   - `nextProblemId`：`1627`；`failed`：`{}`。
   - `skipped`：累計 `376` 題（`+16` 題），本視窗新增包含 `8` 題 `non_algorithm:Database`（`#1565, #1571, #1581, #1587, #1596, #1607, #1613, #1623`）與 `8` 題 `paid_only`（`#1564, #1570, #1580, #1586, #1597, #1602, #1612, #1618`）。全庫跳題分類明細：`paid_only` `231` 題、`Database` `132` 題、`Concurrency` `9` 題、`Shell` `4` 題。
   - 驗證：`1,250 + 376 = 1,626`，與 `nextProblemId = 1627` 完全吻合；`1561..1626` 區間計 `66` 題（`50` 題 `completed` ＋ `16` 題 `skipped`），無任何遺漏或重複。
2. **Zerotrac `rating` 與 `contest` 校準**：
   - 逐一比對 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與全庫 `1,251` 份 JSON：**`1,251/1,251`（`100%`）完全精確一致**，且全庫 **0 筆** `rating` 誤差、**0 筆** `contest` 誤差或無效標註。
   - 本視窗 `50` 題難度與評分級距分布（`50/50` 全數具競賽評分，跨 `Biweekly Contest 34–37` 與 `Weekly Contest 203–211` 共 `13` 場競賽，平均分 `1800.2` 較上期 `1701.0` 續升近 `100` 分）：
     - **無 Rating**：`0` 題。
     - **`< 1600`（`19` 題）**：`12` 題 Easy（`1280.3–1486.5`）與 `7` 題 Medium（`1405.6–1593.9`）。
     - **`1600–1999`（`14` 題，全為 Medium）**：`#1604`（`1606.2`）、`#1583`（`1658.3`）、`#1620`（`1665.2`）、`#1567`（`1710.3`）、`#1593`（`1739.6`）、`#1600`（`1768.6`）、`#1594`（`1807.5`）、`#1584`（`1857.6`）、`#1605`（`1867.9`）、`#1616`（`1868.2`）、`#1589`（`1871.3`）、`#1562`（`1928.2`）、`#1574`（`1931.7`）、`#1625`（`1992.0`）。
     - **`2000–2199`（`8` 題：`5` Hard ＋ `3` Medium）**：`#1626`（`2027.4`, Medium）、`#1590`（`2038.9`, Medium）、`#1575`（`2055.1`）、`#1563`（`2087.2`）、`#1601`（`2118.8`）、`#1579`（`2131.8`）、`#1610`（`2147.2`）、`#1621`（`2198.3`, Medium）。
     - **`>= 2200`（`9` 題，全為 Hard）**：`#1568`（`2208.6`）、`#1606`（`2275.7`）、`#1569`（`2288.2`）、`#1591`（`2290.9`）、`#1617`（`2308.7`）、`#1585`（`2333.0`）、`#1611`（`2345.3`）、`#1622`（`2476.5`）、`#1595`（`2537.8`）。

### 1.2 模板庫覆蓋率與 `auto_added` 利用率（[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json)）

| 資源類型 | 總數 | `user` 數量 | `auto_added` 數量 | 全庫零引用數 | `auto_added` 實戰引用率 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pattern** | `61` | `37` | `24` | **`0`（`100%` 活化）** | **`24/24`（`100%`）**（最低引用 `1` 次：`design/lru-cache`） |
| **Variant** | `106` | `66` | `40` | **`4`（全為 `user`：`number-of-lis_2`, `dijkstra_2`, `max-overlap_2`, `partition_1`）** | **`40/40`（`100%`）**（最低引用 `1` 次：`array/cyclic-sort_1`, `binary-tree/construct_2`, `design/lru-cache_1`, `graph/dfs_2`） |

- **重點活化里程碑（`graph/mst_2.py` 破零）**：本視窗雖未新增 Pattern 或 Variant，但於 [#1584 Min Cost to Connect All Points](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/mst/1584.json) 正式採用最小堆 Prim 演算法模板 [mst_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/mst_2.py)（搭配 `best_edge` 剪枝減少冗餘入堆），打破 `graph/mst_2` 自建立以來的零引用狀態，將全庫僅存零引用 `user` Variant 縮減至 `4` 支。
- **本視窗 `auto_added` 實戰取用狀態**：共取用 **`2` 個 `auto_added` Pattern（覆蓋 `2` 題）** 與 **`2` 支 `auto_added` Variant（覆蓋 `2` 題）**：
  - `dp/grid`（`grid_1`，累計升至 `25` 題）：[#1594 Maximum Non Negative Product in a Matrix](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/1594.json)（`1807.5`）同步維護 `max_dp` 與 `min_dp` 兩張表處理負數翻轉符號，僅於終點非負時取模。
  - `two-pointers/converging`（`converging_1`，累計升至 `26` 題／該 Variant `20` 題）：[#1616 Split Two Strings to Make Palindrome](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1616.json)（`1868.2`）以外側雙指標貪心比對後檢查剩餘中間區間是否回文。
- **整併評估**：全部 `24` 個 `auto_added` Pattern 與 `40` 支 `auto_added` Variant 持續維持 `100%` 實戰引用率，無須淘汰。另有 `2` 題誤置 `misc` 題目（`#1567`, `#1624`）可直接歸入現有 `auto_added` 高頻模板（詳第 3 節與第 5 節 P1）。
- [PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 全文 `698` 行經記憶體重建比對，與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 邏輯**逐字元 100% 一致**（`1250` 題／`1251` 筆／`376` 跳題／`61` 個 Pattern）；全庫 `1,251` 份解題檔之 `devPreview` 亦 **`1,251/1,251` 完全同步**。

---

## 2. 標註紀律、紅字高亮密度與語法／相容性檢驗

### 2.1 `<= 35%` 紅字密度控制驗收（`#1561–#1626` 與歷期比較）

沿用既有計算口徑（含 `[[mod|...]]` 或 `[[new|...]]` 之非空白程式碼行數 ／ 剝離標記後非空白程式碼總行數）測量本視窗與全庫：

| 指標（非 `misc` 解題） | `#1370–#1431` (`17`, 1100) | `#1432–#1493` (`21`, 1150) | `#1494–#1560` (`14`, 1200) | **`#1561–#1626` (`13`, 本期)** | 變化與驗收結論 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **平均紅字密度（Mean）** | `0.265` (`0.2647`) | `0.259` (`0.2588`) | `0.257` (`0.2571`) | **`0.252` (`0.2524`)** | 連續三期下降，控制最精鍊 |
| **中位數紅字密度（Median）** | `0.267` (`0.2667`) | `0.267` (`0.2667`) | `0.264` (`0.2638`) | **`0.250` (`0.2500`)** | 降至 `0.25` 標竿 |
| **最高紅字密度（Max）** | `0.333` (`#1372`: `5/15`) | `0.316` (`#1463`: `6/19`) | `0.333` (`#1524`: `4/12`) | **`0.333` (`#1626`: `4/12`)** | **全數嚴守 `<= 33.3%`，低於紅線** |
| **平均 `[MOD/NEW]` 筆數** | `4.82` | `5.05` | `4.79` | **`5.31`** | 聚焦關鍵轉移與狀態差異 |
| **`0` 標註題數** | `0` | `0` | `0` | **`0`** | 全數保留關鍵改寫標註 |
| **密度 `> 0.35` 題數（佔比）** | `0/17` (`0.0%`) | `0/21` (`0.0%`) | `0/14` (`0.0%`) | **`0/13` (`0.0%`)** | **連續四期零超標** |
| **密度 `> 0.40` 題數（佔比）** | `0/17` (`0.0%`) | `0/21` (`0.0%`) | `0/14` (`0.0%`) | **`0/13` (`0.0%`)** | **連續四期零超標** |

- **本視窗密度分布明細**：
  - **非 `misc`（`13` 題）**：無任何超標個案，最高僅 [#1626](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/1626.json)（`4/12 = 0.333`）、[#1590](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1590.json)（`5/16 = 0.312`）、[#1595](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1595.json)（`5/17 = 0.294`）與 [#1625](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1625.json)（`5/17 = 0.294`）；高難長解如 [#1591](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/1591.json)（`5/35 = 0.143`）、[#1579](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1579.json)（`7/37 = 0.189`）與 [#1584](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/mst/1584.json)（`5/25 = 0.200`）皆高度克制。
  - **`misc`（`37` 題）**：平均紅字密度 **`0.253`（`0.2529`）**（中位數 `0.250`、平均 `3.89` 筆、最大值 **`0.333`**：`#1603` `3/9` 與 `#1606` `6/18`，其餘 `>= 0.300` 僅 `#1577` `5/16 = 0.312`、`#1615` `4/13 = 0.308`、`#1588` `3/10 = 0.300`、`#1598` `3/10 = 0.300`、`#1622` `6/20 = 0.300`；**`0/37` 超出 `35%`**）。
  - **視窗合計與全庫總計**：本視窗全體 `50` 題平均密度 **`0.253`（`0.2528`）**（中位數 `0.250`、平均 `4.26` 筆、最大值 `0.333`、**`0/50` 超標**）。全庫 `1,251` 筆合計：非 `misc`（`717` 筆）平均續降至 **`0.323`（`0.3226`）**（`> 0.35` 佔比降至 `266/717 = 37.1%`、`> 0.40` 降至 **`196/717 = 27.3%`**），`misc`（`534` 筆）平均續降至 **`0.380`（`0.3802`）**（`> 0.35` 佔比降至 `210/534 = 39.3%`、`> 0.40` 降至 `163/534 = 30.5%`），全庫總平均由 `0.351` 續降至 **`0.347`（`0.3472`，中位數 `0.306`）**。

### 2.2 標註語法衛生、Python 3.9 相容性與繁體中文純淨度

| 檢驗項目 | `#1561–#1626` (`50`) | 全庫 (`1,251` + 模板/腳本) | 實測明細 |
| :--- | :---: | :---: | :--- |
| `[[core\|...]]` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| `misc` 誤用 `[[mod\|...]]` | **`0` 筆** | **`3` 檔（歷史 `4` 處）** | 本視窗 `37/37` 嚴守 `[[new\|...]]`；僅餘歷史 `#1346, #1356, #1362` |
| 殘留未剝離標記／破損 | **`0` 檔** | **`0` 檔** | Python `ANNO_RE` 與 Node JS [shiki.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/shiki.ts#L26) 實測 `50/50` 剝離無誤（註：`#1594` 與 `#1605` 第 2 欄含 `[[0] * n` 二維陣列初始化，不符 `(core\|new\|mod)\|` 前綴故完全安全） |
| 欄位內含字面 `\|` 拆欄 | **`0` 筆** | **`1` 檔** | 第 2/3/4 欄皆零 `\|`（僅歷史 [#242](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 殘留） |
| 欄位內含雙重閉括號 `]]` | **`0` 筆** | **`89` 處（全於第 2 欄）** | 本視窗連第 2 欄程式碼亦達成 **`0` 處 `]]`**（第 3/4 欄全庫 `0` 處） |
| 第 3 欄純英文／第 4 欄含中文 | **`50/50` 合規** | **`1,251/1,251` 合規** | 第 3 欄 `0` 筆 CJK、第 4 欄 `100%` 含 CJK、零空欄 |
| 註解方括號截斷 | **`0` 筆** | **`1` 檔** | 本視窗無 `#` 與 `[[` 同行標註；實際截斷僅餘歷史 [#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) |
| Python 3.9 相容性 | **`50/50` 合規** | **`100%` 合規** | AST 掃描確認全庫 `1,251` 份解題、`patterns/**/*.py`、`scripts/*.py` 零 `X \| Y` 型別聯集、零 `int.bit_count()`、零 `match/case`、零 `pairwise`／`bisect(key=)`／`zip(strict=)`，且於 `Python 3.9.6` 全數編譯與執行通過 |
| 繁體中文純淨度（字元掃描＋Swift ICU `Hans-Hant`） | **`0` 純簡體字元**<br>（`0` 筆獨立「算法／變量」） | **`0` 視窗新漏**<br>（歷史 `#855, #879`） | 本視窗 `733` 個相異漢字字元掃描 **0 個純簡體字碼位**；Swift ICU `Hans-Hant` 詞組轉換 **0 筆差異**（僅 `#1593`/`#1595`「若干」觸發字元級 `干->乾` 誤報；`#1585`/`#1606`「不變量」屬正確名詞）；僅 [#1616](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1616.json#L31) `summary` 含 `1` 處「相同下標」（P2 微調） |

### 2.3 AST `variableMapping`、`Design` `self.` 前綴、`devPreview` 與非 `misc` 模板對齊

1. **AST `variableMapping`、鍵序、`entryPoint` 與 `Design` 類別前綴（`50/50` 滿分）**：
   - 以 Python `ast` 解析全部 `50` 份本視窗剝離碼：**`50/50` 零幻影鍵**（`VAR_KEY_RE` `100%` 合法）、**`50/50` 標準 18 鍵序**（全面含 `officialTags` 與 `rating`/`contest`）、**`50/50` `entryPoint` 精確對應類別或方法名稱**、**`50/50` `devPreview` 逐行完全同步**。
   - **設計類別 `self.<attr>` 前綴紀律（`3/3` 全數合格）**：本視窗共有 `3` 題 `Design` 類別題（`classCommands: true`），全數嚴守 `self.<attr>` 帶點號屬性鍵規範，**零裸屬性鍵**：
     - [#1600 Throne Inheritance](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1600.json#L20-L27)：`self.king`, `self.children`, `self.dead`（`3/3` 完整前綴）。
     - [#1603 Design Parking System](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1603.json#L19-L25)：`self.slots`（`1/1` 完整前綴）。
     - [#1622 Fancy Sequence](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1622.json#L21-L28)：`self.mod`, `self.vals`, `self.mul`, `self.add`（`4/4` 完整前綴）。
   - *風格備註*：`#1609`, `#1625`, `#1626` 部分 `variableMapping` 描述前綴重複了鍵名（如 `"scores (輸入的球員分數陣列)"`），其餘 47 題則直接寫描述（列 P2-4）。
2. **`binary-tree/dfs` 嚴格映射狀態**：
   - 本視窗無新增 `binary-tree/dfs` 題目（唯一樹題為採層序 BFS 模板 `bfs_2.py` 的 [#1609 Even Odd Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/bfs/1609.json)），故 `#589–#1530` 連續 **`44/44`（`100%`）嚴格映射連勝紀錄**（全庫 `70` 題）維持完整無損。
3. **本視窗全數 `13` 題非 `misc` 模板對齊核對（`13/13` 精準對齊）**：
   - [#1579](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1579.json) `graph/union-find_2.py`（類別 DSU 雙圖先類型 3 後類型 1/2 貪心，`O(E * alpha(V))` / `O(V)`，理論無 rank 細節見 P2-3）
   - [#1584](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/mst/1584.json) `graph/mst_2.py`（**首度活化**最小堆 Prim 演算法搭 `best_edge` 剪枝，`O(n^2 log n)` / `O(n^2)`）
   - [#1590](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1590.json) `prefix-sum/subarray-sum_1.py`（模 `p` 前綴餘數雜湊表求最短可移除真子陣列，`O(n)` / `O(min(n, p))`）
   - [#1591](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/1591.json) `graph/topo-sort_1.py`（矩形包圍盒依賴建圖＋Kahn 拓撲判環，`O(C * m * n)` / `O(C^2)`）
   - [#1593](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/1593.json) `backtracking/combination_1.py`（`seen` 集合去重＋上界剪枝拆分子字串，`O(n * 2^n)` / `O(n)`）
   - [#1594](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/1594.json) `dp/grid_1.py`（`max_dp`／`min_dp` 雙表二維網格 DP，`O(m * n)` / `O(m * n)`）
   - [#1595](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1595.json) `dp/bitmask_1.py`（第二組點覆蓋遮罩＋基底 `min_col` 補齊記憶化 DP，`O(size1 * size2 * 2^size2)` / `O(size1 * 2^size2)`）
   - [#1601](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/1601.json) `backtracking/combination_1.py`（上界剪枝＋`O(1)` 淨變化非零大樓數維護，`O(2^m)` / `O(n + m)`）
   - [#1609](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/bfs/1609.json) `binary-tree/bfs_2.py`（逐層 `level`/`next_level` 奇偶性＋嚴格單調檢查，`O(n)` / `O(n)`）
   - [#1610](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1610.json) `sliding-window/variable_1.py`（極角排序 `+360` 破環＋浮點容差滑窗，`O(n log n)` / `O(n)`）
   - [#1616](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1616.json) `two-pointers/converging_1.py`（雙字串前後綴對向比對＋內部回文檢查，`O(n)` / `O(1)`）
   - [#1625](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1625.json) `graph/bfs_1.py`（隱式字串狀態空間佇列式 BFS，`O(n^2 * 100)` / `O(n^2 * 100)`）
   - [#1626](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/1626.json) `dp/lis_1.py`（依 `(age, score)` 升序後加權非遞減 LIS，`O(n^2)` / `O(n)`）。

---

## 3. `solutions/misc/` 審查與模板聚類盤點（`37` 題新解／全庫 `534` 題）

本視窗 `misc` 佔比為 **`37/50`（`74.0%`）**（全庫累計 `534/1,251 = 42.7%`），且 **`37/37` 全數嚴守 `[[new|...]]` 唯一標註規範（`0` 筆誤用 `[[mod|...]]`）**。逐題檢視全部 `37` 題如下：

1. **明確可歸入現有註冊模板之誤置題（`2` 題 -> 列為 P1 重分類）**：
   - **[#1567 Maximum Length of Subarray With Positive Product](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1567.json#L39-L57)**（`1710.3`, Medium）：維護兩個滾動長度狀態 `pos_len` 與 `neg_len`，遇正數順延、遇負數互換轉移、遇 `0` 歸零並同步追蹤 `max_len`，結構與 **`dp/state-machine`（`state-machine_1.py`）** 中同屬「雙純量滾動子陣列長度＋中斷重置＋全域最大值」的 [#978](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/978.json) 完全同構（亦對應 `dp/kadane_1.py` 下處理正負號翻轉的 [#152](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/kadane/152.json)），應自 `misc` 重分類至 **`dp/state-machine`（`state-machine_1.py`）**（或 `dp/kadane_1.py`）。
   - **[#1624 Largest Substring Between Two Equal Characters](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1624.json#L35-L44)**（`1282.0`, Easy）：單趟遍歷字串 `s` 並以雜湊表 `first_pos` 記錄各字元首次出現位置，再以 `i - first_pos[ch] - 1` 更新最大距離，為 **`hashmap/lookup`（`lookup_1.py`）** 的典型應用（結構完全對應 [#219](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/219.json) 與 [#599](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/599.json)），應自 `misc` 重分類至 **`hashmap/lookup`（`lookup_1.py`）**。
2. **混合型／邊界型候選（`1` 題 -> 列為 P2 權衡）**：
   - **[#1568 Minimum Number of Days to Disconnect Island](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1568.json#L45-L93)**（`2208.6`, Hard）：結合四連通網格 Tarjan 割點 DFS（`disc`/`low` 雙陣列與根節點子樹數檢查）與「有限四連通島嶼必有度數 $\le 2$ 角落格、答案必在 `{0, 1, 2}`」之圖論定理。相較於採純鄰接表 Tarjan 找橋的 [#1192](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/1192.json)（`graph/dfs_1`），本題雖在網格上實作 DFS（近似 `graph/dfs_3`），但核心判斷與證明高度特化為割點狀態機與網格結論，暫留 `misc` 具相當合理性，亦可視團隊標準決定是否併入 `graph/dfs`（詳 P2-2）。
3. **其餘 `34` 題確認適合留置 `misc` 之分類盤點**：
   - **高難度 DP優化、位元／數學、設計題與雙堆積模擬（`10` 題）**：
     - [#1563](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1563.json)（`2087.2`, Hard）：採用結合單調分割點 `mid` 與前後綴極值表 `max_left`/`max_right` 的 `O(n^2)` 區間 DP 優化（非 `O(n^3)` 的 `dp/interval_2`）。
     - [#1569](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1569.json)（`2288.2`, Hard）：BST 結構分治遞迴結合巴斯卡組合交錯數 `math.comb`，`O(n^2)` / `O(n^2)`。
     - [#1575](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1575.json)（`2055.1`, Hard）：二維狀態 `(city, rem_fuel)` 記憶化搜尋結合剩餘距離剪枝，`O(n^2 * fuel)` / `O(n * fuel)`。
     - [#1585](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1585.json)（`2333.0`, Hard）：泡沫排序不變量＋10 數位索引佇列檢查左移阻擋，`O(n)` / `O(n)`。
     - [#1600](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1600.json)（`1768.6`, Medium, `Design`）：多方法設計類別 `ThroneInheritance`（顯式堆疊前序家族樹遍歷）。
     - [#1603](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1603.json)（`1324.2`, Easy, `Design`）：多方法設計類別 `ParkingSystem`（1-indexed 剩餘車位表）。
     - [#1606](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1606.json)（`2275.7`, Hard）：雙最小堆 `available`/`busy` 搭配虛擬環狀編號映射 `i + (sid - i) % k`（非動態中位數 `heap/two-heaps`），`O(n log k)` / `O(k)`。
     - [#1611](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1611.json)（`2345.3`, Hard）：反格雷碼（Inverse Gray Code）右移前綴 XOR 摺疊，`O(log n)` / `O(1)`。
     - [#1617](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1617.json)（`2308.7`, Hard）：Floyd-Warshall 全點對距離＋子集位元枚舉連通子樹直徑，`O(n^3 + 2^n * n^2)` / `O(n^2)`。
     - [#1621](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1621.json)（`2198.3`, Medium）：星棒法平移雙射化簡為組合數 `comb(n + k - 1, 2 * k) % mod`，`O(k)` / `O(1)`。
     - [#1622](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1622.json)（`2476.5`, Hard, `Design`）：多方法設計類別 `Fancy`（全域仿射變換＋費馬小定理模反元素）。
     *(註：上述實際含 `#1563, #1569, #1575, #1585, #1600, #1603, #1606, #1611, #1617, #1621, #1622` 計 `11` 題。)*
   - **差分陣列、雙指標前後綴、線性模擬、計數與雜湊（`23` 題）**：
     - [#1561](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1561.json)（排序後 `piles[n // 3 :: 2]` 貪心取次大）、[#1562](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1562.json)（`O(n)` 端點長度陣列動態合併追蹤長度 `m`）、[#1566](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1566.json)（`O(n)`/`O(1)` 位移 `m` 連續相等計數）、[#1572](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1572.json)（方陣主副對角線和去重中心點）、[#1573](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1573.json)（收集 `'1'` 索引計數乘法原理）、[#1574](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1574.json)（最長非遞減前綴／後綴拼接雙指標，屬前綴—後綴雙端向右推進而非對向或原地過濾）、[#1576](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1576.json)（三字母避鄰貪心填 `'?'`）、[#1577](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1577.json)（壓縮頻率平方表＋雙重迴圈因數配對）、[#1578](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1578.json)（同色段保留最大成本貪心掃描）、[#1582](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1582.json)（行列計數兩次掃描）、[#1583](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1583.json)（偏好順位查找表模擬）、[#1588](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1588.json)（元素奇數長度子陣列出現次數貢獻公式）、[#1589](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1589.json)（差分陣列＋排序不等式）、[#1592](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1592.json)（空格均分與尾端餘數組合）、[#1598](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1598.json)（`O(1)` 資料夾深度計數，未用顯式堆疊）、[#1599](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1599.json)（摩天輪輪轉利潤直接模擬）、[#1604](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1604.json)（員工時間戳分組排序後滑動檢查三連刷）、[#1605](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1605.json)（西北角法行列和貪心建構矩陣）、[#1608](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1608.json)（截斷計數排序＋後綴和 `O(n)` 特徵值搜尋）、[#1614](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1614.json)（`O(1)` 括號深度計數，與 `#1541` 一致未用顯式堆疊）、[#1615](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1615.json)（鄰接集合城市對網路秩枚舉）、[#1619](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1619.json)（排序前後各去 `5%` 截尾均值）、[#1620](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1620.json)（包圍盒內整數格點字典序枚舉）。

### 3.1 聚類評估結論

- **`Design` 設計類別（累計 `36` 題）**：本視窗新增 `#1600, #1603, #1622` 計 `3` 題，`misc` 內累計 `36` 題多方法設計題，全數正確保留於 `misc` 且 `self.<attr>` 前綴合規。
- **`Heap (Priority Queue)`（`29` 題官方標籤／`20` 題實作 `heapq`）**：本視窗新增 `#1606`（雙堆虛擬環狀編號），累計 `20` 題呼叫 `heapq`。
- **`Difference Array`（差分陣列）**：本視窗新增 `#1589`（搭配排序不等式），與歷史差分題（如 `#1094, #1109, #1526`）持續累積 `prefix-sum/diff-array_1.py` 模板萃取價值。
- **`Fenwick Tree / BIT`（`5` 題）** 與 **`sliding-window/fixed_1.py`（`6` 題候選）**：本視窗無新增實作題，維持既有儲備規模。

---

## 4. 高難度題組深度審查（`Rating >= 2200` 與 `2000–2199` 全數題組）

*(註：本視窗共有 `14` 題 Hard，全數分布於 `Rating >= 2000`；`< 2000` 區間 `0` 題 Hard。)*

### 4.1 `Rating >= 2200` 梯隊全數深度檢驗（本視窗 `9` 題）

1. **[#1595 Minimum Cost to Connect Two Groups of Points](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/1595.json#L45-L68)（Rating `2537.8` 本視窗最高分, Hard, `dp/bitmask_1.py`, 17L, `D=0.294`）**：
   - **數學不變量與模板對齊**：由於題目所有邊權非負，任一最優二分圖邊覆蓋必等價於「第一組每個點各自恰好選一條連向第二組的最小必要邊（若連超過一條而其對端已有其他連線，必可刪去不增成本），再將第二組仍未覆蓋的點 `j` 各自以 `min_col[j]` 補齊連回第一組」。嚴謹對齊 `dp/bitmask_1.py` 之 `@lru_cache(None)` `dp(used_mask, curr_idx)` 結構，`O(size1 * size2 * 2^size2)` / `O(size1 * 2^size2)` 完全最優。經獨立「枚舉所有 $2^{\text{size1} \cdot \text{size2}}$ 邊子集暴力最小二分覆蓋」比對全部 `4` 筆測資與 `30` 組隨機矩陣，**`100%` 完全一致**。
2. **[#1622 Fancy Sequence](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1622.json#L35-L63)（Rating `2476.5`, Hard, `misc`, 20L, `D=0.300`）**：
   - **全域仿射變換與模反元素條件**：以 `(self.mul * raw + self.add) % self.mod` 統一維護累積線性變換，`addAll`/`multAll`/`getIndex` 皆為 `O(1)`，`append` 透過 `pow(self.mul, self.mod - 2, self.mod)` 逆向正規化為 `O(log MOD)`。關鍵不變量在於題目限制 `1 <= m <= 100 < 10^9 + 7` 且 `10^9 + 7` 為質數，故 `self.mul % self.mod != 0` 恆成立、費馬小定理模反元素必存在（建議於 `summary` 補充此前提說明，見 P2-3）。`self.<attr>` 全數合規，經獨立 `O(n)` 模擬器對比 `20` 組隨機 `100` 步操作序列，**`100%` 完全一致**。
3. **[#1611 Minimum One Bit Operations to Make Integers Zero](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1611.json#L31-L40)（Rating `2345.3`, Hard, `misc`, 7L, `D=0.286`）**：
   - **格雷碼逆映射正確性**：兩種位元翻轉操作恰好定義格雷碼序列 $G(k) = k \oplus (k \gg 1)$ 的相鄰移步，故歸零最少步數等於 $G^{-1}(n)$，透過 `while n > 0: ans ^= n; n >>= 1` 達成 `O(log n)` / `O(1)` 最優解。經獨立狀態空間 BFS 驗證 `0..99` 全數整數與全部 `7` 筆測資（含 `n = 0, 1, 10^9 -> 756249599`）並檢驗 `(ans ^ (ans >> 1)) == n`，**`100%` 完全一致**。
4. **[#1585 Check If String Is Transformable With Substring Sort Operations](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1585.json#L33-L55)（Rating `2333.0`, Hard, `misc`, 16L, `D=0.250`）**：
   - **冒泡排序不變量與佇列檢查**：任意子字串升冪排序等價於允許相鄰逆序交換，故數字 `digit` 可左越較大數字但絕不可左越尚未使用的較小數字，且相同數字相對順序不變。以 10 個 `deque` 儲存索引並逐字檢驗 `positions[smaller][0] < pos`，達 `O(10 * n) = O(n)` / `O(n)` 最優解。經獨立相鄰逆序交換狀態 BFS 對全部 `7` 筆測資與 `50` 組隨機字串交叉比對，**`100%` 完全一致**。
5. **[#1617 Count Subtrees With Max Distance Between Cities](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1617.json#L37-L74)（Rating `2308.7`, Hard, `misc`, 31L, `D=0.226`）**：
   - **樹的誘導子圖與唯一路徑性質**：Floyd-Warshall 先求全樹距離矩陣（`O(n^3)`），因樹無環故任一誘導子圖為森林，滿足 `edge_cnt == len(nodes) - 1` 若且唯若連通為子樹，且樹上唯一簡單路徑保證子樹內兩點距離與原樹距離相同。總複雜度 `O(n^3 + 2^n * n^2)` / `O(n^2)` 精確（`0.58 ms`）。經獨立「子集 BFS 判連通＋逐點 BFS 求直徑」比對全部 `4` 筆測資，**`100%` 完全一致**。
6. **[#1591 Strange Printer II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/1591.json#L39-L81)（Rating `2290.9`, Hard, `graph/topo-sort_1.py`, 35L, `D=0.143`）**：
   - **包圍盒拓撲依賴與模板對齊**：掃描矩陣建立各顏色最小包圍矩形 `bounds[c]`，將包圍矩形內出現的異色 `other` 建為去重有向邊 `c -> other`，再套用 Kahn `topo-sort_1.py` 以 `len(order) == len(bounds)` 判無環。`O(C * m * n)` / `O(C^2)` 精確。經獨立「反覆剝離純色（或已清除色）矩形」演算法對比全部 `6` 筆測資與 `50` 組隨機矩陣，**`100%` 完全一致**。
7. **[#1569 Number of Ways to Reorder Array to Get Same BST](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1569.json#L42-L62)（Rating `2288.2`, Hard, `misc`, 14L, `D=0.286`）**：
   - **BST 分治與組合交錯**：固定根節點 `arr[0]` 並依大小拆分 `left`/`right`，保留各自內部相對順序下交錯組合數為 `comb(len(left) + len(right), len(left))`，遞迴相乘取模並扣除原始排列 `- 1`。`O(n^2)` / `O(n^2)`（反映偏斜樹遞迴切片空間）。經獨立「枚舉全排列實際插入 BST 比對拓撲結構」驗證小規模測資並核對 `n = 18 -> 216212978`，**`100%` 完全一致**。
8. **[#1606 Find Servers That Handled Most Number of Requests](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1606.json#L40-L66)（Rating `2275.7`, Hard, `misc`, 18L, `D=0.333`）**：
   - **虛擬環狀編號不變量**：處理請求 `i` 時，將釋放伺服器 `sid` 映射為 `i + (sid - i) % k`。透過數學歸納法可證每步處理前 `available` 中所有虛擬編號皆落於 `[i, i + k - 1]` 且模 `k` 餘數兩兩相異，若 `i` 閒置必為堆頂於本輪彈出，其餘殘留元素必 $\ge i + 1$ 並自然跨入下輪區間 `[i + 1, i + k]`，故 `available[0] % k` 恆為 `i % k` 起算首台閒置伺服器。`O(n log k)` / `O(k)` 純標準函式庫最優，且全部 `5` 筆測資皆含 `"unordered": true`。經獨立 `O(n * k)` 環狀掃描模擬對比全部 `5` 筆測資與 `100` 組隨機調度測試，**`100%` 完全一致**。
9. **[#1568 Minimum Number of Days to Disconnect Island](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1568.json#L41-L94)（Rating `2208.6`, Hard, `misc`, 43L, `D=0.186`）**：
   - **Tarjan 割點單趟判別**：同步統計島嶼連通分量數 `components`、陸地格數 `land_count` 與割點旗標 `has_articulation`（兼顧非根節點 `low[nr][nc] >= disc[r][c]` 與根節點 `children >= 2`），精準覆蓋 `0` 座／多座島（`0` 天）、單格或具割點（`1` 天）、雙格或雙連通角落（`2` 天）。`O(m * n)` / `O(m * n)` 最優。經獨立「枚舉移除任一陸地格＋BFS 重數連通分量」對比全部 `7` 筆測資與 `100` 組隨機網格，**`100%` 完全一致**（P2 歸類權衡見 P2-2）。

### 4.2 `2000–2199` 高難題組深度檢驗（本視窗 `8` 題：`5` Hard ＋ `3` Medium）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與獨立交叉驗證評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#1621](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1621.json) | Number of Sets of K Non-Overlapping Line Segments（`2198.3`, Medium） | `misc`（7L, `0.286`） | 星棒法右移第 `i` 條線段端點 `+(i - 1)`，將相鄰允許重疊端點雙射化為從 `n + k - 1` 點選 `2k` 嚴格遞增端點：`comb(n + k - 1, 2 * k) % mod`；`O(k)` / `O(1)`（`6` 筆測資及 `n in 2..11, k in 1..n-1` 全量比對 `O(n^2 * k)` 樸素區間 DP `100%` 一致）。 | **組合雙射最優** |
| [#1610](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1610.json) | Maximum Number of Visible Points（`2147.2`, Hard） | `sliding-window/variable_1`（24L, `0.250`） | 分離原點重合點 `same_loc`，其餘以 `atan2` 轉角度排序並複製 `+360.0` 破環，套用 `variable_1` 滑窗條件 `angles[right] - angles[left] > angle + 1e-9`（題限 `0 <= angle < 360` 不會重複計數）；`O(n log n)` / `O(n)`（`7` 筆經 `O(n^2)` 環狀計數交叉驗算 `7/7` 一致）。 | **極角滑窗最優** |
| [#1579](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1579.json) | Remove Max Number of Edges to Keep Graph Fully Traversable（`2131.8`, Hard） | `graph/union-find_2`（37L, `0.189`） | 擴充類別 DSU 加入 `self.components` 與 `union() -> bool`，第一輪優先合併類型 3 共用邊（顯式求值 `merged_a` 與 `merged_b` 避免 `or` 短路漏更），第二輪分併類型 1/2，終檢兩者皆剩 `1` 分量；`O(E * alpha(V))` / `O(V)`（`5` 筆包含 `n=1` 無邊及單點過關；無 rank 理論註記見 P2-3）。 | **雙並查集貪心** |
| [#1601](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/1601.json) | Maximum Number of Achievable Transfer Requests（`2118.8`, Hard） | `backtracking/combination_1`（25L, `0.240`） | 組合回溯原地維護 `delta` 淨流量，以 `O(1)` 增減 `non_zero` 棟數（正確處理 `src == dst` 自環）搭配 `chosen + (m - start) <= max_req` 上界剪枝；`O(2^m)` / `O(n + m)`（`5` 筆含自環測資經 `2^m` 位元遮罩暴力驗算 `5/5` 一致）。 | **回溯剪枝精確** |
| [#1563](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1563.json) | Stone Game V（`2087.2`, Hard） | `misc`（27L, `0.222`） | 由於正數石堆左半總和隨 `r` 單調推進分割點 `mid`，維護 `max_left`／`max_right` 前後綴極值表於 `O(1)` 轉移並正確區分 `left_sum * 2 == total` 平手時自 `mid + 1` 取右綴極值，將 `O(n^3)` 區間 DP 優化至 `O(n^2)` / `O(n^2)`（`6` 筆測資與 `50` 組隨機陣列比對 `O(n^3)` 暴力區間 DP `100%` 一致）。 | **單調優化最優** |
| [#1575](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1575.json) | Count All Possible Routes（`2055.1`, Hard） | `misc`（19L, `0.263`） | `@lru_cache(None)` 記憶化 `dfs(city, rem_fuel)`，預剪枝 `abs(locations[city] - locations[finish]) > rem_fuel` 並允許反覆造訪 `finish`；`O(n^2 * fuel)` / `O(n * fuel)`（`4` 筆含 `start == finish` 經自底向上油量表 DP 交叉驗算 `4/4` 一致）。 | **記憶化 DP 正確** |
| [#1590](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1590.json) | Make Sum Divisible by P（`2038.9`, Medium） | `prefix-sum/subarray-sum_1`（16L, `0.312`） | 計算全陣列總和餘數 `target = sum(nums) % p`，為 `0` 早退，否則以 `last_seen = {0: -1}` 追蹤模 `p` 餘數最新索引求最小移除真子陣列長度（禁止全刪）；`O(n)` / `O(min(n, p))`（`7` 筆含大數與單元素無解經 `O(n^2)` 暴力驗算 `7/7` 一致）。 | **模前綴表精準** |
| [#1626](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/1626.json) | Best Team With No Conflicts（`2027.4`, Medium） | `dp/lis_1`（12L, `0.333`） | 依 `(age, score)` 升序排序確保同年齡必依分數非遞減排列而可同時選入，套用加權非遞減 `dp/lis_1`；`O(n^2)` / `O(n)`（`6` 筆含同年齡與純遞減經位元遮罩子集暴力驗算 `6/6` 一致）。 | **加權 LIS 精準** |

---

## 5. 分級行動建議（P0 / P1 / P2）與 `1250 -> 1300` 展望（`LC #1627+`）

#### P0 — 本視窗零建置／演算法／驗證阻礙；持續追蹤歷史安全網
- **確認本視窗（`#1561–#1626`）有 `0` 個 P0 阻礙**：全庫 `1,251/1,251` 於 `Python 3.9.6` 通過驗證、`patterns/*/*.py` 編譯無誤、`npx tsc --noEmit --incremental false` 通過、`61/61` Pattern 全數維持活化（且成功活化 `mst_2.py`）、`50/50` 零純簡體字元、零幻影鍵、`Design` 類別 `3/3` 全數遵守 `self.<attr>` 前綴、零密度超標、零 Python 3.10+ 語法、全數高難題獨立交叉驗證通過。
- **歷史延續 P0 安全網（未異動，維持追蹤）**：仍追蹤前期 `audit_1050.md` 所列 `fairCandySwapTest`（`#888`）、`constructPrePostTest`（`#889`）、`threeEqualPartsTest`（`#927`）、`linked_to_list` 成環斷言、`methodTreeOutputs`、`treeNodeLookupArgs` `None` 斷言與 `ns` `try ... finally` 清理。

#### P1 — 本視窗新增 `2` 項（明確誤置 `misc` 重分類）；延續歷史積壓
1. **將 [#1567 Maximum Length of Subarray With Positive Product](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1567.json) 重分類至 `solutions/dp/state-machine/1567.json`**：
   - 其維護滾動雙長度狀態 `pos_len`/`neg_len` 與歸零重置之結構與 `#978`（`dp/state-machine_1.py`）完全同構（亦可對照 `#152` 歸入 `dp/kadane_1.py`），應遷離 `misc` 並補標 `[[mod|...]]` 與 `templateVariant`。
2. **將 [#1624 Largest Substring Between Two Equal Characters](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1624.json) 重分類至 `solutions/hashmap/lookup/1624.json`**：
   - 其單趟雜湊表 `first_pos[ch] = i` 首見索引查詢完全對應 `hashmap/lookup_1.py`（與 `#219`、`#599` 同構），應遷移以維持單趟索引查表模板一致性。
3. **歷史遺留 P1 待補項目（未異動，維持追蹤）**：
   - 既有未重分類積壓：`#1515`（四向座標搜尋尖點停滯）、`#1542`（`prefix-sum/subarray-sum_1`）、`#1544`（`stack/matching_1`）、`#1508`（`heap/k-way-merge_1`）、`#1325`（高亮密度 `41.7%`）、`#1316`（`O(n^3)` 複雜度標示）、`#1346`（`hashmap/lookup_1`）、`#1356/#1362`（清理 `[[mod|...]]`）。
   - 歷史 `self.` 裸屬性鍵回溯補齊，以及 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 自動化檢核規則增設（「禁止 `misc` 使用 `[[mod|`」、「高亮密度 `> 35%` 警示」、「AST 識別字／`self.` 屬性一致性」、「`devPreview` 同步檢查」）、既有驗證器硬化與 **`heap/top-k_1.py`**／**`prefix-sum/diff-array_1.py`**／**`sliding-window/fixed_1.py`** 高頻模板萃取。

#### P2 — 本視窗微調（`4` 項）、歷史收尾與 `1250 -> 1300` 展望（`LC #1627+`）
1. **本視窗 `4` 項 P2 觀察**：
   - **繁體中文詞彙微調**：將 [#1616](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/1616.json#L31) `summary` 中「在相同下標切割」改為臺灣標準譯詞「在相同索引切割」。
   - **混合／特化題歸屬權衡**：評估 [#1568](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1568.json)（網格 Tarjan 割點＋連通數定理）是否因圖論定理特化而維持 `misc`，抑或比照 `#1192`（`graph/dfs_1`）歸入 `graph/dfs_3`。
   - **理論複雜度、不變量註記與多解驗證強化**：
     - [#1579](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/1579.json#L38) 沿用 `union-find_2.py` 僅具路徑壓縮而無按秩合併，嚴格最壞攤銷複雜度為 `O(E log V)`（可選擇性補上 `rank`/`size` 陣列或附註說明）。
     - [#1622](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1622.json#L33) 可於 `summary` 明確附註本題限制 `1 <= m <= 100 < 10^9 + 7`，故 `self.mul % self.mod != 0` 恆成立、費馬小定理模反元素無除零風險。
     - [#1576](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1576.json) 與 [#1605](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1605.json) 具多重合法輸出，目前透過固定順序貪心比對單一 `expected` 通過驗證；若未來擴充性質驗證器可支援任意合法解。
   - **`variableMapping` 格式一致性**：[#1609](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/bfs/1609.json)、[#1625](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1625.json) 與 [#1626](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lis/1626.json) 於說明開頭重複鍵名（如 `"scores (輸入的球員分數陣列)"`），未來批次可維持直接撰寫中文說明之統一格式。
2. **下視窗（`1250 -> 1300`，自 `LC #1627` 起）前瞻規劃與模板預警**：依 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 檢視接續 `50` 題有評分競賽題（`#1627–#1694`），超高難題密度續維持高檔（**`9` 題 `>= 2200` ＋ `6` 題 `2000–2199`**）：
   - **`Rating >= 2200` 超高難度（`9` 題）**：`#1659 Maximize Grid Happiness`（`2655.2`, 網格輪廓線狀態壓縮 DP）、`#1687 Delivering Boxes from Storage to Ports`（`2610.1`, 單調佇列優化 DP **`monotonic-queue/standard_1.py`**）、`#1675 Minimize Deviation in Array`（`2533.3`, 最大堆積縮減極差）、`#1632 Rank Transform of a Matrix`（`2529.5`, 同值並查集＋拓撲排序）、`#1681 Minimum Incompatibility`（`2390.0`, 子集位元遮罩 DP **`dp/bitmask_1.py`**）、`#1674 Minimum Moves to Make Array Complementary`（`2333.2`, 差分陣列區間計數）、`#1655 Distribute Repeating Integers`（`2307.0`, 子集枚舉位元遮罩 DP **`dp/bitmask_1.py`**）、`#1627 Graph Connectivity With Threshold`（`2221.4`, 因倍數建邊並查集 **`graph/union-find_1.py`**）、`#1649 Create Sorted Array through Instructions`（`2207.9`, Fenwick Tree / BIT 計逆序對）。
   - **`2000–2199` 高難度（`6` 題）**：`#1691 Maximum Height by Stacking Cuboids`（`2171.7`, 三維旋轉排序後 **`dp/lis_1.py`**）、`#1654 Minimum Jumps to Reach Home`（`2124.0`, 帶方向狀態圖 **`graph/bfs_1.py`**）、`#1639 Number of Ways to Form a Target String Given a Dictionary`（`2081.7`, 欄位計數二維／滾動 DP）、`#1643 Kth Smallest Instructions`（`2080.0`, 組合數逐位構造）、`#1648 Sell Diminishing-Valued Colored Balls`（`2050.3`, 二分閾值或降序階梯貪心）、`#1686 Stone Game VI`（`2000.8`, `a[i] + b[i]` 貪心排序博弈）。
   - **對齊與結構提醒**：請優先將 **`#1627`** 對齊 `graph/union-find`、**`#1654`** 對齊 `graph/bfs_1`、**`#1687`** 對齊 `monotonic-queue/standard_1`、**`#1681/#1655`** 對齊 `dp/bitmask_1`、**`#1691`** 對齊 `dp/lis_1`，並持續為 `Design` 題嚴格加上 `self.<attr>` 前綴與為單調性題保持 `<= 35%` 高亮密度。
