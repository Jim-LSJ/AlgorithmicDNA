# AlgorithmicDNA 600 題里程碑品質審查報告（LC #1–#788，聚焦 #726–#788）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `600` 題、共 `601` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 789`；`skipped` 累計 `188` 題，其中 `#726–#788` 新增 `13` 題 `paid_only` 跳題：`#727, #734, #737, #742, #750, #751, #755, #758, #759, #760, #772, #774, #776`、`0` 題 Database/Shell；全庫累計 `138` 題 `paid_only`、`46` 題 `Database`、`4` 題 `Shell`；`failed = {}`）。
- **本視窗統計（LC `#726–#788`）**：共 `50` 題新解（`30` 題非 `misc`、`20` 題 `misc`；難度分布為 `10` 題 Easy、`23` 題 Medium、`17` 題 Hard）；累計 `409` 筆測資（平均每題 `8.18` 筆，範圍 `5–10` 筆）。自 `#746` 起正式進入 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 收錄區間，本視窗包含 **`34` 題有競賽評分題目**（評分範圍 `1164.8–2863.1`、平均 `1768.3`），其中含 **`6` 題 `Rating >= 2200` 高難度題目**（最高為 `#770 Basic Calculator IV` 之 `2863.1`）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。本視窗由 **`#787` 正式活化 `graph/bellman-ford`**，使全庫零引用 Pattern 降至僅剩 **`1` 個（`graph/mst`）**、零引用 Variant 降至 **`8` 支**；全部 `24/24` 個 `auto_added` Pattern 與 `40/40` 支 `auto_added` Variant 維持 **100% 實戰引用率**（依使用者偏好，所有 `origin: "auto_added"` 維持現狀，本報告不建議批次轉正）。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`601/601` 全數 `[PASS]`**（全庫驗證總耗時 `4389.59 ms`，歷史最慢仍為 `#479` `2720.85 ms`、`#488` `912.07 ms`、`#629` `101.25 ms`；本視窗最慢僅 `#752` `55.97 ms`，其餘 49 題皆 `< 3 ms`）；`npx tsc --noEmit` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題與實庫 `600` 題 / `601` 筆完全一致；本次審查嚴格維持對程式碼與資料檔案之唯讀限制，僅寫入本報告 [audit_600.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_600.md)。

> [!NOTE]
> **`audit_550.md` 追蹤落地總結**：
> - **本視窗已兌現項目**：
>   1. **P0 兩項性質判定器如期落地**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已實作 `deBruijnTest`（[L998–L1008](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L998-L1008)）與 `reorganizeStringTest`（[L1009–L1019](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1009-L1019)），`#753` 與 `#767` 全數通過驗證。
>   2. **`#746+` Contest Rating 與模板強化完美執行**：`#746–#788` 共 `34` 題之 `rating` 與 `contest` 100% 吻合 Zerotrac；`#787` 活化 `graph/bellman-ford`、`#743/#778` 強化 `graph/dijkstra`、`#753` 強化 `graph/hierholzer`、`#731/#732` 強化 `interval/max-overlap`、`#757` 強化 `interval/max-non-overlapping`；`#783` 精準對齊 `dfs_1.py`。
>   3. **紅字標註過密問題顯著改善**：非 `misc` 平均標註密度由 `#668–#725` 的 `0.422`（`8.77` 筆/題）大幅收斂至 **`0.314`（`5.37` 筆/題）**，密度 `> 0.40` 比例由 `61.3%` 銳減至 **`16.7%`（`5/30`）**，創自 `#225–#315` 以來最佳紀律。
> - **仍待處理之歷史待辦（延續自 `audit_500.md` / `audit_550.md`）**：
>   1. **驗證器安全網修補**：`randomBlacklistTest`/`weightedPickTest`/`rectPointTest` 固定容差地板與 `isinstance`、無統計檢定之 `randomFlipTest`、`rand10Test` 容差與型別檢查、`linked_to_list` 靜默斷環、[L786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L786) 排除清單缺新建類別、`isBadVersion`/`guess`/`rand7` 缺 `try ... finally` 清理，以及 `devPreview` 同步／`titleZh` 驗證尚未納入 `validate_solution.py`。
>   2. **歷史錯選與萃取待辦**：`#718` `variableMapping` 殘留 `s1`/`s2`、 `#508/#543/#559/#563` → `dfs_3.py`、`#572` → `dfs_2.py`、`#457` → `slow-fast_2.py`、`#377` → `knapsack_3.py`、`#647` `summary` 錯引、`#650` → `math/prime-gcd_1.py`、`242.json` `O(|Σ|)` 拆欄、`76.json` 括號截斷、`#684/#685`（及本視窗 `#765`）無按秩合併之 DSU 複雜度記載、`dp/grid_2.py`（現已有 `#576, #688, #741` 三題共構）、`sorting/bucket-sort_1.py`、`heap/top-k`、`design/ring-buffer_1.py`、`registry.json` `36` 個空 `devNote` 與 `Code Interview Cheetsheet.md` `11` 處 `TODO`。

---

## 1. `#726–#788` 品質稽核、評分校準與模板對齊

### 1.1 全庫衛生與 `#726–#788` 靜態檢驗結果

透過唯讀靜態掃描腳本檢驗全庫 `601` 份解題 JSON 與 `#726–#788` 區間，結果如下：

