# AlgorithmicDNA 650 題里程碑品質審查報告（LC #1–#839，聚焦 #789–#839）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `650` 題、共 `651` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 840`；`skipped` 累計 `189` 題，其中 `#789–#839` 僅新增 `1` 題 `paid_only` 跳題 `#800 Similar RGB Color`、`0` 題 Database/Shell；全庫累計 `139` 題 `paid_only`、`46` 題 `Database`、`4` 題 `Shell`；`failed = {}`）。
- **本視窗統計（LC `#789–#839`）**：共 `50` 題新解（`26` 題非 `misc`、`24` 題 `misc`；難度分布為 `10` 題 Easy、`27` 題 Medium、`13` 題 Hard）；累計 `408` 筆測資（平均每題 `8.16` 筆，範圍 `7–11` 筆）。**`50/50`（100%）皆已收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1167.1–2765.3`、平均 `1729.6`），其中含 **`5` 題 `Rating >= 2200` 高難度題目**（`#803` `2765.3`、`#808` `2396.6`、`#818` `2391.8`、`#837` `2350.0`、`#810` `2341.5`）及 **`6` 題 `2000–2199` 準高難度題目**（含 `#834` `2197.1`、`#798` `2129.7` 等）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。本視窗由 **`#802` 正式活化零引用變體 [`graph/topo-sort_2.py`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/topo-sort_2.py)**，使全庫零引用 Variant 再降至 **`7` 支**、零引用 Pattern 維持僅剩 **`1` 個（`graph/mst`）**；全部 `24/24` 個 `auto_added` Pattern 與 `40/40` 支 `auto_added` Variant 維持 **100% 實戰引用率**（依使用者規範，不建議批次將 `origin: "auto_added"` 轉正為 `"user"`）。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`651/651` 全數 `[PASS]`**（全庫驗證總耗時 `4318.86 ms`，歷史最慢仍為 `#479` `2588.75 ms`、`#488` `916.35 ms`、`#629` `99.52 ms`；本視窗最慢為 `#808` `28.23 ms`、`#818` `19.46 ms`、`#829` `7.57 ms`、`#805` `3.32 ms`，其餘 46 題皆 `< 2 ms`）；`npx tsc --noEmit` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題與實庫 `650` 題 / `651` 筆完全一致；本次審查嚴格維持對程式碼與資料檔案之唯讀限制，僅寫入本報告 [audit_650.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_650.md)。

> [!NOTE]
> **`audit_600.md` 追蹤落地總結**：
> - **本視窗已兌現項目**：
>   1. **驗證器 `#791` 與 `int`-vs-`float` 修補如期落地**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已實作 `customSortStringTest`（[L1020–L1028](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1020-L1028)）與 `int` 實回傳值對 `float` 預期值之容差比較修補（[L1034–L1037](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1034-L1037)），`#791, #799, #808, #812, #813, #837` 全數順利驗證通過。
>   2. **`graph/topo-sort_2.py` 順利活化 & `binary-tree/dfs` 紀律零失誤**：`#802 Find Eventual Safe States` 精準對齊 DFS 三色環偵測模板；`#814 Binary Tree Pruning` 正確指派至 `dfs_3.py`（Postorder）。
>   3. **紅字標註密度續創歷史最佳紀律**：非 `misc` 超過 `0.40` 密度之題數比率由 `#726–#788` 的 `16.7%`（`5/30`）進一步降至 **`7.7%`（`2/26`）**，平均密度維持在健康區間 **`0.325`**（`5.65` 筆/題）。
> - **仍待處理之結構性與歷史待辦**：
>   1. **Batch 129+ 必備驗證器（未落地）**：`#842`（`fibonacciSplitTest`）與 `#843`（`Master` + `guessWordTest`）在 `audit_600.md` 已預警但**目前仍未加入 `validate_solution.py`**，且緊接在後的 `#870`、`#888`、`#889` 亦需多重合法解判定器（詳見第 4 節）。
>   2. **既有安全網與歷史待辦（延續自 `audit_550.md` / `audit_600.md`）**：`randomBlacklistTest`/`weightedPickTest`/`rectPointTest` 固定容差地板與 `isinstance`、`randomFlipTest` 均勻性、`rand10Test` 容差與 `bool` 型別、`deBruijnTest`/`reorganizeStringTest` 防呆、`linked_to_list` 斷環斷言、[L786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L786) 排除清單、`try ... finally` 清理 `ns` 與 `devPreview`/`titleZh` 納入驗證；另有 `#788` 遷移至 `dp/digit_1`、`#718`（及本視窗新增 `#832`）`variableMapping` 鍵名修復、`dp/grid_2.py`（現已有 `#576, #688, #741, #799` 四題證據）等。

---

## 1. `#789–#839` 品質稽核、評分校準與模板對齊

### 1.1 全庫衛生與 `#789–#839` 靜態檢驗結果（含 `#815–#819` / `#825–#829` 覆核）

透過唯讀靜態掃描腳本檢驗全庫 `651` 份解題 JSON 與 `#789–#839`（特別覆核伺服器重啟視窗提交之 **`#815–#819` 與 `#825–#829`**），結果如下：

