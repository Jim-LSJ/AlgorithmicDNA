# AlgorithmicDNA 1,100 題里程碑品質審查報告（LC #1–#1431，聚焦 #1370–#1431）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `1,100` 題、共 `1,101` 份解題 JSON，全庫仍僅 `#42` 採雙解；`nextProblemId = 1432`；`skipped` 累計 `331` 題，其中 `#1369–#1431` 新增 `13` 題跳題，包含 `8` 題 `non_algorithm:Database` `#1369, #1378, #1384, #1393, #1398, #1407, #1412, #1421` 與 `5` 題 `paid_only` `#1426–#1430`；全庫累計 `211` 題 `paid_only`、`107` 題 `Database`、`4` 題 `Shell`、`9` 題 `Concurrency`；`failed = {}`）。
  - *視窗邊界說明*：前次 [audit_1050.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_1050.md)（基於 `652272e`／`07a85a3`）已完整審查至 `#1368`（累計 `1,050` 題／`1,051` 份，`nextProblemId = 1369`），故 1,100 題里程碑之**新增 50 題實作視窗為 LC `#1370–#1431`（`50` 題新解）**；自 `07a85a3` 至 `HEAD`（`7ae6d08`）共異動 `53` 檔（`50` 份新解、`progress.json`、`PATTERN_INDEX.md` 與 `scripts/validate_solution.py`），既有 `<= #1368` 解題檔、`patterns/`、`src/` 與 `Code Interview Cheetsheet.*` 全數零異動。
- **本視窗統計（LC `#1370–#1431`）**：共 `50` 題新解（`17` 題非 `misc`、`33` 題 `misc`，`misc` 佔比由上期 `56.0%` 升至 `66.0%`；難度分布為 `14` 題 Easy、`24` 題 Medium、`12` 題 Hard）；累計 `322` 筆測資（平均每題 `6.44` 筆，範圍 `5–8` 筆）。**`49/50`（`98.0%`）收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（僅 `#1379` Easy 非競賽題無評分；有評分者範圍 `1118.1–2666.7`、平均 `1591.9`，橫跨 `Biweekly Contest 21` 至 `Weekly Contest 186` 共 `13` 場競賽；全庫 `1,101` 份檔案與評分表 `0` 筆誤差）。本視窗含 **`2` 題 `Rating >= 2200` 超高難度題目**（`#1397` `2666.7`、`#1388` `2409.8`）、**`5` 題 `2000–2199`**（`#1420` `2175.7`、`#1383` `2091.4`、`#1371` `2040.5`、`#1425` `2032.5`、`#1406` `2026.9`），以及 **`6` 題 `< 2000` Hard**（`1679.3–1919.6`）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。全庫零引用資源維持 **`1` 個 `user` Pattern（`graph/mst`）與 `6` 支 `user` Variant**；全部 **`24/24`（`100%`）`auto_added` Pattern 與 `40/40`（`100%`）`auto_added` Variant 持續維持 100% 實戰引用率**，本視窗實際取用 `5` 個 `auto_added` Pattern（`7` 題）與 `7` 支 `auto_added` Variant（`8` 題）。
- **自動驗證結果**：於系統環境 `Python 3.9.6` 執行 `python3 scripts/validate_solution.py --all`，**`1101/1101` 全數 `[PASS]`**（`validate_file` 實測總耗時 `4893.68 ms`，歷史最慢仍為 `#479` `2564.21 ms` 與 `#488` `918.34 ms`；本視窗 **`46/50` `< 1 ms`**、最慢僅 `#1420` `20.79 ms` 與 `#1399` `3.00 ms`）；`npx tsc --noEmit --incremental false` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 全文 `595` 行與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 推導輸出**完全逐字元一致**；本次審查嚴格遵守唯讀限制，僅寫入本報告 [audit_1100.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_1100.md)。