| 稽核項目 | 全庫 (`601`) | `#726–#788` (`50`) | 實測明細與定位 |
| :--- | :---: | :---: | :--- |
| `validate_solution.py --all` | **601/601 `[PASS]`** | **50/50 `[PASS]`** | 全庫總耗時 `4389.59 ms`；`#726–#788` 僅 `#752` (`55.97 ms`) 超過 `5 ms` |
| `[[core\|` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| 程式碼片段內含 `\|` 拆欄 | **`1` 檔** | **`0` 筆** | 本視窗零違規；全庫僅歷史題 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L38) 殘留 `O(\|Σ\|)` |
| 標註第 3/4 欄中英分離 | **601/601 合規** | **50/50 合規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字 |
| 註解括號截斷 | **`1` 檔** | **`0` 筆** | 本視窗零截斷；僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 殘留 `s[right` / `s[left` |
| `variableMapping` 語法與 AST 對齊 | `600/601` | **50/50 全合規** | 全部鍵名符合 `VAR_KEY_RE`、含繁中說明且皆實存於程式碼 AST；僅歷史題 [718.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/718.json#L21-L24) 殘留 `s1`/`s2` |
| `devPreview` 與 `annotatedCode` 同步 | **601/601 同步** | **50/50 同步** | 與 `generate_index.py` `build_dev_preview` 逐行完全一致 |
| `rating` / `"contest"` / `titleZh` | **全合規** | **50/50 全合規** | `#726–#745` (`16` 題) 皆 `rating: null` 且省略 `"contest"`；`#746–#788` (`34` 題) 100% 對齊 Zerotrac；`titleZh` 全數繁中化 |
| 前端分類、圖資與 `tsc` | `23` 分類對齊 | — | [categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L7-L85) 與 `public/patterns/` 齊全，`npx tsc --noEmit` 退出碼 `0` |

### 1.2 Zerotrac `rating` 與 `contest` 資料校準（`#746–#788`）

逐題比對 [data/leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與 `#726–#788` 共 `50` 份解題 JSON：
- **`#726–#745`（`16` 題）**：`16/16` 皆正確設為 `"rating": null` 並省略 `"contest"` 鍵，無殘留空字串或錯誤寫入。
- **`#746–#788`（`34` 題）**：`34/34` 之 `rating`（四捨五入至小數點後一位）與 `contest`（`Weekly Contest 63` 至 `Weekly Contest 73`）與 `leetcode_ratings.json` **100% 完全吻合**，無任何漏填、精度誤差或空白 `contest`；且 `titleZh` 皆已從 Zerotrac 的簡體中文妥善在地化為繁體中文（如 `#749` 隔離病毒、`#753` 破解保險箱、`#783` 二元搜尋樹節點最小距離）。
- **評分分布概況（`34` 題有分題）**：`Easy` `6` 題（`1164.8–1383.4`）、`Medium` `17` 題（`1341.5–2168.8`）、`Hard` `11` 題（`1787.6–2863.1`），其中 `< 1600` 共 `14` 題、`1600–1999` 共 `12` 題、`2000–2199` 共 `2` 題（`#778` `2096.6`、`#786` `2168.8`）、**`>= 2200` 共 `6` 題**（`#749, #753, #757, #761, #770, #782`）。

### 1.3 模板對齊、活化強化成果與標註紀律（`30` 題非 `misc`）

1. **零引用破冰與弱勢模板強化全數達標**：
   - **`graph/bellman-ford` 正式活化（`0 -> 1`）**：[#787 Cheapest Flights Within K Stops](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bellman-ford/787.json#L45-L55) 精準套用 [bellman-ford_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/bellman-ford_1.py)，將鬆弛輪數改為 `k + 1` 並補上關鍵快照 `prev_dist = dist[:]` 防止同輪連鎖鬆弛（且有 `TC#5` 專屬鎖定該不變量）。
   - **`graph/dijkstra` 雙重強化（`1 -> 3`）**：[#743 Network Delay Time](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/743.json)（1-indexed 有向圖，`D=0.20`）與 [#778 Swim in Rising Water](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/778.json)（2D Minimax 瓶頸鬆弛，`D=0.17`）完美承接 [dijkstra_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/dijkstra_1.py) 骨架與變數名（`min_dist`, `heap`, `prev_dist`）。
   - **`graph/hierholzer` 強化（`1 -> 2`）**：[#753 Cracking the Safe](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/hierholzer/753.json) 將 De Bruijn 圖延遲初始化為 `defaultdict(lambda: [str(d) ...])`，沿用 [hierholzer_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/hierholzer_1.py) 迭代堆疊與 `reverse_order` 逆序組裝（`D=0.32`）。
   - **`interval/max-overlap` 強化（`1 -> 3`）**：[#731 My Calendar II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-overlap/731.json) 與 [#732 My Calendar III](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-overlap/732.json) 一舉將該家族從單題（`#218`）擴至 `3` 題；兩者皆直接沿用 [max-overlap_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/interval/max-overlap_1.py) 的 `events`、`count`、`max_count` 與掃描線差分語意，`#731` 亦正確執行三重預約回滾與零值鍵清理。
   - **`interval/max-non-overlapping` 強化（`3 -> 4`）**：[#757 Set Intersection Size At Least Two](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-non-overlapping/757.json) 以 `(x[1], -x[0])` 排序擴展 [max-non-overlapping_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/interval/max-non-overlapping_1.py) 至「每區間至少 2 點」穿刺變形（`D=0.31`）。
2. **`binary-tree/dfs` 紀律維持 100%（`#783`）**：
   - 本視窗唯一 `binary-tree/dfs` 題 [#783 Minimum Distance Between BST Nodes](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/783.json#L43-L53) 指派至 `patterns/binary-tree/dfs_1.py`（Inorder），函式名為 `inorder(node)` 並於 `inorder(node.left)` 與 `inorder(node.right)` 之間計算 `node.val - prev` 與更新 `prev = node.val`，完全合規（自 `#582` 以來已連續 **`13/13`** 零誤選）。
3. **紅字標註密度全面優化與少數微瑕**：
   - 非 `misc` 平均標註密度由上期 `0.422` 大幅降至 **`0.314`**（中位數約 `0.31`），僅 `5/30` 超過 `0.40`：其中 `4` 題（`#746` `3/7=0.43`、`#735` `6/14=0.43`、`#762` `5/12=0.42`、`#783` `7/17=0.41`）純因程式碼極短使密度略高於 `0.40`；全視窗僅 [#740 Delete and Earn](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/740.json#L36-L38)（`6/10 = 0.60`）在桶計數三行連續各貼一筆 `[[new|`，可合併為區段首行標註。
   - 另 `misc` 早期兩題 [#728](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/728.json#L34-L45)（`12/14=0.86`）與 [#738](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/738.json#L32-L40)（`8/11=0.73`）有逐行貼 `[[new|` 現象，後續 `#747–#788` 已明顯改善（如 `#770` 64 行僅 8 筆 `0.12`）。
   - **複雜度記載微瑕（`#765`）**：[#765 Couples Holding Hands](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/765.json#L32) 採用僅具路徑壓縮、無按秩／大小合併的 [union-find_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_1.py)，與 `#684/#685` 同理，最壞攤還時間應為 `O(n log n)` 而非 `O(n * alpha(n))`（建議併入 `union-find_1/2` 補 `rank`/`size` 優化或文件修正）。

### 1.4 跨里程碑量化趨勢（LC #1–#788）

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
| **LC #726–#788** | **`50`** | **`30`** | **`20` (`40.0%`)** | **`0.314`** | **`5.37`** | **`0`** | **`5` (`16.7%`)** |
| **全庫合計** | **`601`** | **`379`** | **`222` (`36.9%`)** | **`0.354`** | **`5.82`** | **`43`** | **`152` (`40.1%`)** |

---

## 2. 高難度題組深度審查（Rating >= 2200 首發梯隊 + 非評分 Hard 區間）

### 2.1 Rating >= 2200 首發高難度梯隊（`6` 題全深度檢驗）

本視窗誕生全庫首批具官方競賽評分且 `Rating >= 2200` 的 `6` 題代表作（合計 `51` 筆測資），經逐行檢驗演算法最優性、數學不變量與極端邊界，**`6/6` 邏輯嚴密正確、皆為漸近最優或工程最潔淨解法**：

1. **[#749 Contain Virus](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/749.json)（Rating `2277.0`, `graph/dfs_3.py`, 41L, `D=0.20`）**：
   - **不變量與正確性**：正確區分「區域威脅程度（`frontiers` 去重集合大小 `len(frontiers[i])`）」與「實際建牆數（`walls_needed` 累加每條 `1 <-> 0` 共享邊）」，能正確處理同一 `0` 格鄰接多格病毒（如 `TC#1` 四面圍繞需建 4 道牆、`TC#6` 需建 3 道牆僅威脅 1 格）以及不同區域威脅同一個 `0` 格的情境；當網格全 `0`（`not regions`）或已無可擴散邊界（`not frontiers[target_idx]`）皆能安全 `break` 並將隔離區標為 `-1`。
   - **複雜度與測資**：記載 `time: O(m * n * (m + n))`, `space: O(m * n)`；`7` 筆測資涵蓋雙區對抗（`10`）、包夾（`4`）、三區交錯（`13`）、全 `0`、全 `1`、單病毒擴散與單洞 3 牆。*(分析備註：`O(m * n * (m + n))` 為常見工程估計，若依 LeetCode 官方緊緻上界則為 `O((m * n)^(4/3))`，實測 `m, n <= 50` 僅 `< 0.5 ms`。)*
2. **[#753 Cracking the Safe](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/hierholzer/753.json)（Rating `2273.8`, `graph/hierholzer_1.py`, 19L, `D=0.32`）**：
   - **最優性與邊界防禦**：以 De Bruijn 圖每個 `(n - 1)`-長度前綴為節點、出度／入度皆等於 `k` 保證存在歐拉迴路，並特別處理 `if n == 1:`（[L46–L47](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/hierholzer/753.json#L46-L47)）避免空字串節點 `""[1:] + digit` 長度錯位；採用迭代堆疊版 Hierholzer 避開 `k^n = 4096` 時潛在遞迴深度溢位。
   - **複雜度與測資**：時間與空間 `O(n * k^n)` 精確最優；`10` 筆 `deBruijnTest` 涵蓋 `(1,1)`, `(1,2)`, `(1,5)`, `(2,2)`, `(3,2)`, `(2,3)`, `(4,2)`, `(2,10)`, `(3,4)` 至滿載極限 `(4,8)`（`8^4 = 4096`），全套驗證僅耗時 `2.82 ms`。
3. **[#757 Set Intersection Size At Least Two](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-non-overlapping/757.json)（Rating `2378.6`, `interval/max-non-overlapping_1.py`, 13L, `D=0.31`）**：
   - **核心貪心證明**：排序鍵 `key=lambda x: (x[1], -x[0])` 確保相同右端點時較窄區間優先處理，徹底杜絕「先寬後窄導致重複選取 `end` 使 `p1 == p2` 破壞交集至少 2 個相異整數」的經典陷阱；`p1, p2 = -1, -1` 在題目保證 `0 <= start < end` 下亦能安全處理 `[0, 1]` 邊界（`TC#6`）。
   - **複雜度與測資**：時間 `O(N log N)`、空間 `O(N)`（Timsort）最優；`9` 筆測資覆蓋共有右端點（`TC#3: [[1,3],[2,3],[1,2]]`）、邊界相接（`TC#2`, `TC#5`）、`[0, 1]` 與深層包覆（`TC#8`）。
4. **[#761 Special Binary String](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/761.json)（Rating `2292.1`, `misc`, 13L）**：
   - **前綴無歧義不變量**：每個不可再拆分的頂層特殊區塊皆以 `'1'` 開頭、`'0'` 結尾，且僅於最末位首次使 `balance == 0`，故**任意兩個頂層區塊互不為真前綴**；因此直接執行 `parts.sort(reverse=True)` 即完全等價於最大字典序拼接（相鄰交換可產生任意排列）。
   - **複雜度與測資**：最壞巢狀 `O(N^2)` 時間與空間精確；`8` 筆測資涵蓋 `"10"`, `"11011000"`, 交替與非等長區塊排序（`TC#4: "1101001100"` 檢驗 `"110100"` 與 `"1100"` 之比較）。
5. **[#770 Basic Calculator IV](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/770.json)（Rating `2863.1` 全庫最高分, `misc`, 64L）**：
   - **代數正確性**：三層遞迴下降解析器（`parse_expr` `+`/`-` → `parse_term` `*` → `parse_factor` `()`/常數/變數）正確維持左結合與優先權；多項式以標準化有序變數元組 `tuple(sorted(k1 + k2))` 為鍵的 `Counter` 表示，`poly_add`/`poly_mul` 在係數為 `0` 時立即刪除鍵值；最終依 `(-len(item[0]), item[0])` 排序完全符合題目「先比自由變數總次數、再按變數列表字典序」規範（比較 tuple 元素優於比較 `'*'` 拼接字串）。
   - **複雜度與測資微註**：時間與空間最壞指數級 `O(2^N)` 精確；`9` 筆測資含 22 項四次多項式展開（`TC#7`）、零消去 `a - a` / `7 - 7` / `0 * x` 與負常數 `-64`。*（微註：程式碼已能正確處理負數與 `0` 值變數綁定，惟現有 `9` 筆測資尚未包含 `evalints` 為負數或 `0` 的測試案例，可於 P2 補入如 `evalvars=["e"], evalints=[0]` 與 `[-3]`。）*
6. **[#782 Transform to Chessboard](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/782.json)（Rating `2429.7`, `misc`, 26L）**：
   - **代數充分必要性**：正確驗證全體 `2x2` 矩形四角異或 `board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c] == 0` 與首列／首欄 `1` 計數平衡 `n // 2 <= sum <= (n + 1) // 2`；於計算錯位數 `row_mis`、`col_mis` 時，奇數 `n` 正確利用奇偶校驗（`if mis % 2: mis = n - mis`）對應唯一可達之交替目標，偶數 `n` 取 `min(mis, n - mis)`，最後以 `(row_mis + col_mis) // 2` 得出最少交換次數。
   - **複雜度與測資**：時間 `O(n^2)`、空間 `O(1)` 雙雙最優；`9` 筆測資涵蓋 `n = 2, 3, 4`、已合法盤面（`0`）、兩類奇數邊長與三類非法結構（`-1`）。

### 2.2 非評分區間 `#726–#745` 全部 `6` 題 Hard 深度檢驗

| 題號 | 題目 | 歸屬（行數／密度） | 最優性、正確性、複雜度與邊界分析 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#726](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/726.json) | Number of Atoms | `stack/matching_1`（36L, `0.17`） | 以 `stack = [defaultdict(int)]` 追蹤作用域，遇 `(` 開新字典、遇 `)` 彈出乘上尾隨倍數 `mult` 合併回外層；最壞深層巢狀合併 `O(n^2)`、空間 `O(n)`。`8` 筆測資含多層巢狀 `((H2O)2(Mg(OH)2)3)2`、雙字元元素 `Be32`/`NaCl` 與單原子 `O`。 | **模板高度貼合、零瑕疵** |
| [#730](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/730.json) | Count Different Palindromic Subsequences | `palindrome/standard_3`（29L, `0.21`） | 2D 區間 DP 搭配 `next_pos`/`prev_pos` 在 `O(1)` 判別內部重複字元數（`0`/`1`/`>=2` 三分支），Python 負數取模安全包裹；`9` 筆測資含 100 字元極限例（`104860361`, `999989733`）、全同 `"aaaa"` 與單字元 `"a"`。時間與空間 `O(N^2)` 最優。 | **狀態去重嚴密、低密度典範** |
| [#732](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-overlap/732.json) | My Calendar III | `interval/max-overlap_1`（12L, `0.33`） | 邊界差分字典 `self.events` 累計半開區間 `+1/-1` 並排序掃描取 `max_count`，自然處理端點相接與 `10^9` 大座標；`5` 筆測資含四重重疊、相接與極端座標。單次 `book` `O(n log n)`、總計 `O(n^2 log n)`（`n <= 400` 極速通過）。 | **極簡貼合掃描線模板** |
| [#736](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/736.json) | Parse Lisp Expression | `misc`（46L） | 全域游標 `pos` 遞迴下降解析器，於 `let` 以 `local_scope = scope.copy()` 實現不污染外層的詞法遮蔽與同層順序綁定，並以 `not expression[pos].islower()` 準確區分最終回傳運算式與變數名（題目保證變數皆小寫開頭）；`8` 筆測資覆蓋遮蔽、重綁定、負數與裸整數 `-42`。時間與空間 `O(N^2)` 正確。 | **作用域與語法邊界嚴謹** |
| [#741](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/741.json) | Cherry Pickup | `dp/grid_1`（30L, `0.23`） | 雙人同步總步數 `k = r1 + c1 = r2 + c2` 滾動 2D DP（`-1` 哨兵標記不可達與荊棘），重合時僅計一次櫻桃；`n = 1` 與起點 `-1` 皆由 `max(0, dp[n-1][n-1])` 安全收斂；`8` 筆測資覆蓋 `1x1`、`2x2` 全阻斷與 `7x7` 十字路線。時間 `O(n^3)`、空間 `O(n^2)` 最優。*(註：與 `#576, #688` 同屬 k-step 滾動模式，見第 3 節。)* | **邏輯無懈可擊、滾動最優** |
| [#745](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/trie/standard/745.json) | Prefix and Suffix Search | `trie/standard_1`（28L, `0.39`） | 於 `TrieNode` 以 `weight` 取代 `is_end`，將每個單字的所有 `word[i:] + "#" + word` 依遞增索引插入使較大索引自然覆寫；查詢合併為 `_find_node(suff + "#" + pref)`。`5` 筆測資覆蓋重複單字索引覆寫、多重前綴/後綴與無匹配 `-1`。建表 `O(N * L^2)`、查詢 `O(L)`。 | **經典 `suff#pref` 最優解** |

### 2.3 其餘 `5` 題評分 Hard（`Rating < 2200`）快速核驗

- **[#765 Couples Holding Hands](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/765.json)**（`1999.1`, `graph/union-find_1`）：`n - len(unique_root)` 正確（`8` 筆測資）；僅 `union-find_1` 無按秩合併使實際漸近時間為 `O(n log n)` 而非 `O(n * alpha(n))`。
- **[#768 Max Chunks To Make Sorted II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/768.json)**（`1787.6`, `monotonic-stack/standard_1`）：單調非遞減堆疊保留 `chunk_max` 合併分塊，`O(n)` 時間空間最優（`8` 筆測資涵蓋全等與倒序）。
- **[#773 Sliding Puzzle](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/773.json)**（`1815.1`, `graph/bfs_1`）：6 字元序列化狀態逐層 BFS 搭配預建鄰居表 `neighbors`，`8` 筆測資涵蓋 `0` 步、`21` 步最長解與奇偶不可達 `-1`（`1.53 ms`）。
- **[#778 Swim in Rising Water](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/778.json)**（`2096.6`, `graph/dijkstra_1`）：Minimax Dijkstra 搭配終點彈出早停，`O(n^2 log n)` 最優（`8` 筆測資涵蓋 `1x1` 與螺旋路徑）。
- **[#780 Reaching Points](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/780.json)**（`1897.3`, `misc`）：逆推取餘（`tx %= ty` / `ty %= tx`）搭配單軸整除驗證，`O(log(max(tx, ty)))` 最優，`10` 筆測資覆蓋 `10^9` 與 `tx == ty` 死路。

---

## 3. `solutions/misc/` 審查、零引用盤點與 `auto_added` 覆蓋率

### 3.1 `#726–#788` 共 `20` 題 `misc` 歸類逐題審查（發現 `1` 題可對齊既有模板）

本視窗 `misc` 佔比為 `40.0%`（`20/50`，全庫累計 `222/601 = 36.9%`）。經逐題比對現有 `61` 個 Pattern 與演算法漸近最優性，**`19/20` 歸類合理（含多題刻意保留較優複雜度而不強套模板），僅 `#788 Rotated Digits` 明確應收編至既有 `dp/digit_1.py`**：

| 題號 | 題目（難度 / Rating） | 實庫解法核心（行數） | 歸類結論與原因 |
| :---: | :--- | :--- | :--- |
| [#728](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/728.json) | Self Dividing Numbers（Easy） | 區間枚舉 + `divmod(x, 10)` 檢查（14L） | 維持 `misc`（專屬數位整除模擬） |
| [#729](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/729.json) | My Calendar I（Medium） | `self.booked` 有序列表 + `bisect_right` `O(n)/op`（12L） | 維持 `misc`（線上互斥區間檢查，優於 `max-overlap_1` 之 `O(n log n)/op`） |
| [#736](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/736.json) | Parse Lisp Expression（Hard） | 詞法作用域複製 + 遞迴下降解析（46L） | 維持 `misc`（語法解析器，非簡單 `stack/matching`） |
| [#738](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/738.json) | Monotone Increasing Digits（Medium） | 由右至左借位減 1 與 `mark` 填 `'9'`（11L） | 維持 `misc`（線性數位貪心 `O(log n)`） |
| [#747](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/747.json) | Largest Number At Least Twice...（Easy / `1188.6`） | 單趟維護 `first_max` 與 `second_max` `O(n)`/`O(1)`（12L） | 維持 `misc`（單趟極值比較） |
| [#748](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/748.json) | Shortest Completing Word（Easy / `1372.7`） | `Counter` 字母頻率比對 + 長度剪枝（12L） | 維持 `misc`（字元頻率統計） |
| [#754](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/754.json) | Reach a Number（Medium / `1880.3`） | `math.isqrt(2 * target)` + 偶數差調整 `O(1)`（10L） | 維持 `misc`（數論奇偶對稱性 `O(1)` 解） |
| [#756](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/756.json) | Pyramid Transition Matrix（Medium / `1990.3`） | `@lru_cache(None)` + `product(*options)`（17L） | 維持 `misc`（層級字串狀態記憶化搜尋） |
| [#761](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/761.json) | Special Binary String（Hard / `2292.1`） | 平衡計數切分頂層區塊 + 遞迴降冪排序（13L） | 維持 `misc`（括號森林正規化分治） |
| [#763](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/763.json) | Partition Labels（Medium / `1443.1`） | 單趟 `last[ch]` 最遠邊界貪心 `O(n)`/`O(1)`（11L） | 維持 `misc`（優於 `interval/merge_1` 的 `O(n log n)`） |
| [#766](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/766.json) | Toeplitz Matrix（Easy / `1249.4`） | 逐格檢查 `matrix[r][c] != matrix[r-1][c-1]`（8L） | 維持 `misc`（基礎矩陣對角性質驗證） |
| [#767](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/767.json) | Reorganize String（Medium / `1681.3`） | 鴿籠剪枝 + 最大堆與 `prev_freq` 冷卻槽（18L） | 維持 `misc`（冷卻貪心堆積，非 Top-K） |
| [#769](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/769.json) | Max Chunks To Make Sorted（Medium / `1566.3`） | 前綴最大值 `max_val == i` `O(n)`/`O(1)`（9L） | 維持 `misc`（優於 `monotonic-stack_1` 的 `O(n)` 空間） |
| [#770](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/770.json) | Basic Calculator IV（Hard / `2863.1`） | 遞迴下降 + 多變數多項式 `Counter` 代數（64L） | 維持 `misc`（專屬符號多項式解析器） |
| [#771](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/771.json) | Jewels and Stones（Easy / `1164.8`） | `set(jewels)` 成員查詢計數（8L） | 維持 `misc`（基礎集合查找） |
| [#775](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/775.json) | Global and Local Inversions（Medium / `1516.8`） | `abs(num - i) > 1` 充要條件驗證 `O(n)`/`O(1)`（6L） | 維持 `misc`（專屬排列數學性質） |
| [#780](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/780.json) | Reaching Points（Hard / `1897.3`） | 逆推取餘 `tx %= ty` + 軸對齊整除（12L） | 維持 `misc`（雖似歐幾里得輾轉，終止與軸餘條件不同於 `prime-gcd_2`） |
| [#781](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/781.json) | Rabbits in Forest（Medium / `1453.2`） | `Counter` + 向上取整群組 `(cnt + g - 1) // g`（10L） | 維持 `misc`（專屬計數分組貪心） |
| [#782](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/782.json) | Transform to Chessboard（Hard / `2429.7`） | 2×2 XOR 不變量 + 行列錯位奇偶化簡（26L） | 維持 `misc`（棋盤代數不變量） |
| **[#788](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/788.json)** | **Rotated Digits（Medium / `1396.8`）** | **`dp = [0] * (n + 1)` 逐數轉移 `O(n)`/`O(n)`（17L）** | **應改歸入既有 [`patterns/dp/digit_1.py`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/digit_1.py)（見下）** |

- **關於 `#788` 誤入 `misc` 之關鍵發現（P1）**：
  - [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1052) 中 `dp/digit` 的 `devNote` 已明確指名：**`"canonical top-down memoized Digit DP reusable for LC #357, #600, #788, #902, #1012, #2376."`**。
  - 現有 [788.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/788.json#L34-L49) 採 `O(n)` 時間與 `O(n)` 空間的逐整數陣列 DP；若改用既有 `patterns/dp/digit_1.py`（`dfs(pos, has_diff, tight)` 僅走 `{0, 1, 8, 2, 5, 6, 9}` 7 個合法數字），不僅能讓 `dp/digit` 從 `2` 題擴充至 `3` 題、完整對齊 `#233` 與 `#600` 的範式，**更可將時間與空間複雜度由 `O(n)` 指數級加速為 `O(log n)`**。
- **延續模板萃取動能（`dp/grid_2.py` 證據再強化）**：
  - 本視窗新增的 [#741 Cherry Pickup](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/741.json#L43-L68) 與先前 `#576`、`#688` 同樣採「`dp` 單點初始化 → 步數外迴圈 → `next_dp` 滾動表 → `dp = next_dp`」骨架（而非 `grid_1.py` 之靜態全表）。`dp/grid` 現已累積 `12` 題，萃取 `patterns/dp/grid_2.py`（k-step 滾動 2D 網格 DP）可同時覆蓋 `#576, #688, #741`（及後續 `#935`）。

### 3.2 零引用 Pattern／Variant 盤點與 `auto_added` 覆蓋率

受惠於 `#787` 正式活化 `graph/bellman-ford_1.py`，全庫零引用資源再度收斂：

1. **零引用 Pattern（僅剩 `1` 個，原始 `user` 預備模板）**：
   - **`graph/mst`**（包含 `mst_1.py` Kruskal 與 `mst_2.py` Prim）— 因免費題庫中純 MST 題主要出現在後期（如 `#1584 Min Cost to Connect All Points`、`#1489`），短期內預計仍為唯一零引用 Pattern。
2. **零引用 Variant（共 `8` 支，較上期 `9` 支再減 `1` 支，全數為原始 `user` 變體）**：
   - **來自 `graph/mst`（`2` 支）**：`graph/mst_1`、`graph/mst_2`
   - **來自既有已活化 Pattern（`6` 支）**：`dp/number-of-lis_2`（BIT 版）、`graph/topo-sort_2`（DFS 三色法 — **將於 `#802 Find Eventual Safe States` 具備天然活化機會！**）、`graph/dijkstra_2`（限步 Dijkstra）、`interval/max-overlap_2`（Min-Heap 版）、`binary-tree/lca_2`（最深葉 LCA）、`quick-select/partition_1`（Lomuto 版）
3. **`auto_added` 實戰覆蓋率**：
   - **`24/24`（100%）** `auto_added` Pattern 皆有實戰解題引用；**`40/40`（100%）** `auto_added` Variant 皆有實戰解題引用（使用者已確認保留 `origin: "auto_added"` 標記，本報告不建議批次轉正）。

---

## 4. 新驗證器審查與 `#789–#850` 前瞻掃描

### 4.1 本視窗新增 2 項性質判定器（`validate_solution.py`）邊界審查

1. **`deBruijnTest`（[L998–L1008](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L998-L1008)，支援 `#753`）**：
   - 現行檢查 `isinstance(actual, str)`、`len(actual) == (_k ** _n) + _n - 1`、全體字元皆屬於 `{str(d) for d in range(_k)}`、以及所有長度 `_n` 滑動視窗不重複數量等於 `_k ** _n`。
   - **數學嚴密性評估**：當 `1 <= n` 且 `1 <= k <= 10`（LC `#753` 約束為 `1 <= n <= 4`, `1 <= k <= 10`）時，因長度 `_n` 合法字串總數恰為 `k^n`，且長度 `k^n + n - 1` 總計只有 `k^n` 個滑動視窗，集合大小等於 `k^n` 已**充分必要**證明所有密碼皆覆蓋且長度嚴格最小。
   - **微小防護缺口**：未防呆 `1 <= _k <= 10` 與 `_n >= 1`；若未來誤用於 `_k > 10`，`str(d)` 會產生雙位數導致單字元比對失效（加斷言 `assert _n >= 1 and 1 <= _k <= 10` 即可）。
2. **`reorganizeStringTest`（[L1009–L1019](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1009-L1019)，支援 `#767`）**：
   - 現行當 `expected == ""` 時要求 `actual == ""`；否則驗證 `isinstance(actual, str)`、`len(actual) == len(_src)`、`sorted(actual) == sorted(_src)` 且 `all(actual[i] != actual[i + 1] for i in range(len(actual) - 1))`。
   - **邊界缺口**：判定「是否無解」完全信任測資作者寫入的 `expected == ""`，若未來誤把有解測資寫成 `expected: ""`（或反向誤標），驗證器無法獨立偵錯。建議在 `reorganizeStringTest` 內直接以鴿籠定理 `_possible = not _src or max(Counter(_src).values()) <= (len(_src) + 1) // 2` 交叉校驗，確保 `expected` 與實際可行性一致。
3. **既有安全網待辦複檢**：`audit_550.md` 所列之 `randomBlacklistTest` `0.03` 固定地板／`valid_count > 50` 跳檢、`weightedPickTest`/`rectPointTest` 固定地板、`rand10Test` 鬆寬與 `bool`、`randomFlipTest` 缺均勻性檢定、`linked_to_list` 靜默斷環、[L786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L786) 排除清單漏列及 `try ... finally` 清理等項目於本視窗尚未修補，仍列為 P0 驗證器強固清單。

### 4.2 `#789–#850` 題庫實測前瞻（`62` 題號實掃結果與驗證器需求）

透過 `fetch_problem.py` 對 `#789–#850`（共 `62` 個題號）進行唯讀實測掃描，確認此區間僅有 **`1` 題 `paid_only`**（`#800 Similar RGB Color`）與 **`0` 題 Database/Shell**，其餘 **`61` 題皆為免費演算法題**（意味 `650` 題里程碑預計落於 **`#839`** 附近）。經逐題檢查函式簽名與題意，識別出以下驗證器需求與現有覆蓋狀況：

1. **P0 — 全新互動式介面（必須實作才能測試 `#843`）**：
   - **[#843 Guess the Word](https://leetcode.com/problems/guess-the-word/)（Hard, Rating `2077.5`, Weekly Contest 86）**：
     - 簽名：`def findSecretWord(self, words: List[str], master: 'Master') -> None:`
     - 互動機制：需在 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 新增 `Master` 類別與 `guessWordTest` 測試處理器（讀取 `secret`、`words`、`allowedGuesses`）：每次呼叫 `master.guess(word)` 累計測猜次數，若 `word not in word_set` 回傳 `-1`，否則回傳精確同位字元匹配數；方法無回傳值（`None`），通過條件為**曾命中 `secret` 且總呼叫次數 `<= allowedGuesses`**（同時應複製 `words` 避免作弊或突變、若超過上限亦可立即或於結束後判錯）。
2. **P0/P1 — 兩題「多重合法解」需新增性質判定器（否則無法寫出題目無關的斷言）**：
   - **[#791 Custom Sort String](https://leetcode.com/problems/custom-sort-string/)（Medium, Rating `1423.6`）**：題目明確規定「不在 `order` 中的字元可置於任意位置，任何滿足相對次序的排列皆正確」（例如 `order="cba", s="abcd"` 合法解含 `"cbad", "dcba", "cdba", "cbda"`）。建議新增 **`customSortStringTest`**：檢驗 `isinstance(actual, str)`、`Counter(actual) == Counter(s)`，且 `[pos[ch] for ch in actual if ch in pos]` 為單調非遞減（其中 `pos = {c: i for i, c in enumerate(order)}`）。
   - **[#842 Split Array into Fibonacci Sequence](https://leetcode.com/problems/split-array-into-fibonacci-sequence/)（Medium, Rating `1779.9`）**：題目明確允許回傳**任意一組合法 Fibonacci 拆分**（例如 `"1101111"` 可回傳 `[11, 0, 11, 11]` 或 `[110, 1, 111]`）。建議新增 **`fibonacciSplitTest`**：當 `expected == []` 時驗證 `actual == []`；否則驗證 `isinstance(actual, list)`、`len(actual) >= 3`、全元素為 `type(x) is int` 且 `0 <= x < 2**31`、`"".join(str(x) for x in actual) == num`（同時驗證無前導零與精確切分），且 `actual[i] + actual[i + 1] == actual[i + 2]`。
3. **P1 — 既有浮點比較於 `int` 實回傳值之邊界修補**：
   - `#799 Champagne Tower`、`#808 Soup Servings`（`2396.6`）、`#812 Largest Triangle Area`、`#813 Largest Sum of Averages`、`#837 New 21 Game`（`2350.0`）皆回傳浮點數。現行 [L1025](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1025) 寫為 `isinstance(actual, float) and isinstance(expected, (int, float))`；若演算法回傳 `int`（例如 `0` 或 `1`）而 `expected` 為 `float`（例如 `1e-6`），將會跳過 `math.isclose`。建議放寬為 `(isinstance(actual, float) or isinstance(expected, float)) and type(actual) in (int, float) and type(expected) in (int, float)`。
4. **已確認原生支援之題目與模板活用預告**：
   - **原生支援無須改動驗證器**：`#797 All Paths From Source to Target`（`unordered: true`）、`#811 Subdomain Visit Count`（`unordered: true`）、`#814 Binary Tree Pruning`（`treeInputs` + `treeOutput`）、`#816 Ambiguous Coordinates`（`unordered: true`）、`#817 Linked List Components`（`linkedListInputs`），以及 `#815 Bus Routes`、`#827 Making A Large Island`、`#834 Sum of Distances in Tree`、`#847 Shortest Path Visiting All Nodes`、`#850 Rectangle Area II`（皆為基礎型別輸入輸出）。
   - **模板覆蓋與破冰預告**：`#802 Find Eventual Safe States` 非常適合用來**正式活化零引用變體 [`graph/topo-sort_2.py`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/topo-sort_2.py)（DFS 三色判環法）**；`#803` / `#839` 對應 `graph/union-find`；`#815` / `#841` 對應 `graph/bfs`；`#827` 對應 `graph/dfs_3`；`#847` 可對接 `dp/bitmask` 或狀態壓縮 BFS。

---

## 5. 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 `#789–#850` 實作前必補之驗證器掛鉤與安全網修補
1. **為 `#843`、`#791`、`#842` 補齊互動式與多重解驗證器（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 新增 `Master` 類別與 `guessWordTest` 互動式驗證器（紀錄呼叫次數、`-1` 非法詞判斷、命中 `secret` 與 `<= allowedGuesses` 檢查），打通 `#843 Guess the Word`；
   - 新增 `customSortStringTest`（支援 `#791` 任意合法排列）與 `fibonacciSplitTest`（支援 `#842` 任意合法拆分且校驗 `0 <= x < 2**31` 與無前導零）；
   - 修補浮點比較（[L1025](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1025)）同時支援 `actual` 為 `int` 而 `expected` 為 `float` 的誤差比對（涵蓋 `#799, #808, #812, #813, #837`）。
2. **強化本視窗新助手與歷史統計／指標安全網（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 為 `reorganizeStringTest` 補上鴿籠定理獨立可行性交叉檢查；為 `deBruijnTest` 補上 `_n >= 1` 與 `1 <= _k <= 10` 防呆；
   - 落地延續待辦：移除 `randomBlacklistTest`/`weightedPickTest`/`rectPointTest` 固定容差地板、補上 `valid_count > 50` 多樣性與 `randomFlipTest` 均勻性檢定、將 `isinstance(..., int)` 收緊為 `type(...) is int`、為 `linked_to_list` 補成環斷言與跨段節點互斥檢查、補齊 [L786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L786) 排除清單與 `try ... finally` 清理 `ns` 注入函式，並納入 `devPreview` 同步檢查。

#### P1 — `#788` 模板歸位、模板萃取與歷史錯選修復
1. **收編 `#788 Rotated Digits` 至既有 `patterns/dp/digit_1.py`**：
   - 將 [788.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/788.json) 由 `misc` 遷移至 `solutions/dp/digit/788.json`，套用 `patterns/dp/digit_1.py`（`dfs(pos, has_diff, tight)`）將時間與空間複雜度由 `O(n)` 優化為 **`O(log n)`**，兌現 `registry.json` 中 `dp/digit` `devNote` 對 `#788` 之規劃。
2. **正式萃取 `patterns/dp/grid_2.py`（k-step 滾動 2D 網格 DP）**：
   - 本視窗 `#741` 加入後，已有 **`#576`、`#688`、`#741`** 三題共用「`dp` 單點初始化 + 步數外迴圈 + `next_dp` 滾動轉移」骨架；萃取 `dp/grid_2.py` 可大幅降低 `#576`（`0.45`）與 `#688`（`0.61`）之標註密度並標準化滾動網格模板。
3. **執行既有高價值家族建置與錯選修復（延續待辦）**：
   - **`sorting/bucket-sort_1.py`**（收編 `#347` + `#451`）、**`heap/top-k`**（`top-k_1/2` 收編 `#692` + `#703`）、**`design/ring-buffer_1.py`**（收編 `#622` + `#641`）、將 **`#650`** 收編至 `math/prime-gcd_1.py`；
   - 修正歷史錯置：[718.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/718.json#L21-L24) `variableMapping` 鍵名 `s1`/`s2` → `nums1`/`nums2`、`#508/#543/#559/#563` → `dfs_3.py`、`#572` → `dfs_2.py`、`#457` → `slow-fast_2.py`、`#377` → `knapsack_3.py`、`#647` `summary` 錯引；精簡 `#740`（`0.60`）連續三行 `[[new|` 與 `#675/#685/#689` 過密標註。
   - 把握下視窗 **`#802 Find Eventual Safe States`** 直接活化零引用變體 `graph/topo-sort_2.py`。

#### P2 — 複雜度精度、測資補全與文件收尾
1. **DSU 複雜度與個別微瑕修復**：
   - 為 [union-find_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_1.py) 與 [union-find_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_2.py) 補上按大小／秩合併（`rank`/`size`），或將 `#684, #685, #765` 之 `O(n * alpha(n))` 修正為 `O(n log n)`；
   - 為 [#770 Basic Calculator IV](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/770.json) 補入 `evalints` 含 `0` 與負數的測資；為 [#749](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/749.json#L42) 註記緊緻理論上界 `O((m * n)^(4/3))`；
   - 修補歷史文字微瑕：[242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L38) `O(|Σ|)` 拆欄與 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) `s[right`/`s[left` 截斷。
2. **知識庫文件完善**：
   - 補齊 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) `36` 個 `user` Pattern 的空 `devNote`，並補完 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 內 `11` 處 `TODO`。