| 稽核項目 | 全庫 (`651`) | `#789–#839` (`50`) | `#815–#819` & `#825–#829` (`10`) | 實測明細與定位 |
| :--- | :---: | :---: | :---: | :--- |
| `validate_solution.py --all` | **651/651 `[PASS]`** | **50/50 `[PASS]`** | **10/10 `[PASS]`** | 全庫耗時 `4318.86 ms`；視窗內 `46/50` 題 `< 2 ms` |
| `[[core\|` 違規標記 | **`0` 筆** | **`0` 筆** | **`0` 筆** | 完全合規 |
| 標註程式碼欄含 `\|` 拆欄 | **`1` 檔** | **`0` 筆** | **`0` 筆** | 僅歷史題 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L40) 殘留 `Σ\|)` |
| 標註第 3/4 欄中英分離 | **651/651 合規** | **50/50 合規** | **10/10 合規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字 |
| 註解括號截斷 | **`1` 檔** | **`0` 筆** | **`0` 筆** | 僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json) 殘留 `s[right` / `s[left` |
| `variableMapping` 語法與 AST | `576/651` 實存解碼 AST | **`49/50` 實存解碼 AST** | **10/10 實存解碼 AST** | 全部鍵名皆符合 `VAR_KEY_RE` 與繁中規範；視窗內僅 [832.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/832.json#L19-L24) 殘留模板鍵名 `height`/`ans`（而非 `row`/`image`） |
| `devPreview` 與 `annotatedCode` 同步 | **651/651 同步** | **50/50 同步** | **10/10 同步** | 與 `generate_index.py` `build_dev_preview` 逐行一致 |
| JSON 鍵序、Schema 與無漏欄 | **651/651 合規** | **50/50 合規** | **10/10 鍵序全齊** | `#815–#819` 與 `#825–#829` 皆嚴格符合 18 鍵標準結構與鍵序 |
| Zerotrac `rating` / `"contest"` / `titleZh` | **全合規** | **50/50 合規** | **10/10 合規** | `50/50` 皆與 `leetcode_ratings.json` 完全吻合，`titleZh` 全數繁中化 |

- **伺服器重啟視窗（`#815–#819`, `#825–#829`）覆核結論**：該 `10` 題 JSON 在 Schema 欄位、18 鍵標準排列順序、`rating`/`contest` 數值、繁體中文 `titleZh`、`devPreview` 逐行同步、AST 變數對應及測資執行上皆呈現 **`0` 異常、`0` 衛生缺陷**。

### 1.2 Zerotrac `rating` 與 `contest` 資料校準（`100%` 覆蓋）

逐題比對 [data/leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與 `#789–#839` 共 `50` 份解題 JSON：
- **校準結果**：`50/50`（**`100%`**）之 `rating`（四捨五入至小數點後一位）與 `contest`（`Weekly Contest 73` 至 `Weekly Contest 85`）與官方 Zerotrac 資料源 **100% 精確一致**，無任何 `null`、空字串或精度誤差；全部 `50` 題 `titleZh` 均已完成繁體中文在地化（如 `#802` 找到最終的安全狀態、`#814` 二元樹剪枝、`#828` 統計子字串中的唯一字元）。
- **評分級距分布（`50` 題）**：
  - `< 1600`：`21` 題（涵蓋全部 `10` 題 Easy `1167.1–1542.6`，及 `11` 題 Medium `1376.3–1594.3`）
  - `1600–1999`：`18` 題（`14` 題 Medium `1605.0–1970.0`，及 `4` 題 Hard：`#829` `1694.4`、`#827` `1934.0`、`#815` `1964.4`、`#805` `1982.5`）
  - `2000–2199`：`6` 題（全數為 Hard：`#828` `2034.4`、`#839` `2053.7`、`#801` `2066.1`、`#793` `2100.3`、`#798` `2129.7`、`#834` `2197.1`）
  - **`>= 2200`**：**`5` 題**（`3` 題 Hard：`#810` `2341.5`、`#818` `2391.8`、`#803` `2765.3`；`2` 題高難度 Medium：`#837` `2350.0`、`#808` `2396.6`）

### 1.3 模板對齊、活化強化成果與標註紀律（`26` 題非 `misc`）

1. **`graph/topo-sort_2.py` 正式活化與 `binary-tree/dfs` 紀律維持**：
   - **`graph/topo-sort_2` 破冰活化（`0 -> 1`）**：[#802 Find Eventual Safe States](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/802.json#L43-L66) 完整沿用 [topo-sort_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/topo-sort_2.py) 之 `visited` 三色狀態（`0/1/2`）、`dfs(node)`、`next_node in graph[node]` 與 `results` 變數結構，將「遇到狀態 1 即提前回傳 `False` 並保留不安全記憶化」寫得極為簡潔精準（`24L`, `D=0.17`）。*(微註：與 `#834` 相同，遞迴深度在最壞鏈狀圖可達 `10^4`，見下方 P2 說明。)*
   - **`binary-tree/dfs` 紀律連續 `14/14` 零誤選**：[#814 Binary Tree Pruning](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/814.json#L39-L51) 正確指派至 [dfs_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/dfs_3.py)（Postorder），直接沿用函式名 `postorder(node)` 並於左右子樹遞迴修剪返回後執行 `if node.val == 0 and not node.left and not node.right: return None`。
   - **其他高貼合度強化範例**：[#793](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/793.json) 一對一對齊 `solution-space_1.py`（`low, high, is_feasible, left, right, mid`）；[#803](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/803.json) 在 `union-find_2.py` `class DSU` 上優雅補入 `self.size` 實現真 `O(alpha)` 並查集；[#810](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks/810.json) 精準沿用 `tricks_1.py` `xor_single`；[#838](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/838.json) 沿用 `slow`/`fast` 單序列同向掃描；[#825](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/825.json) 對年齡頻率表套用 `range-sum_1.py`。
2. **結構性偏移與衛生微瑕（共 `3` 處）**：
   - **`#832` `variableMapping` 鍵名回歸模板佔位符（P1）**：[#832 Flipping an Image](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/832.json#L19-L24) 將實際程式碼變數 `row` 與 `image` 對應寫為模板佔位鍵 `"height"` 與 `"ans"`，使這兩鍵不存在於解碼 AST（為本視窗 `50` 題中唯一違例）。
   - **`#798` 強套 `prefix-sum/range-sum_1`（P1 模板候選）**：[#798](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/798.json) 實為「差分陣列（Difference Array）區間增減 + 單次前綴和還原」，因目前尚未建置 `prefix-sum/diff-array` 而強套 `range-sum_1.py`（詳見第 3.2 節）。
   - **`#799` 套用靜態 `dp/grid_1`（強化 `dp/grid_2` 證據）**：[#799 Champagne Tower](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/799.json) 採用 `dp` / `next_dp` 一維滾動列轉移，再次呼應了應從 `dp/grid` 萃取滾動列／k-step 變體 `dp/grid_2.py` 的需求。
3. **紅字標註密度全面維持優秀紀律**：
   - 非 `misc`（`26` 題）平均標註密度為 **`0.325`**（以非空行計，`5.65` 筆/題），`0` 標註題數為 `0`；**超過 `0.40` 者僅 `2/26`（`7.7%`）**：[#799](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/799.json)（`5/12 = 0.417`）與 [#814](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/814.json)（`6/12 = 0.500`），兩者皆為僅 12 非空行的極簡函式，無任何逐行濫貼標註現象。
   - `misc`（`24` 題）平均標註密度亦收斂至 **`0.327`**，僅 `4` 題短碼（`4–9` 行）因基數極小高於 `0.40`（`#789` `2/4`、`#819` `4/8`、`#822` `2/4`、`#831` `5/9`）。

### 1.4 跨里程碑量化趨勢（LC #1–#839）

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
| **LC #789–#839** | **`50`** | **`26`** | **`24` (`48.0%`)** | **`0.325`** | **`5.65`** | **`0`** | **`2` (`7.7%`)** |
| **全庫合計** | **`651`** | **`405`** | **`246` (`37.8%`)** | **`0.352`** | **`5.81`** | **`43`** | **`154` (`38.0%`)** |

---

## 2. 高難度題組深度審查（Rating >= 2200 + 準高難與全部 Hard）

### 2.1 Rating >= 2200 梯隊全數深度檢驗（`5` 題）

本視窗包含 `5` 題 `Rating >= 2200` 題目（共 `43` 筆測資），逐行檢驗數學推導、演算法最優性與極端邊界，**`5/5` 皆為各自領域的標準漸近最優解且邏輯嚴密**：

1. **[#803 Bricks Falling When Hit](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/803.json)（Rating `2765.3` 本視窗最高分, Hard, `graph/union-find_2.py`, 60L, `D=0.15`）**：
   - **時光倒流與 DSU 不變量**：正確先複製 `grid` 為 `board` 並清空所有 `hits` 座標，建立含虛擬屋頂節點 `roof = rows * cols` 的按大小合併並查集（`self.size`），避免「刪邊無法維護連通性」的本質限制。逆序還原時先驗算原網格 `grid[r][c] == 0`（敲空位置直接記 `0` 且不改寫 `board[r][c]`），再比較合併前後屋頂連通數 `max(0, new_roof - prev_roof - 1)`，完美扣除自身補回磚塊且正確處理單純黏著不連通至屋頂時 `new_roof == prev_roof` 輸出 `0` 的情境（`LC` 約束保證 `hits` 座標互異，故無重複還原問題）。
   - **複雜度與測資**：實作已升級為路徑壓縮 + 按大小合併（`self.size`），故記載 `time: O((m * n + H) * alpha(m * n))`, `space: O(m * n)` **完全精確**；`8` 筆測資涵蓋連鎖掉落（`TC#1`, `TC#5`）、敲擊空格（`TC#2`, `TC#4`）、與頂部直連但僅少數失去支撐（`TC#3`, `TC#6`, `TC#7`）。
2. **[#808 Soup Servings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/808.json)（Rating `2396.6`, Medium, `dp/grid_1.py`, 18L, `D=0.33`）**：
   - **狀態縮放與漸近截斷證明**：以 `25 mL` 向上取整為 `m = (n + 24) // 25`，將最大 `n = 10^9` 縮減並設漸近截斷 `if m >= 200: return 1.0`。經實算驗證：`m = 199`（`n = 4951..4975`）之精確機率為 `0.9999966512`（誤差 `3.35e-6 < 1e-5`）、`m = 200`（`n = 4976..5000`）為 `0.9999967387`（誤差 `3.26e-6 < 1e-5`），截斷門檻於 `1e-5` 題目精度容許下**完全數學安全**；邊界 `dp[0][0] = 0.5`、`dp[0][j] = 1.0`、`dp[i][0] = 0.0` 與 `max(0, ...)` 截斷無懈可擊。
   - **複雜度與測資**：`time: O(1)`、`space: O(1)`（上界 `200^2` 常數狀態）；`9` 筆測資涵蓋 `n = 0`（`0.5`）、`1`, `25`, `50`, `100`, `500`, `4800`（實測 `0.9999949944`）、`5000`（`1.0`）與極限 `10^9`。
3. **[#818 Race Car](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/818.json)（Rating `2391.8`, Hard, `dp/linear_2.py`, 19L, `D=0.26`）**：
   - **倍增對稱與嚴格單調減子問題證明**：對每個 `t` 取 `k = t.bit_length()`（使 `2^(k-1) <= t <= 2^k - 1`）。情況一 `full == t` 取 `k`；情況二超越折返轉移至 `full - t`，可證 `full - t <= 2^(k-1) - 1 < t`；情況三提前於 `dist = 2^(k-1) - 1` 折返並倒退 `j in range(k - 1)` 步，因 `(1 << j) - 1 <= 2^(k-2) - 1 < dist`，故子問題索引 `t - dist + ((1 << j) - 1)` 恆嚴格落於 `(0, t)` 區間內，保證拓撲無環。
   - **複雜度與測資**：`time: O(target * log(target))`、`space: O(target)` 最優（優於 BFS 的 `O(target * log(target))` 狀態常數）；`10` 筆測資覆蓋 `target = 1..7`, `10`, `100` 及題目上限 `10000`（`45`, `19.46 ms`）。
4. **[#837 New 21 Game](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/837.json)（Rating `2350.0`, Medium, `dp/linear_2.py`, 20L, `D=0.30`）**：
   - **滑動視窗左界不變量**：提前特判 `if k == 0 or n >= k - 1 + maxPts: return 1.0` 不僅處理確定獲勝邊界，更隱含保證後續迴圈必滿足 `n <= k - 2 + maxPts`，從而使每個被扣除的左界 `i - maxPts <= n - maxPts <= k - 2 < k` **必定曾經加入 `window_sum`**，故無需額外加寫 `and i - maxPts < k` 即數學等價。
   - **複雜度與測資**：`time: O(n)`、`space: O(n)` 雙雙最優；`8` 筆測資覆蓋 `k = 0`（`TC#4`, `TC#5`）、`n < k`（`TC#6: 0.0`）、`n >= k - 1 + maxPts`（`TC#1: 1.0`）與極限 `n = k = maxPts = 10000`（`0.000271787413941`）。*(微註：亦可補入 `n = 0, k = 1` 得 `0.0` 之極小邊界驗證。)*
5. **[#810 Chalkboard XOR Game](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks/810.json)（Rating `2341.5`, Hard, `bit/tricks_1.py`, 8L, `D=0.38`）**：
   - **賽局與奇偶性證明**：若 `len(nums)` 為偶數且當前總 XOR `S != 0`，必存在至少一個元素 `x != S`（否則偶數個 `S` 異或必為 `0`），先手必可移走該元素使剩餘為非零奇數態，歸納必勝；奇數長度則僅在開局 `S == 0` 必勝。實作先 `O(1)` 判定偶數長度再單趟計算 `res == 0`。
   - **複雜度與測資**：`time: O(N)`、`space: O(1)` 最優；`8` 筆測資覆蓋奇數零和（`TC#3, TC#7`）、奇數非零（`TC#1, TC#5, TC#6`）、單元素 `[0]`（`TC#4`）與偶數長度（`TC#2, TC#8`）。

### 2.2 準高難（2000–2199）與其餘 Hard 深度檢驗（重點覆核 `#834, #798, #815, #827, #828` 等 `10` 題）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與風險深度評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#834](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/834.json) | Sum of Distances in Tree（`2197.1`, Hard） | `graph/dfs_1`（26L, `0.31`） | 經典兩趟換根樹狀 DP：後序 `dfs1` 計 `count` 與 `res[0]`，前序 `dfs2` 執行 `res[neighbor] = res[node] - count[neighbor] + (n - count[neighbor])`；時間與空間 `O(n)` 最優，8 筆測資含單節點、星狀、鏈狀與非對稱樹。**惟未設定 `sys.setrecursionlimit`**：題目規模 `n <= 3 * 10^4`，若線上遭遇長鏈退化樹將觸發 Python 預設 `1000` 層遞迴上限。 | **演算法最優；P2 補遞迴上限／改迭代** |
| [#798](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/798.json) | Smallest Rotation with Highest Score（`2129.7`, Hard） | `prefix-sum/range-sum_1`（21L, `0.33`） | 精準推導環狀得分區間 `low = (i + 1) % n` 至 `high = (i - num + n) % n`，以差分陣列 `diff[low] += 1`、`diff[high + 1] -= 1` 及跨界處理 `if low > high: diff[0] += 1` 統一覆蓋 `num == 0` 與 `i == n - 1` 邊界，並以嚴格 `score > best_score` 保最小 `k`。時間與空間 `O(n)` 最優（9 筆測資涵蓋全零、`n = 1` 與多峰平手）。 | **數學嚴密；P1 建議遷移至 `diff-array`** |
| [#793](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/793.json) | Preimage Size of Factorial Zeroes（`2100.3`, Hard） | `binary-search/solution-space_1`（21L, `0.19`） | Legendre 公式 `zeta(x)` 單調性搭配值域 `[0, 5 * (k + 1)]` 下界二分（`zeta(5*(k+1)) >= k + 1 > k`）；時間 `O((log k)^2)`、空間 `O(1)` 最優（9 筆測資含 `k = 0, 5, 29, 30, 31, 10^9`）。 | **模板一對一、零瑕疵** |
| [#801](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/801.json) | Minimum Swaps To Make Sequences...（`2066.1`, Hard） | `dp/state-machine_1`（20L, `0.20`） | 獨立檢查同向與交叉嚴格遞增轉移條件，滾動維護 `keep`/`swap`（初始 `0`/`1`），自然涵蓋雙條件同時成立之情況；時間 `O(n)`、空間 `O(1)` 最優（7 筆測資）。 | **邏輯嚴謹、狀態精簡** |
| [#839](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/839.json) | Similar String Groups（`2053.7`, Hard） | `graph/union-find_1`（30L, `0.23`） | 先檢查 `find(i) != find(j)` 再執行 `is_similar`（`diff > 2` 早停），並以 `components` 直接計數免去掃描 `parent`。複雜度記載 `O(n^2 * L)`（當 `L < log n` 時因 `union-find_1` 無按秩合併實為 `O(n^2 * (L + log n))`，屬既有無 rank 模板通病）。 | **剪枝漂亮；受 `union-find_1` 無秩影響** |
| [#828](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/828.json) | Count Unique Characters...（`2034.4`, Hard） | `misc`（13L, `0.31`） | 貢獻法追蹤每個字母最近兩次索引 `(prev2, prev1)`，掃描中累計 `(prev1 - prev2) * (i - prev1)`（首見自然貢獻 `0`），尾端以 `n` 收尾。時間 `O(n)`、空間 `O(1)`（`26` 常數）雙雙最優，8 筆測資涵蓋重複、交替與極短字串。 | **極致簡潔、漸近最優** |
| [#805](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/805.json) | Split Array With Same Average（`1982.5`, Hard） | `misc`（29L, `0.24`） | 線性平移 `x * n - total` + 整除剪枝 + 折半枚舉（Meet-in-the-Middle），`dp[1:-1]` 精確取出真子集和並窮舉扣除「雙空／雙滿」外所有 7 種組合；時間與空間 `O(2^(n/2))` 不受數值規模影響（9 筆測資含 `n = 28` 剪枝極限例）。 | **防禦嚴密、完美最優** |
| [#815](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/815.json) | Bus Routes（`1964.4`, Hard） | `graph/bfs_1`（34L, `0.26`） | 分層 BFS 搭配 `visited_stops` 集合與 `visited_routes` 路線去重陣列（防止稠密轉乘站退化至 `O(R^2 * S)`），且正確提前處理 `source == target` 不在任何路線之特例（`TC#3`）；時間與空間 `O(M)` 最優（8 筆測資）。 | **模板延伸典範、零瑕疵** |
| [#827](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/827.json) | Making A Large Island（`1934.0`, Hard） | `graph/dfs_3`（39L, `0.23`） | 兩階段洪水填充 + 鄰接島嶼 `seen` 集合去重；刻意改為**迭代式堆疊 DFS**避開 `500x500` 網格遞迴溢位，並以 `max(island_area.values(), default=0)` 正確處理全 `1` 網格；時間與空間 `O(n^2)` 最優（8 筆測資）。 | **工程防呆極佳、零瑕疵** |
| [#829](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/829.json) | Consecutive Numbers Sum（`1694.4`, Hard） | `misc`（9L, `0.22`） | 等差求和移項檢驗 `(n - k*(k-1)//2) % k == 0`，上界 `k*(k-1)//2 < n`；時間 `O(sqrt(n))`、空間 `O(1)`（10 筆測資含 `n = 10^9 -> 10`，`7.57 ms`）。 | **精準簡潔、零瑕疵** |

---

## 3. `solutions/misc/` 審查、候選 Pattern 評估與零引用盤點

### 3.1 `#789–#839` 共 `24` 題 `misc` 歸類逐題檢視（`0` 題明確誤分）

本視窗 `misc` 佔比 `48.0%`（`24/50`，全庫累計 `246/651 = 37.8%`）。經逐題核對現有 `61` 個 Pattern，**`24/24` 皆歸類合理（無漏網之既有模板錯置）**：

- **字串處理、解析與專屬雜湊模擬（`9` 題）**：`#791 Custom Sort String`（頻率重排）、`#792 Number of Matching Subsequences`（下字元等待桶 + 迭代器狀態機）、`#796 Rotate String`（`goal in s + s`，與既有 `#459` `misc` 一致）、`#804 Unique Morse Code Words`、`#811 Subdomain Visit Count`、`#819 Most Common Word`、`#824 Goat Latin`、`#831 Masking Personal Information`、`#833 Find And Replace in String`。
- **數論、幾何與矩陣／區間性質（`9` 題）**：`#789 Escape The Ghosts`（曼哈頓距離三角不等式）、`#794 Valid Tic-Tac-Toe State`（3×3 終局不變量）、`#807 Max Increase to Keep City Skyline`、`#812 Largest Triangle Area`、`#822 Card Flipping Game`、`#828 Count Unique Characters...`（貢獻法）、`#829 Consecutive Numbers Sum`（等差枚舉）、`#835 Image Overlap`（稀疏平移向量計數）、`#836 Rectangle Overlap`（`O(1)` 投影交集）。
- **其他專屬演算法（`6` 題）**：`#805 Split Array With Same Average`（Meet-in-the-Middle）、`#806 Number of Lines To Write String`、`#816 Ambiguous Coordinates`、`#817 Linked List Components`（線性走訪計數元件尾端，核心為 `num_set` 查找而非 `linked-list/basic_1` 之鏈表結構改寫，與 `#237, #328, #725` 同置 `misc` 合理）、`#821 Shortest Distance to a Character`（雙向掃描，與 `#135 Candy` 同理）、`#830 Positions of Large Groups`（只讀分組輸出，不同於 `same-direction_1` 原地寫入）。
- *(註：上個視窗的 [`#788 Rotated Digits`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/788.json) 仍留於 `solutions/misc/`，尚未遷移至既有 `dp/digit_1.py`，續列為 P1 待辦。)*

### 3.2 候選 Pattern 評估：`prefix-sum/diff-array`（Neon 提議）

針對 Neon 就 `#798` 提出新增 `prefix-sum/diff-array` 之提案，結合現有 [prefix-sum/range-sum](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/prefix-sum/range-sum_1.py)、前端既有的 [difference-array.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/prefix-sum/difference-array.ts) 與後續題庫評估如下：

1. **為何現有 `prefix-sum/range-sum` 與 `interval/max-overlap_1` 無法替代 `diff-array`**：
   - **`range-sum_1` 是數學逆運算而非同構骨架**：`range-sum_1.py`（`#303, #689, #724, #825`）以 `O(n)` 建前綴和表換取 `O(1)` 區間查詢；而 `#798` 是「`O(1)` 區間增量標記 `diff[l] += val; diff[r + 1] -= val` + 單趟前綴和還原」，強制掛在 `range-sum_1.py` 下必須將初始化與查詢兩處核心同時貼上 `[[mod|...]]` 改寫。
   - **`interval/max-overlap_1` 鎖定稀疏座標掃描線**：[max-overlap_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/interval/max-overlap_1.py)（`#218, #731, #732`）收集事件並執行 `events.sort()`，複雜度 `O(U log U)`，適用於 `10^9` 稀疏／無界座標；反之，**密集有界整數索引 `[0..n]` 的差分陣列（`diff = [0] * (n + 1)`）不需排序即為線性 `O(n + U)`**。
2. **前端早已預留規範與後續題庫銜接**：
   - 前端 [categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L17-L18) 已定義 `"Prefix Sum & Difference Array"`，且 [difference-array.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/prefix-sum/difference-array.ts#L31-L94) 已獨立收錄 `difference-array` 並明列 **`#1094 Car Pooling`** 與 **`#1109 Corporate Flight Bookings`** 為標準例題。
   - **評估結論（建議於 P1 正式建置 `prefix-sum/diff-array_1.py`）**：將 `#798` 作為首個實戰題（`#798` 僅於線性模板上新增 `if low > high: diff[0] += 1` 兩行環狀擴充），未來在 `#1094`、`#1109`（及後續 `#1589, #1854, #2381`）可直接一對一對齊，讓前後端知識體系完全閉合。*(註：緊鄰下視窗的 `#848 Shifting Letters` 為後綴和累積，維持 `range-sum_1` 或 `misc` 即可，無須強套差分。)*

### 3.3 零引用 Pattern／Variant 盤點與 `auto_added` 覆蓋率

受惠於 `#802` 正式活化 `graph/topo-sort_2.py`，全庫零引用資源收斂至新低：
1. **零引用 Pattern（維持僅 `1` 個，原始 `user` 預備模板）**：
   - **`graph/mst`**（含 `mst_1.py` Kruskal、`mst_2.py` Prim）— 免費題庫之純 MST 題主要集中於後期（如 `#1584`, `#1489`）。
2. **零引用 Variant（共 `7` 支，較上期 `8` 支再減 `1` 支，全為 `user` 變體）**：
   - 來自 `graph/mst`（`2` 支）：`graph/mst_1`, `graph/mst_2`
   - 來自已活化 Pattern（`5` 支）：`dp/number-of-lis_2`（BIT 版）、`graph/dijkstra_2`（限步 Dijkstra）、`interval/max-overlap_2`（Min-Heap 版）、`binary-tree/lca_2`（**將於 `#865 Smallest Subtree with all the Deepest Nodes` 天然活化！**）、`quick-select/partition_1`（Lomuto 版）
3. **`auto_added` 覆蓋率**：**`24/24`（100%）** `auto_added` Pattern 與 **`40/40`（100%）** `auto_added` Variant 皆有活躍解題引用（維持現行規範，不建議批次轉正）。

---

## 4. 驗證器複檢與 `#840–#900` 全區前瞻掃描

### 4.1 本視窗新增功能覆核（`validate_solution.py`）

1. **`customSortStringTest`（[L1020–L1028](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1020-L1028)，支援 `#791`）**：
   - 邏輯正確驗證 `isinstance(actual, str)`、`sorted(actual) == sorted(_src)`，以及出現在 `order` 內的字元排名序列 `_seq` 滿足非嚴格遞增（`_seq[i] <= _seq[i + 1]`），可正確放行未在 `order` 中字元的任意合法擺放與重複字元。*(微註：目前未防呆 `order` 含重複字元；LC 保證 `order` 字元唯一，加 `assert len(_rank) == len(_order)` 更穩妥。)*
2. **`int`-vs-`float` 容差修補（[L1034–L1045](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1034-L1045)）**：
   - 已正確處理 `actual` 為整數（且排除 `bool`）對比 `float` 預期值之情況（如 `actual=1` 對 `expected=1.0`），並沿用 `rel_tol=1e-5, abs_tol=1e-5`。*(微註：[L1034](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1034) 與 [L1043](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1043) 對 `expected` 與串列元素仍寫 `isinstance(..., (int, float))` 未剔除 `bool`，改為 `type(...) in (int, float)` 更嚴謹。)*
3. **既有待修補安全網（尚未落地）**：`rectPointTest`/`weightedPickTest`/`randomBlacklistTest` 固定容差地板、`randomBlacklistTest` `valid_count > 50` 跳檢、`randomFlipTest` 均勻性、`rand10Test` 容差與 `bool` 型別、`deBruijnTest`/`reorganizeStringTest` 防呆、`linked_to_list` 成環斷言、[L786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L786) 排除清單、`try ... finally` 清理注入函式、及 `devPreview`/`titleZh` 靜態驗證皆仍待統一補齊。

### 4.2 `#840–#900` 全區題庫實掃與驗證器需求清單（`61` 題全為免費演算法題）

透過 `fetch_problem.py` 對 `#840–#900` 共 `61` 個題號進行唯讀實掃，確認**`0` 題 `paid_only`、`0` 題 Database/Shell，全部 `61` 題皆為免費演算法題**（涵蓋 Batch 129 起之十餘個批次）。逐題檢查函式簽名、設計介面與回傳規範後，區分「**必須新增之驗證器（P0/P1）**」與「**既有驗證器已支援但須正確標記之題目**」如下：

#### A. 必須於 `validate_solution.py` 新增之驗證器（`5` 題）

| 優先級 | 題號與題目（難度 / Rating） | 癥結與多重解／互動介面特性 | 建議新增驗證器規格 |
| :---: | :--- | :--- | :--- |
| **P0 (Batch 129!)** | **#843 Guess the Word**（Hard / `2077.5`） | 互動式介面 `findSecretWord(self, words: List[str], master: 'Master') -> None`，無回傳值，透過 `master.guess(word)` 互動 | 新增 `Master` 類別與 **`guessWordTest`**（含 `secret`, `allowedGuesses`）：傳入 `copy.deepcopy(words)`（`Master` 自行快取 `frozenset(words)` 防篡改）；非法詞回 `-1`，合法詞回精確同位匹配數；驗證曾命中 `secret` 且呼叫次數 `<= allowedGuesses`（並將 `Master` 類別注入 `ns` 及加入 L786 排除清單） |
| **P0 (Batch 129!)** | **#842 Split Array into Fibonacci Sequence**（Medium / `1779.9`） | 允許回傳**任意合法拆解**（如 `"1101111"` 可為 `[11,0,11,11]` 或 `[110,1,111]`） | 新增 **`fibonacciSplitTest`**：當 `expected == []` 時檢查 `actual == []`；否則驗證 `isinstance(actual, list)`、`len(actual) >= 3`、全為 `type(x) is int and 0 <= x < 2**31`、`"".join(str(x) for x in actual) == inp["num"]`（同時確保無前導零），且 `actual[i] + actual[i+1] == actual[i+2]` |
| **P0** | **#889 Construct Binary Tree from Preorder and Postorder Traversal**（Medium / `1731.6`） | 凡僅有單側子樹時左右放置皆合法（如 `[1,2]` 與 `[1,null,2]` 同為 `[1,2]/[2,1]` 之正解），`expectedAny` 無法窮舉大樹之 $2^k$ 種合法樹 | 新增 **`constructPrePostTest`**：對回傳 `TreeNode` 執行帶已訪集合（防成環）之走訪，驗證節點數等於 `len(preorder)`、無重複節點且 **`preorder_traversal(actual) == inp["preorder"]` 與 `postorder_traversal(actual) == inp["postorder"]`** |
| **P0** | **#870 Advantage Shuffle**（Medium / `1648.3`） | 允許回傳**任意**最大化優勢數之 `nums1` 排列（同分平手策略不同將產出相異排列） | 新增 **`advantageShuffleTest`**：驗證 `isinstance(actual, list)`、`sorted(actual) == sorted(inp["nums1"])`，且 `sum(a > b for a, b in zip(actual, inp["nums2"])) == expected_advantage`（可由 `expected` 計算或讀 `tc["expectedAdvantage"]`） |
| **P1** | **#888 Fair Candy Swap**（Easy / `1334.1`） | 允許回傳**任意一組**合法交換方案（連官方範例 `alice=[1,2], bob=[2,3]` 皆同時存在 `[1,2]` 與 `[2,3]` 兩組正解） | 新增 **`fairCandySwapTest`**（優於手寫 `expectedAny`）：驗證 `isinstance(actual, list) and len(actual) == 2`、元素皆為 `int`、`actual[0] in set(aliceSizes)`、`actual[1] in set(bobSizes)` 且交換後兩邊總和相等 |

#### B. 已確認可由現行 `validate_solution.py` 支援之特殊 I/O 與設計題（`13` 題核對備忘）

- **設計類 (`classCommands: true`)**：`#855 Exam Room`（最低座位號決勝，決定性唯一）、`#895 Maximum Frequency Stack`（最接近棧頂決勝，決定性唯一）、`#900 RLE Iterator`（決定性唯一）— 三題皆可直接由現行 `classCommands` 驅動，無需新寫框架。
- **樹／鏈結串列與指標查找**：
  - **`#863 All Nodes Distance K in Binary Tree`**：參數 `target` 為 `TreeNode` 參考，現行 [L890–L900](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L890-L900) 的 `treeNodeLookupArgs` + `treeInputs: ["root"]` + `unordered: true` **已原生支援**；建議順手補上當 `target` 查無節點（回傳 `None`）時主動報錯之斷言。
  - **`#894 All Possible Full Binary Trees`**：`list[TreeNode | None]` 任意順序輸出，現行 `treeArrayOutput: true` + `unordered: true`（由 [L1033](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1033) `json.dumps` 排序回退機制處理 `None`）**已原生支援**，可安全處理記憶化共用子樹之 DAG。
  - **`#865 Smallest Subtree with all the Deepest Nodes`**（將**活化 `binary-tree/lca_2.py`**）、`#872 Leaf-Similar Trees`、`#897 Increasing Order Search Tree`：皆由 `treeInputs` / `treeOutput` 支援（建議為 `tree_to_list` 補上成環或節點數上限防呆，避免 `#897` 忘記清 `node.left = None` 造成無窮迴圈）。
  - **`#876 Middle of the Linked List`**：由 `linkedListInputs` + `linkedListOutput` 原生支援。
- **浮點數與無序清單**：`#857 Minimum Cost to Hire K Workers`（`1e-5` 容差，注意測資 `expected` 保留至少 6 位小數避免四捨五入邊界）、`#884 Uncommon Words...`（`unordered: true`）、`#890 Find and Replace Pattern`（`unordered: true`），以及 `#871 Minimum Number of Refueling Stops`、`#850 Rectangle Area II`、`#882 Reachable Nodes In Subdivided Graph`、`#899 Orderly Queue` 皆為標準基礎型別直接支援。

---

## 5. 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 Batch 129（`#840+`）實作前必須先行補齊之驗證器掛鉤
1. **優先打通 Batch 129 雙題 `#842` 與 `#843`（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 實作 `Master` 類別與 **`guessWordTest`** 互動測試框架，支援 `#843 Guess the Word`；
   - 實作 **`fibonacciSplitTest`** 性質判定器（檢驗 `len >= 3`、`int` 範圍、無前導零切分與費氏遞迴），支援 `#842 Split Array into Fibonacci Sequence`。
2. **補齊 `#840–#900` 後續多重合法解判定器與既有安全網（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 於觸及 `#870, #888, #889` 前預先實作 **`advantageShuffleTest`**、**`fairCandySwapTest`** 與 **`constructPrePostTest`**（前序＋後序雙重走訪與成環防呆）；
   - 為 `tree_to_list` 補上節點深度／成環檢查（護航 `#897`）與 `treeNodeLookupArgs` 查無節點斷言（護航 `#863`）；
   - 落地延續待辦：移除隨機統計檢定固定容差地板、補 `valid_count > 50` 與 `randomFlipTest` 均勻性檢查、`type(...) is int` 嚴格檢查、`deBruijnTest`/`reorganizeStringTest` 防呆、`linked_to_list` 成環檢查、補齊 [L786](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L786) 排除清單、`try ... finally` 清理 `ns` 注入函式，以及整合 `devPreview`/`titleZh` 同步驗證。

#### P1 — 模板建置、歸位與本視窗衛生修復
1. **修補本視窗唯一 `variableMapping` 違例（`#832`）**：
   - 將 [832.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/832.json#L19-L24) 之鍵名 `"height"`, `"ans"` 更新為實存於程式碼 AST 的 `"row"`, `"image"`（並同步處理歷史 [718.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/718.json#L21-L24) `s1`/`s2`）。
2. **正式建置 `prefix-sum/diff-array_1.py` 並收編 `#798`**：
   - 萃取標準線性差分陣列模板 `patterns/prefix-sum/diff-array_1.py`（對接前端既有 [difference-array.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/prefix-sum/difference-array.ts)），將 [#798](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/range-sum/798.json) 遷移為首個實戰範例，為後續 `#1094`、`#1109` 鋪路。
3. **執行既有高優先遷移與萃取待辦（延續自 `audit_600.md`）**：
   - 將 [`#788 Rotated Digits`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/788.json) 遷移至 `dp/digit_1.py`（從 `O(n)` 優化為 `O(log n)`）；
   - 正式萃取 **`dp/grid_2.py`**（滾動列／k-step 網格 DP，收編 `#576, #688, #741, #799` 四題）、**`sorting/bucket-sort_1.py`**（`#347, #451`）、**`heap/top-k`**（`#692, #703`）、**`design/ring-buffer_1.py`**（`#622, #641`），並收編 `#650 -> math/prime-gcd_1`；
   - 修正歷史模板錯置（`#508/#543/#559/#563 -> dfs_3.py`、`#572 -> dfs_2.py`、`#457 -> slow-fast_2.py`、`#377 -> knapsack_3.py`、`#647 summary` 錯引）及 `#740`/`#675/#685/#689` 標註精簡；
   - 把握下視窗 **`#865 Smallest Subtree with all the Deepest Nodes`** 直接活化零引用變體 `binary-tree/lca_2.py`。

#### P2 — 遞迴深度強固、DSU 複雜度精度與文件收尾
1. **遞迴深度與 DSU 複雜度一致化**：
   - 為 [#834](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/834.json)（`n <= 3 * 10^4`）與 [#802](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/802.json)（`n <= 10^4`）補上 `sys.setrecursionlimit` 或改寫為迭代式走訪，比照 [#827](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/827.json) 杜絕深鏈溢位風險；
   - 為 [union-find_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_1.py) 與 [union-find_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_2.py) 統一補入按秩／大小合併（比照 `#803` 實作 `self.size`），或將 `#684, #685, #765, #839` 複雜度敘述校準為含 `log n` 項。
2. **微瑕修補與知識庫完善**：
   - 修補歷史文字微瑕（[242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L40) 拆欄、[76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json) 截斷）；可依需求為 `#837` 補 `n=0, k=1` 與 `#770` 補 `0`/負數 `evalints` 測資；
   - 補齊 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) `36` 個 `user` Pattern 之空 `devNote` 及 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `11` 處 `TODO`。