> [!NOTE]
> **Milestone 1,100 核心結論（`0` 個新 P0／`0` 個新 P1／`2` 項視窗 P2 觀察；歷史遺留依原級追蹤 — 可安全進行 Vercel 部署）**：
> - **上期視窗 P1 四大紀律於本視窗全數歸零**：(1) **高亮密度 `<= 35%`**：本視窗 `50/50` 全部合規（**`0/50` 超標**，非 `misc` 最高 `0.333`、平均 `0.265`；`misc` 最高 `0.312`、平均 `0.224`；全視窗平均 `0.238`）；(2) **`misc` `[[mod|...]]` 禁用**：`0/33`（`100%` 嚴守 `[[new|...]]`）；(3) **設計題 `self.<attr>` 前綴對齊**：`#1381` 與 `#1396` 全數帶 `self.` 前綴（**`50/50` 嚴格 AST 對齊**，`0` 裸屬性鍵、`0` 幻影鍵）；(4) **複雜度標示**：`50/50` 實測與標註皆相符，未見如前期 `#1316` 之退化落差。
> - **`binary-tree/dfs` 嚴格映射推進至連續 `41/41` 零誤選**：本視窗 `4` 題 [#1372](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1372.json#L20)（`dfs_3` Postorder）、[#1373](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1373.json#L21)（`dfs_3` Postorder）、[#1379](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1379.json#L18)（`dfs_2` Preorder）、[#1382](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1382.json#L21)（`dfs_1` Inorder）全數精準對位，將 `#589–#1382` 零誤選連勝紀錄延續至 **`41/41`（`100%`）**。
> - **Python 3.9 相容性、繁體純淨度、`entryPoint` 與 `devPreview` 同步全數達標**：全庫 `1,101` 份解題、`patterns/**/*.py` 與 `scripts/*.py` **零** `X | Y` 型別聯集、**零** `int.bit_count()` / `match/case` / Python 3.10+ 語法；`#1370–#1431` **`50/50` 零真實簡體中文洩漏**（僅 `#1388` 引用「打家劫舍 II」為台灣譯名慣例與 ICU 誤報）、**`50/50` 標準鍵序**（含全面補齊 `officialTags`）、**`50/50` `devPreview` 逐行同步**、**`50/50` `entryPoint` 潔淨**、**`0` 筆 `[[core|...]]`**。
> - **本視窗 `5` 支新性質驗證器與雙雄題組全面通過**：`oddCountStringTest`（`#1374`）、`clonedTreeTargetTest`（`#1379`）、`balancedBstOutput`（`#1382`）、`happyStringTest`（`#1405`）、`reformatAlternatingTest`（`#1417`）皆邏輯嚴密；`Rating >= 2200` 兩題 `#1397`（`2666.7`）與 `#1388`（`2409.8`）經獨立演算法交叉驗算全數通過。
> - **視窗微瑕（`2` 項 P2）與歷史追蹤**：僅 [#1423](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1423.json#L18) 屬固定長度視窗再借用 `variable_2`（第 5 例，強化未來獨立 `sliding-window/fixed_1.py` 萃取理由），以及 `scripts/validate_solution.py` 新驗證器（`clonedTreeTargetTest`／`balancedBstOutput`）可補強防呆保護；`audit_1050.md` 所列歷史 P0/P1/P2 項目本視窗未回溯修改，維持追蹤於第 5 節。

---

## 1. 里程碑增量總覽（`1050 -> 1100`，LC `#1370–#1431`）

### 1.1 進度狀態、跳題分布與評分校準

1. **進度與檔案結構對帳（[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)）**：
   - `completed`：`1,100` 題（較 1,050 里程碑 `+50` 題，題號跨度 `1..1431`）；解題 JSON 總檔數 `1,101` 份（全庫僅 `#42` 採雙解）。
   - `nextProblemId`：`1432`；`failed`：`{}`。
   - `skipped`：累計 `331` 題（`+13` 題），本視窗新增包含 `8` 題 `non_algorithm:Database`（`#1369, #1378, #1384, #1393, #1398, #1407, #1412, #1421`）與 `5` 題 `paid_only`（`#1426, #1427, #1428, #1429, #1430`）。全庫跳題分類明細：`paid_only` `211` 題、`Database` `107` 題、`Concurrency` `9` 題、`Shell` `4` 題。
   - 驗證：`1,100 + 331 = 1,431`，與 `nextProblemId = 1432` 完全吻合，且新增 `completed` 題號集合與視窗 `50` 份解題檔 `#1370–#1431` 一一對應。
2. **Zerotrac `rating` 與 `contest` 校準**：
   - 逐一比對 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與全庫 `1,101` 份 JSON：**`1,101/1,101`（`100%`）完全精確一致**，且全庫 **0 筆** `"contest": null` 或無評分題目多餘 `contest` 欄位。
   - 本視窗 `50` 題難度與評分級距分布（`49/50` 具競賽評分，跨 `Biweekly Contest 21–25` 與 `Weekly Contest 179–186` 共 `13` 場競賽）：
     - **無 Rating（`1` 題）**：`#1379`（Easy，非週賽題目，`rating: null` 且無 `contest` 欄位）。
     - **`< 1600`（`29` 題）**：`13` 題 Easy（`1118.1–1369.0`）與 `16` 題 Medium（`1286.0–1575.6`）。
     - **`1600–1999`（`13` 題）**：`7` 題 Medium（`#1386` `1636.7`、`#1419` `1689.8`、`#1401` `1709.0`、`#1372` `1713.3`、`#1391` `1745.6`、`#1424` `1779.8`、`#1405` `1820.6`）與 `6` 題 Hard（`#1402` `1679.3`、`#1377` `1823.9`、`#1411` `1844.6`、`#1392` `1876.1`、`#1373` `1913.7`、`#1416` `1919.6`）。
     - **`2000–2199`（`5` 題）**：`1` 題 Medium（`#1371` `2040.5`）與 `4` 題 Hard（`#1406` `2026.9`、`#1425` `2032.5`、`#1383` `2091.4`、`#1420` `2175.7`）。
     - **`>= 2200`（`2` 題，全為 Hard）**：`#1388`（`2409.8`）、`#1397`（`2666.7`）。

### 1.2 模板庫覆蓋率與 `auto_added` 利用率（[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json)）

| 資源類型 | 總數 | `user` 數量 | `auto_added` 數量 | 全庫零引用數 | `auto_added` 實戰引用率 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pattern** | `61` | `37` | `24` | `1`（`graph/mst`） | **`24/24`（`100%`）**（最低引用 `1` 次：`design/lru-cache`） |
| **Variant** | `106` | `66` | `40` | `6`（全為 `user`：`mst_1`, `mst_2`, `number-of-lis_2`, `dijkstra_2`, `max-overlap_2`, `partition_1`） | **`40/40`（`100%`）**（最低引用 `1` 次：`array/cyclic-sort_1`, `binary-tree/construct_2`, `design/lru-cache_1`, `graph/dfs_2`） |

- **本視窗 `auto_added` 實戰取用與對齊評估**：本視窗（`1050 -> 1100`）未新增 Pattern 或 Variant；`auto_added` 資源於本視窗高度活絡，共計使用 **`5` 個 `auto_added` Pattern（覆蓋 `7` 題）** 與 **`7` 支 `auto_added` Variant（覆蓋 `8` 題）**：
  - `dp/linear`（累計升至 `32` 題）：本視窗採用 `3` 題——`linear_1`（`#1388` 陣列化滾動狀態、`#1406` 倒序三狀態滾動）與 `linear_2`（`#1416` 倒序後綴切分 DP），與模板核心結構高度契合。
  - `dp/grid`（累計 `21` 題）：本視窗採用 `grid_1` `1` 題（`#1420` 滾動 2D DP 搭平行二維前綴和表），延續既有 `#576/#688/#741/#920` 之 2D 滾動慣例。
  - `dp/state-machine`（累計 `19` 題）：本視窗採用 `state-machine_1` `1` 題（`#1411` `aba`/`abc` 雙純量狀態轉移），完美映射模板之雙純量滾動結構。
  - `dp/digit`（累計升至 `4` 題）：本視窗採用 `digit_1` `1` 題（`#1397` 結合 KMP 自動機與雙界限 `tight_low`/`tight_high`），為該模板自 `#1012` 後首度在高難度硬題中再度發揮標準教學範式價值。
  - `monotonic-queue/standard`（累計升至 `3` 題）：本視窗採用 `standard_1` `1` 題（`#1425` 單調遞減索引佇列優化 DP），順利推進低頻 `auto_added` 模板複用率。
  - `sliding-window/variable_2`（`user` Pattern 下之 `auto_added` Variant）：本視窗採用 `1` 題（`#1423`），屬固定視窗 `n - k` 問題。
- **整併評估**：全部 `24` 個 `auto_added` Pattern 與 `40` 支 `auto_added` Variant 均具備明確題組支撐且維持 `100%` 實戰引用率，目前無須合併或淘汰任何 `auto_added` 模板；尊重既有定位，不建議批次升格為 `user`。唯一可於後續增量階段獨立萃取之相關變體，為涵蓋 `#438, #567, #1297, #1343, #1423`（共 `5` 題）的固定長視窗模板 `sliding-window/fixed_1.py`。
- [PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 全文 `595` 行經記憶體重建比對，與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 邏輯**逐字元 100% 一致**（`1100` 題／`1101` 筆／`331` 跳題／`61` 個 Pattern）；全庫 `1,101` 份解題檔之 `devPreview` 亦 **`1,101/1,101` 完全同步**。

---

## 2. 標註紀律、紅字高亮密度與語法／相容性檢驗

### 2.1 `<= 35%` 紅字密度控制驗收（`#1370–#1431` 與歷期比較）

沿用既有計算口徑（含 `[[mod|...]]` 或 `[[new|...]]` 之程式碼行數 ／ 剝離標記後非空白程式碼總行數）測量本視窗與全庫：

| 指標（非 `misc` 解題） | `#1141–#1235` (`32`, 950) | `#1236–#1310` (`32`, 1000) | `#1311–#1368` (`22`, 1050) | **`#1370–#1431` (`17`, 本期)** | 變化與驗收結論 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **平均紅字密度（Mean）** | `0.243` | `0.229` (`0.2285`) | `0.229` (`0.2285`) | **`0.265` (`0.2647`)** | 穩定維持於 `<= 27%` 優異區間 |
| **中位數紅字密度（Median）** | `0.263` | `0.229` (`0.2290`) | `0.218` (`0.2183`) | **`0.267` (`0.2667`)** | 中位數平穩落於 `0.267` |
| **最高紅字密度（Max）** | `0.333` | `0.333` | `0.417` (`#1325`: `5/12`) | **`0.333` (`#1372`: `5/15`)** | **全數重回 `<= 33.3%` 紅線內** |
| **平均 `[MOD/NEW]` 筆數** | `4.44` | `4.91` | `4.36` | **`4.82`** | 重點改寫精準聚焦 |
| **`0` 標註題數** | `1` | `0` | `0` | **`0`** | 全數保留關鍵改寫標註 |
| **密度 `> 0.35` 題數（佔比）** | `0/32` (`0.0%`) | `0/32` (`0.0%`) | `1/22` (`4.5%`) | **`0/17` (`0.0%`)** | **零超標，完美收斂** |
| **密度 `> 0.40` 題數（佔比）** | `0/32` (`0.0%`) | `0/32` (`0.0%`) | `1/22` (`4.5%`) | **`0/17` (`0.0%`)** | **零超標，完美收斂** |

- **本視窗密度分布明細**：
  - **非 `misc`（`17` 題）**：無任何超標個案，前高僅 [#1372](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1372.json)（`5/15 = 0.333`）、[#1382](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1382.json)（`6/19 = 0.316`）、[#1376](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1376.json)（`5/16 = 0.312`）與 [#1416](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1416.json)（`5/16 = 0.312`）；高難度長碼 [#1397](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/1397.json)（`8/39 = 0.205`）、[#1420](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/1420.json)（`5/20 = 0.250`）與 [#1388](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1388.json)（`4/14 = 0.286`）皆高度精簡。
  - **`misc`（`33` 題）**：平均紅字密度再顯著下降至 **`0.224`（`0.2241`）**（中位數 `0.222`、平均 `3.24` 筆、最大值僅 **`0.312`**：[#1383](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1383.json) `5/16`，其次為 `#1409` `3/10 = 0.300` 與 `#1396` `5/17 = 0.294`；**`0/33` 超出 `35%`**）。
  - **視窗合計與全庫總計**：本視窗全體 `50` 題平均密度 **`0.238`（`0.2379`）**（中位數 `0.250`、最大值 `0.333`、**`0/50` 超標**）。全庫 `1,101` 筆合計：非 `misc`（`669` 筆）平均 **`0.327`（`0.3274`）**（`> 0.35` 維持 `266/669 = 39.8%`、`> 0.40` 降至 **`196/669 = 29.3%`**），`misc`（`432` 筆）平均續降至 **`0.410`（`0.4104`）**（`> 0.35` 佔比降至 `210/432 = 48.6%`），全庫總平均由 `0.366` 續降至 **`0.360`（`0.3599`）**。

### 2.2 標註語法衛生、Python 3.9 相容性與繁體中文純淨度

| 檢驗項目 | `#1370–#1431` (`50`) | 全庫 (`1,101` + 模板/腳本) | 實測明細 |
| :--- | :---: | :---: | :--- |
| `[[core\|...]]` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| `misc` 誤用 `[[mod\|...]]` | **`0` 筆** | **`3` 檔（歷史）** | 本視窗 `33/33` 嚴守 `[[new\|...]]`；僅餘歷史 `#1346, #1356, #1362` |
| 殘留未剝離標記／破損 | **`0` 檔** | **`0` 檔** | `strip_annotations` 後零殘留 |
| 欄位內含字面 `\|` 拆欄 | **`0` 筆** | **`1` 檔** | 僅歷史 [#242](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 殘留 `Σ\|)` |
| 第 3／4 欄含巢狀 `]]` | **`0` 筆** | **`0` 筆** | 第 2 欄程式碼本視窗含 `5` 處雙重索引 `]]`（`#1391` 3 處、`#1392` 1 處、`#1397` 1 處；全庫 `83` 處），均安全通過 `ANNO_RE` 與 [shiki.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/shiki.ts#L26) |
| 第 3 欄無 CJK、第 4 欄含 CJK | **`50/50` 合規** | **`1,101/1,101` 合規** | 零空欄、語系分離 100% 合規 |
| 註解方括號截斷 | **`0` 筆** | **`1` 檔** | 僅歷史 [#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 殘留 `s[right` / `s[left` |
| Python 3.9 相容性 | **`50/50` 合規** | **`100%` 合規** | AST 與正規掃描確認全庫解題、`patterns/**/*.py`、`scripts/*.py` 零 `X \| Y` 型別聯集、零 `int.bit_count()`、零 `match/case`、零 `pairwise`／`bisect(key=)`／`zip(strict=)`，且於 `Python 3.9.6` 全數執行通過 |
| 繁體中文純淨度（Swift ICU `Hans-Hant`＋字元掃描） | **`50/50` 零洩漏** | **`1,099/1,101`** | 本視窗僅 [#1388](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1388.json#L34) 引用經典題名「打家劫舍 II」（與庫內 `#198/#213/#337` 一致，ICU 轉「捨」屬慣用語誤報），零真實簡體洩漏；全庫僅餘歷史 `#855` 與 `#879` |

### 2.3 AST `variableMapping`、`devPreview`、`entryPoint` 與 `binary-tree/dfs` 嚴格映射檢查

1. **AST `variableMapping`、鍵序與 `entryPoint`（`50/50` 全項目滿分）**：
   - 以 Python `ast` 解析所有 `1,101` 份解題剝離碼：`#1370–#1431` **`50/50` 零幻影／遺留鍵**（全庫仍餘 `157` 筆歷史遺留鍵），**`50/50` 標準鍵序**（歷史 `entryPoint` 前置異常維持 `12` 筆至 `#1044` 止），**`50/50` `entryPoint` 潔淨**（全庫 `1,101/1,101` 皆精確對應 `Solution` 方法或設計類別名稱），且 **`1,101/1,101` `devPreview` 逐行完全同步**。
   - **設計類別 `self.<attr>` 前綴紀律完全修復（`50/50` 嚴格對齊）**：本視窗 `2` 題類別設計題 [#1381 CustomStack](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1381.json#L19-L26)（`self.stack`, `self.inc`, `self.max_size`）與 [#1396 UndergroundSystem](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1396.json#L19-L32)（`self.active`, `self.route_stats`）皆精準使用帶 `self.` 前綴之屬性鍵，**嚴格 AST 前綴對齊率由上期 `47/50` 回升至 `50/50`（`100%`）**（全庫歷史裸屬性鍵維持 `49` 檔／`93` 鍵，未新增任何新案）。
2. **`binary-tree/dfs` 嚴格映射驗證（`#1372, #1373, #1379, #1382` 全數精準 -> 連勝 `41/41`）**：
   - [#1372 Longest ZigZag Path in a Binary Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1372.json#L20)：先分別遞迴 `postorder(node.left)` 與 `postorder(node.right)`，再依回傳結果計算 `(left_zig, right_zig)` 與更新全域 `ans`，精準映射 **`dfs_3.py`（Postorder）**。
   - [#1373 Maximum Sum BST in Binary Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1373.json#L21)：自底向上收取左右子樹 `(is_bst, min_val, max_val, sub_sum)` 四元組，於回溯階段驗證 BST 邊界並更新 `best`，精準映射 **`dfs_3.py`（Postorder）**。
   - [#1379 Find a Corresponding Node of a Binary Tree in a Clone of That Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1379.json#L18)：於遞迴左右子樹前先進行 `if orig is target: return clone` 物件位址比對，精準映射 **`dfs_2.py`（Preorder）**。
   - [#1382 Balance a Binary Search Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1382.json#L21)：利用 BST 中序遞增性質，於 `inorder(node.left)` 與 `inorder(node.right)` 之間執行 `vals.append(node.val)` 後分治重建平衡樹，精準映射 **`dfs_1.py`（Inorder）**。
   - 自 `#589` 至 `#1382` 共 **連續 `41/41`（`100%`）嚴格遵循 `dfs_1 = Inorder`、`dfs_2 = Preorder`、`dfs_3 = Postorder`**（全庫 `binary-tree/dfs` 共 `67` 題）。
3. **其餘 `13` 題非 `misc` 模板對齊核對**：
   - `12/13` 歸屬與變體精準（含 `#1371` 5-bit 奇偶前綴 `subarray-sum_1`、`#1376` 無環樹攜時 BFS `graph/bfs_1`、`#1377` 機率樹 BFS `graph/bfs_1`、`#1385` 下界距離檢驗 `bound_1`、`#1388`/`#1406` `dp/linear_1`、`#1391` 雙向連通格點 BFS `graph/bfs_1`、`#1397` KMP 自動機雙界限數位 DP `dp/digit_1`、`#1411` `aba`/`abc` 雙狀態滾動 `dp/state-machine_1`、`#1416` 倒序後綴切分 `dp/linear_2`、`#1420` 滾動 2D DP 搭前綴和 `dp/grid_1`、`#1425` 單調遞減索引佇列 `monotonic-queue/standard_1`）。
   - **延續微瑕（P2）**：[#1423 Maximum Points You Can Obtain from Cards](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1423.json#L18) 將中間留白之固定長度 `window_size = n - k` 視窗歸於 `sliding-window/variable_2`（與 `#438, #567, #1297, #1343` 一致，累計達 `5` 題，作為未來萃取 `sliding-window/fixed_1.py` 之強力依據）。

### 2.4 新增性質驗證器覆核（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）

本視窗於 `scripts/validate_solution.py` 依 `audit_1050.md` 前瞻建議全數補齊 `5` 支客製性質驗證器，逐一覆核如下：

1. **`clonedTreeTargetTest`（[L894-L916](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L894-L916)，用於 `#1379`）**：依據同一陣列建構兩棵獨立樹 `original_root` 與 `cloned_root`，依 `targetPath`（`"L"`/`"R"`）同步追蹤 `target_orig` 與 `target_clone`，並以 **`actual is not target_clone`** 嚴格驗證物件參照相等性（而非僅比對 `.val`），在 `[5, 5, 5, 5, 5]` 重複值樹亦能真實測出錯誤的數值比對實作，設計完備。（P2 微硬化：若未來測資誤設無效 `targetPath` 導致越過 `None`，補上 `None` 斷言防護將更安全。）
2. **`oddCountStringTest`（[L1567-L1574](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1567-L1574)，用於 `#1374`）**：嚴格檢查 `isinstance(actual, str)`、`len(actual) == _n`、全為小寫英文字母 `'a' <= ch <= 'z'`，以及 `Counter(actual).values()` 每一種出現字元頻率皆為奇數，無任何漏洞。
3. **`balancedBstOutput`（[L1575-L1597](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1575-L1597)，用於 `#1382`）**：透過 `_check_bst` 遞迴驗證所有節點 `abs(_lh - _rh) <= 1`（高度平衡）、中序走訪序列 `_vals == expected` 且嚴格遞增 `_vals[i] < _vals[i + 1]`（合法 BST），可正確放行任意等價旋轉平衡 BST。（P2 微硬化：若受測程式不慎構造含環樹將觸發 `RecursionError`，可參照 `tree_to_list` 補入造訪節點集合 `id` 判環防護。）
4. **`happyStringTest`（[L1598-L1610](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1598-L1610)，用於 `#1405`）**：檢查 `isinstance(actual, str)`、長度達最優長度 `len(expected)`、僅由 `("a", "b", "c")` 組成、不含 `"aaa"`/`"bbb"`/`"ccc"` 且三字母各自使用量不超過 `inp["a"], inp["b"], inp["c"]`，邏輯嚴密無死角。
5. **`reformatAlternatingTest`（[L1611-L1619](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1611-L1619)，用於 `#1417`）**：無解測資要求 `actual == ""`，有解測資驗證 `isinstance(actual, str)`、`Counter(actual) == Counter(inp["s"])` 且相鄰字元皆滿足 `actual[i].isdigit() != actual[i + 1].isdigit()`（在 LC #1417 全由小寫字母與數字組成之前提下精準確保字母與數字交錯），完全正確。
- **歷史安全網維持狀態**：`audit_1050.md` 追蹤之舊有待硬化項目（`fairCandySwapTest` #888、`constructPrePostTest` #889、`threeEqualPartsTest` #927、`linked_to_list` 成環斷言、`MountainArray.get()` 負索引防禦、`ns` `try ... finally` 清理等）本視窗未異動，延續於第 5 節追蹤。

---

## 3. `solutions/misc/` 審查與模板聚類盤點（`33` 題新解／全庫 `432` 題）

本視窗 `misc` 佔比為 **`33/50`（`66.0%`）**（全庫累計 `432/1,101 = 39.2%`），且 **`33/33` 全數嚴守 `[[new|...]]` 唯一標註規範（`0` 筆誤用 `[[mod|...]]`）**。逐題檢視全部 `33` 題分類如下：

1. **設計題 `Design`（`2` 題，全數帶 `self.` 前綴）**：
   - [#1381](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1381.json) *Design a Stack With Increment Operation*（`1286.0`, Medium）：延遲增量陣列 `self.inc` 搭配 `pop` 向下傳遞，全操作嚴格 `O(1)`。
   - [#1396](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1396.json) *Design Underground System*（`1464.5`, Medium）：`self.active` 進站表與 `self.route_stats` 有向路線統計表，全操作 `O(1)`。
2. **字串匹配 `KMP` 與解析／編碼（`5` 題）**：
   - [#1392](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1392.json) *Longest Happy Prefix*（`1876.1`, Hard）：KMP 前綴函數 `lps` 單趟求解 `s[:lps[-1]]`，`O(n)` / `O(n)`（詳第 4 節）。
   - [#1374](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1374.json) *Generate a String With Characters That Have Odd Counts*（`1164.0`, Easy）：奇偶長度構造 `"a" * n` vs `"a" * (n - 1) + "b"`（搭 `oddCountStringTest`）。
   - [#1408](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1408.json) *String Matching in an Array*（`1223.4`, Easy）：依長度升序後檢查是否為後續較長單字子字串（搭 `unordered`）。
   - [#1410](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1410.json) *HTML Entity Parser*（`1405.4`, Medium）：單指標 `startswith(entity, i)` 跳躍防二次解碼，`O(n)` / `O(n)`。
   - [#1417](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1417.json) *Reformat The String*（`1241.9`, Easy）：字母與數字分組較長者居首交錯拼接（搭 `reformatAlternatingTest`）。
3. **優先佇列 `Heap`／排序貪心與狀態機（`9` 題）**：
   - [#1383](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1383.json) *Maximum Performance of a Team*（`2091.4`, Hard）：效率降序＋大小 `k` 最小堆積維護最高速度總和，`O(n log n)` / `O(n)`（詳第 4 節）。
   - [#1405](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1405.json) *Longest Happy String*（`1820.6`, Medium）：負計數最大堆積避開三連字元貪心構造，`O(a + b + c)`（搭 `happyStringTest`）。
   - [#1402](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1402.json) *Reducing Dishes*（`1679.3`, Hard）：降序後綴前綴和貪心停機，`O(n log n)` / `O(1)`（詳第 4 節）。
   - [#1400](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1400.json) *Construct K Palindrome Strings*（`1530.5`, Medium）：奇數頻率字元數 `odd_count <= k <= len(s)` 充要判定。
   - [#1403](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1403.json) *Minimum Subsequence in Non-Increasing Order*（`1288.2`, Easy）：降序貪心累加至嚴格超過剩餘總和。
   - [#1414](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1414.json) *Find the Minimum Number of Fibonacci Numbers Whose Sum Is K*（`1465.7`, Medium）：Zeckendorf 費氏進位貪心減除，`O(log k)` / `O(1)`。
   - [#1418](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1418.json) *Display Table of Food Orders in a Restaurant*（`1485.1`, Medium）：雙層雜湊統計＋食物字典序／桌號數值排序。
   - [#1419](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1419.json) *Minimum Number of Frogs Croaking*（`1689.8`, Medium）：五階段狀態機計數與活躍峰值追蹤，`O(n)` / `O(1)`。
   - [#1424](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1424.json) *Diagonal Traverse II*（`1779.8`, Medium）：由下往上列掃描以 `r + c` 反對角線分桶，免排序達成 `O(N)` / `O(N)`。
4. **位元、數論、幾何與組合數學（`7` 題）**：
   - [#1386](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1386.json) *Cinema Seat Allocation*（`1636.7`, Medium）：僅以 10 位元遮罩紀錄有訂位列，其餘空列直接貢獻 `2` 組四連座，`O(m)` / `O(m)`。
   - [#1387](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1387.json) *Sort Integers by The Power Value*（`1506.9`, Medium）：`@lru_cache(None)` Collatz 記憶化步數排序。
   - [#1390](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1390.json) *Four Divisors*（`1478.4`, Medium）：`isqrt(num)` 成對試除並於 `div_count > 4` 提前剪枝。
   - [#1399](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1399.json) *Count Largest Group*（`1341.0`, Easy）：數位和 `[0..36]` 分桶計數（`O(n log n)` / `O(1)`）。
   - [#1401](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1401.json) *Circle and Rectangle Overlapping*（`1709.0`, Medium）：矩形內最近點鉗位 `max(x1, min(xCenter, x2))` 歐氏距離平方檢驗，`O(1)` / `O(1)`。
   - [#1404](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1404.json) *Number of Steps to Reduce a Number in Binary Representation to One*（`1396.6`, Medium）：由低位至高 `1` 維護進位 `carry` 單趟步數計算，`O(n)` / `O(1)`。
   - [#1415](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1415.json) *The k-th Lexicographical String of All Happy Strings of Length n*（`1575.6`, Medium）：按二元決策樹區塊大小 `2^(n-1)` 直接定位第 `k` 個快樂字串，`O(n)` / `O(n)`（免去展開全部 `3 * 2^(n-1)` 空間的回溯）。
5. **陣列、計數與模擬（`10` 題）**：
   - [#1370](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1370.json) *Increasing Decreasing String*（`1369.0`, Easy）：26 字母桶往復掃描構造。
   - [#1375](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1375.json) *Number of Times Binary String Is Prefix-Aligned*（`1438.9`, Medium）：維護迄今最大翻轉位置 `max_flip == step`、`O(n)` / `O(1)`。
   - [#1380](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1380.json) *Lucky Numbers in a Matrix*（`1207.8`, Easy）：`max(row_min) == min(col_max)` 極值等價判定，`O(m * n)` / `O(1)`（預設矩陣元素正數）。
   - [#1389](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1389.json) *Create Target Array in the Given Order*（`1208.0`, Easy）：`list.insert(pos, num)` 模擬（`n <= 100`）。
   - [#1394](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1394.json) *Find Lucky Integer in an Array*（`1118.1`, Easy）：`Counter` 找出最大 `num == count`。
   - [#1395](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1395.json) *Count Number of Teams*（`1343.6`, Medium）：枚舉中間支點 `j` 統計左右大小個數乘積和，`O(n^2)` / `O(1)`（`n <= 1000`）。
   - [#1409](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1409.json) *Queries on a Permutation With Key*（`1334.6`, Medium）：`list.index`＋`insert(0, pop(idx))` 模擬，`O(q * m)` / `O(m)`（`m <= 1000`）。
   - [#1413](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1413.json) *Minimum Value to Get Positive Step by Step Sum*（`1212.2`, Easy）：前綴最小值 `1 - min_prefix`，`O(n)` / `O(1)`。
   - [#1422](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1422.json) *Maximum Score After Splitting a String*（`1237.8`, Easy）：單趟動態維護左 `'0'` 與右 `'1'` 總和，`O(n)` / `O(1)`。
   - [#1431](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1431.json) *Kids With the Greatest Number of Candies*（`1176.5`, Easy）：比對 `count + extraCandies >= max_candies`。

### 3.1 聚類評估結論

- **本視窗 `33` 題 `misc` 歸屬全數合理（`0` 題誤置）**：逐題核對均無如上期 `#1346` 應歸回現有模板卻誤置 `misc` 之情事，且本視窗 `misc` 佔比跳升（`66.0%`）屬 `Biweekly 21–25`／`Weekly 179–186` 題組結構使然（偏重模擬、字串處理、貪心與獨立設計題）。
- **重點家族評估（KMP/Z-algorithm、Fenwick/BIT、Design、Bitmask、Greedy、Heap）**：
  - **KMP / Z-algorithm**：全庫 `1,101` 份解題中，僅本視窗 [#1392](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1392.json) 與非 `misc` 的 [#1397](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/1397.json) 實際實作 KMP `lps`（其餘帶 `String Matching` 標籤題如 `#28, #187, #214, #1044` 皆採 `rolling-hash` 或二分），樣本數僅 `2` 題，**暫無須為此新開 `string/kmp` 模板**。
  - **Fenwick / BIT**：模板庫已有 `dp/number-of-lis_2`（BIT，目前 `0` 次引用）與 `segment-tree/standard`（覆蓋 `#307, #315, #327, #1157`）；`misc` 中帶 `Binary Indexed Tree` 標籤的 `#406, #493, #1395, #1409` 實作上分別採排序貪心、分治歸併、`O(n^2)` 枚舉與模擬（`0` 題實際撰寫 BIT），故**亦無須為 `misc` 新建 `fenwick` 模板**。
  - **Design（`30` 題） / Greedy（`67` 題） / Bit Manipulation（`30` 題）**：`Design` 為客製化類別狀態設計（`#1381`, `#1396`）、`Greedy` 為題型專屬不變量推導（如 Zeckendorf、後綴累加）、`Bit Manipulation`（`#1386` 10-bit 座位遮罩、`#1404` 二進位進位模擬）各具獨立語意，皆適宜續留 `misc`。
  - **Heap（`25` 題）與 Fixed Sliding Window（`5` 題）**：`misc` 中帶 `Heap (Priority Queue)` 標籤已累積達 `25` 題（本視窗新增 `#1383`, `#1405` 與採對角分桶的 `#1424`），而 `sliding-window/variable_2` 下已累積 `5` 題固定長視窗（`#438, #567, #1297, #1343, #1423`），持續作為未來模板庫擴充 **`heap/top-k_1.py`** 與 **`sliding-window/fixed_1.py`** 的最優先候選。

---

## 4. 高難度題組深度審查（`Rating >= 2200`、`2000–2199` 與全數 Hard）

### 4.1 `Rating >= 2200` 梯隊全數深度檢驗（本視窗 `2` 題）

1. **[#1397 Find All Good Strings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/1397.json#L41-L90)（Rating `2666.7` 本視窗最高分, Hard, `dp/digit_1.py`, 39L, `D=0.205`）**：
   - **演算法與自動機正確性驗證**：將 KMP 前綴函數 `lps` 進一步升華為確定性有限自動機轉移表 `trans[state][c]`（`m × 26`）：對每個 `state in 0..m-1` 與字母 `c in 0..25`，若字元吻合 `evil[state]` 則推進至 `state + 1`，否則在 `state > 0` 時直接讀取已完成計算之更短真前綴狀態 `trans[lps[state - 1]][c]`（因 `lps[state - 1] < state` 嚴格成立，依拓撲順序計算無任何環依賴），使記憶化數位 DP `dfs(pos, matched, tight_low, tight_high)` 內層完全消除回退 `while` 迴圈而達成嚴格 `O(1)` 狀態轉移。
   - **邊界與模板對齊**：`if matched == m: return 0` 優先於 `if pos == n: return 1` 確保在最後一位恰湊齊 `evil` 時正確剪枝排除；當 `m > n` 時 `matched` 不可能達 `m`，可正確回傳範圍內所有字串數；雙界限 `(tight_low, tight_high)` 與 `dp/digit_1.py` 單界限 `tight` 結構高度對齊並簡明加註。
   - **獨立交叉驗證與複雜度**：`time: O(n * m * 26)`、`space: O(n * m)` 精確涵蓋記憶化狀態數 `4 * n * m` 與轉移表 `26 * m`。經另行撰寫「無預計算自動機之自底向上 KMP 數位 DP」及「小測資暴力窮舉」雙重交叉比對，全部 `7` 筆測資（含 `s1 == s2` 含/不含 `evil`、全界限 `"aaaaaaaa".."zzzzzzzz"`）`7/7` 完全一致，驗證耗時僅 `0.81 ms`。

2. **[#1388 Pizza With 3n Slices](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1388.json#L34-L56)（Rating `2409.8`, Hard, `dp/linear_1.py`, 14L, `D=0.286`）**：
   - **數學等價性與演算法評估**：問題等價於「在長度 `3n` 環上選取 `n` 個兩兩不相鄰元素使總和最大」，`summary` 並以「必要性＋鴿籠原理數學歸納法」完整給出雙向充分必要證明。程式將 `dp/linear_1.py` 的純量滾動 `prev2, prev1` 升維為長度 `need + 1` 之陣列（`j = 0` 置 `0`、`j >= 1` 置 `-10**9` 不可達哨兵；依題目限制 `n <= 167`, `slices[i] <= 1000`，合法總和恆正且遠大於 `-10^9`），拆環為 `slices[:-1]` 與 `slices[1:]` 求解。迴圈內 `curr[0]` 保持 `0`、`curr[j] = max(prev1[j], prev2[j - 1] + val)` 精確覆蓋 `n = 1`（`len(slices) == 3`）至一般情形。
   - **獨立交叉驗證與複雜度**：`time: O(n^2)`、`space: O(n)` 與實作完全一致（註：本題另存在雙向鏈結串列＋最大堆積「反悔貪婪」之 `O(n log n)` 理論最優解，惟在 `n <= 167` 下線性 DP 模板改寫極為簡潔直觀，實測 `7` 筆耗時 `< 1 ms`）。經另行撰寫 `O(n log n)` 雙向鏈結反悔堆積解法交叉驗證，全部 `7` 筆測資 `7/7` 完全一致。
   - **備註（字詞檢測說明）**：`summary` 中引用「打家劫舍 II」與本庫 `#198/#213/#337` `titleZh` 一致，經確認屬慣用譯名，非簡體洩漏。

### 4.2 `2000–2199` 準高難與其餘 `< 2000` Hard 題組深度檢驗（共 `11` 題：`5` 題 `2000–2199`＋`6` 題 `< 2000` Hard）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與風險深度評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#1420](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/1420.json) | Build Array Where You Can Find The Maximum Exactly K Comparisons（`2175.7`, Hard） | `dp/grid_1`（20L, `0.250`） | 提早剪枝 `k == 0 or k > m`；滾動 2D DP `dp[cost][val]` 同步維護二維前綴和 `pref`，將嚴格更新轉移壓縮至 `O(1)`，時間由 `O(n*m^2*k)` 降至 `O(n * m * k)`、空間 `O(m * k)`；`7` 筆含極限 `n=50, m=100, k=25`（耗時 `20.79 ms`）。 | **前綴和降維最優** |
| [#1383](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1383.json) | Maximum Performance of a Team（`2091.4`, Hard） | `misc`（16L, `0.312`） | 依效率降序排列固定下界 `eff`，最小堆積動態保留至多 `k` 個最高 `speed` 並同步維護 `speed_sum`；全程比較未取模乘積 `speed_sum * eff`，僅於回傳時 `% MOD` 防比較失真（`7` 筆含大數溢位取模 `999930007`）。`O(n log n)` / `O(n)`。 | **未取模比值嚴密** |
| [#1371](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/1371.json) | Find the Longest Substring Containing Vowels in Even Counts（`2040.5`, Medium） | `prefix-sum/subarray-sum_1`（14L, `0.286`） | 5 位元母音奇偶遮罩搭配 `first_seen = {0: -1}` 僅紀錄最早索引；至多 `32` 種狀態故空間嚴格 `O(1)`、時間 `O(n)`（`7` 筆含單母音/單子音/全偶串）。 | **空間時間雙最優** |
| [#1425](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/1425.json) | Constrained Subsequence Sum（`2032.5`, Hard） | `monotonic-queue/standard_1`（15L, `0.267`） | 單調遞減索引佇列 `dq` 維持視窗 `[i - k, i - 1]` 最大 `dp`，對負前綴取 `max(0, best_prev)` 重開子序列，回傳 `max(dp)` 保全負陣列非空限制；`O(n)` / `O(n)`（`7` 筆含單元素負數與大陣列）。 | **模板對位極佳** |
| [#1406](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1406.json) | Stone Game III（`2026.9`, Hard） | `dp/linear_1`（20L, `0.250`） | 由 `n - 1` 倒序滾動三狀態 `dp1, dp2, dp3` 求解零和淨勝分 `take - dp_{i+k}`，涵蓋負石子與單顆情節；`O(n)` / `O(1)`（`7` 筆含 `"Alice"`, `"Bob"`, `"Tie"`）。 | **零和轉移最優** |
| [#1416](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/1416.json) | Restore The Array（`1919.6`, Hard） | `dp/linear_2`（16L, `0.312`） | 倒序後綴切分 DP，遇 `'0'` 直接跳過禁用前導零，內層累加 `num > k` 即 `break` 鎖定每層至多 `log10(k) + 1` 步；`O(n * log k)` / `O(n)`（`7` 筆）。 | **剪枝與模數完備** |
| [#1373](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/1373.json) | Maximum Sum BST in Binary Tree（`1913.7`, Hard） | `binary-tree/dfs_3`（18L, `0.278`） | 後序回傳 `(is_bst, min, max, sum)`，空節點哨兵 `(True, inf, -inf, 0)`，`best = 0` 正確涵蓋全負數取空子樹（`7` 筆含相等子鍵 `[2,2,2]` 檢驗嚴格不等號 `<`）。`O(n)` / `O(h)`。 | **哨兵與等值檢驗嚴密** |
| [#1392](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1392.json) | Longest Happy Prefix（`1876.1`, Hard） | `misc`（12L, `0.250`） | KMP 前綴函數 `lps` 單趟計算最長真前後綴長度並切片 `s[:lps[-1]]`；避開滾動雜湊碰撞風險達確定性 `O(n)` / `O(n)`（`7` 筆含 `"a"` 與 `"aaaa"`）。 | **確定性線性最優** |
| [#1411](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/1411.json) | Number of Ways to Paint N × 3 Grid（`1844.6`, Hard） | `dp/state-machine_1`（8L, `0.250`） | 歸約為 `aba = 6, abc = 6` 雙純量狀態，係數 `(3, 2)`／`(2, 2)` 嚴密，`O(n)` / `O(1)`（`6` 筆含 `n = 1` 與 `n = 5000`）。（`O(log n)` 矩陣快速冪可選，`n <= 5000` 下線性已極佳） | **雙狀態轉移精鍊** |
| [#1377](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/1377.json) | Frog Position After T Seconds（`1823.9`, Hard） | `graph/bfs_1`（23L, `0.304`） | 無向樹 BFS 追蹤 `(node, step, prob)`；以 `len(graph[node]) - (1 if node != 1 else 0)` 精確計得未造訪子分支，抵達 `target` 時僅於 `step == t or unvisited == 0` 回傳 `prob`，否則必跳離回 `0.0`；`O(n)` / `O(n)`（`7` 筆）。 | **停駐與跳離判定完備** |
| [#1402](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1402.json) | Reducing Dishes（`1679.3`, Hard） | `misc`（12L, `0.250`） | 降序排列搭配累積和增量 `prefix_sum + val <= 0` 提早中止，就地排序 `O(n log n)` / `O(1)`（`6` 筆含全負數回 `0`）。 | **數學簡化最優** |

---

## 5. 分級行動建議（P0 / P1 / P2）與 `1100 -> 1150` 展望（`LC #1432–#1495`）

#### P0 — 本視窗零阻礙（Cleared for Vercel Deploy）；持續追蹤歷史安全網
- **確認本視窗（`#1370–#1431`）有 `0` 個 P0 阻礙**：全庫 `1,101/1,101` 於 `Python 3.9.6` 通過驗證、`npx tsc --noEmit --incremental false` 通過、`50/50` 零簡體洩漏、零幻影鍵、零裸屬性鍵、零密度超標、零 Python 3.10+ 語法、`binary-tree/dfs` 連續 `41/41` 零誤選。**Milestone 1,100 具備直接合併／部署至 Vercel 之完整品質條件。**
- **歷史延續 P0 安全網（未異動，待一併收斂）**：仍追蹤前期 `audit_1050.md` 所列 `fairCandySwapTest`（`#888`）、`constructPrePostTest`（`#889`）、`threeEqualPartsTest`（`#927`）、`linked_to_list` 成環斷言、`methodTreeOutputs`、`treeNodeLookupArgs` `None` 斷言與 `ns` `try ... finally` 清理。

#### P1 — 本視窗零新增 P1；延續歷史積壓清理與模板萃取
- **確認本視窗（`#1370–#1431`）有 `0` 個新增 P1 項目**：上期 `audit_1050.md` 針對 `#1311–#1368` 指出之 4 項新問題（密度超標、`misc` 誤用 `[[mod|...]]`、`self.` 裸屬性前綴與複雜度落差）於本視窗內全數未再發生。
- **歷史遺留 P1 待補項目（未異動，維持追蹤）**：
  1. **前期單題修補**：修減 `#1325` 標註行數（`41.7% -> <= 25%`）、修正 `#1316` 最壞 `O(n^3)` 時間複雜度標示（或改雙滾動雜湊達成 `O(n^2)`）、將 `#1346` 歸入 `hashmap/lookup_1` 並清理 `#1356, #1362` 內 `[[mod|...]]` 為 `[[new|...]]`。
  2. **歷史 `self.` 前綴與驗證腳本自動化防呆**：回溯補齊歷史 `49` 檔（`93` 鍵）裸屬性鍵之 `self.` 前綴；並建議在 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 增設自動檢核規則（「禁止 `misc` 使用 `[[mod|`」、「高亮密度 `> 35%` 警示」、「AST 識別字／含 `self.` 屬性一致性」與「`devPreview` 同步檢查」），從制度端杜絕復發。
  3. **驗證器硬化與高頻模板萃取**：補齊 `MountainArray.get()` 負索引防禦、`longestDupSubstringTest`..`alphabetBoardPathTest` 型別相容與 [L875](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L875) 輔助類別排除；優先萃取 **`heap/top-k_1.py`**（`misc` 堆積群聚達 `25` 題）、**`prefix-sum/diff-array_1.py`** 與 **`sliding-window/fixed_1.py`**（現已累積 `#438, #567, #1297, #1343, #1423` 共 `5` 題）。

#### P2 — 本視窗微調（`2` 項）、歷史收尾與 `LC #1432–#1495` 前瞻準備
1. **本視窗 `2` 項 P2 觀察**：
   - [#1423](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/1423.json#L18) 固定長視窗（`n - k`）暫歸 `variable_2`，待日後抽出 `sliding-window/fixed_1.py` 時可與 `#438, #567, #1297, #1343` 同步遷移。
   - [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L894-L916) 之 `clonedTreeTargetTest`（補入 `target_orig is None` 斷言防護）與 `balancedBstOutput`（[L1575-L1597](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1575-L1597) 補入節點造訪 `id` 判環防護）可做防禦性微硬化；另 [#1380](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/1380.json#L45) `max_row_min = 0` 在題目正整數限制外改為 `float("-inf")` 更具通用性。
   - 歷史 P2 延續追蹤：`#1358` 變體結構、`#1312` 區間 DP 方向、`#1356` `bit/tricks_2` 關聯、`#1234/#1293/#1301/#1202` 細節、`#855/#879` `titleZh` 簡體、`12` 筆 `entryPoint` 鍵序、`registry.json` `36` 個空 `devNote` 與 `Code Interview Cheetsheet.md` `11` 處 `TODO`。
2. **下視窗（`LC #1432–#1495`）前瞻規劃與預警**：依 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 檢視該區間（收錄 `51` 題競賽題，另有 `13` 題缺號 `#1435, #1440, #1445, #1454, #1459, #1468, #1469, #1474, #1479, #1484, #1485, #1490, #1495` 屬 Database／付費／未評分題），重點應對如下：
   - **`Rating >= 2200` 超高難度（`4` 題）**：
     - **`#1489 Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree`**（**`2571.6`**, Weekly Contest 194）：**可望首度實戰活化全庫目前唯一零引用之 `user` Pattern [`graph/mst`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/mst_1.py)（Kruskal `mst_1.py`）**！另因題目輸出為 `[critical, pseudo_critical]` 兩組無序邊索引陣列，建議預先規劃排序規範或雙組無序驗證支援。
     - **`#1467 Probability of a Two Boxes Having The Same Number of Distinct Balls`**（`2356.6`, Weekly Contest 191）：組合計數＋記憶化／回溯機率（浮點輸出，沿用 `math.isclose` 精度容差）。
     - **`#1434 Number of Ways to Wear Different Hats to Each Other`**（`2273.2`, Biweekly Contest 25）：按帽子迭代人之 `dp/bitmask_1` 狀態壓縮 DP（`10` 人遮罩 `1 << 10`）。
     - **`#1453 Maximum Number of Darts Inside of a Circular Dartboard`**（`2201.8`, Weekly Contest 189）：計算幾何（兩點定圓或極角掃描 `O(n^2 log n)`）。
   - **`2000–2199` 高難度（`6` 題）**：`#1478 Allocate Mailboxes`（`2190.2`）、`#1439 Find the Kth Smallest Sum of a Matrix With Sorted Rows`（`2134.0`，可望再次活化 `heap/k-way-merge` 或值域二分）、`#1444 Number of Ways of Cutting a Pizza`（`2126.7`，2D 前綴和＋DP）、`#1483 Kth Ancestor of a Tree Node`（`2115.1`，Binary Lifting 樹上倍增）、`#1494 Parallel Courses II`（`2081.8`，子集枚舉 `dp/bitmask`）、`#1473 Paint House III`（`2056.3`）。
   - **`Design` 類別設計與特殊驗證器提醒**：下區間預計包含 `#1472 Design Browser History`（`1453.8`）、`#1476 Subrectangle Queries`（`1326.4`）與 `#1483 TreeAncestor`（`2115.1`）等 `classCommands` 設計題，建檔時務必延續本視窗 `100%` `self.<attr>` 前綴紀律；另外 **`#1488 Avoid Flood in The City`**（`1973.7`）存在多個晴天可選抽水湖泊之多重合法解，建議提前於 `validate_solution.py` 實作 `avoidFloodTest` 模擬驗證器（比對每日湖泊蓄水狀態，而非單一死板輸出）。
