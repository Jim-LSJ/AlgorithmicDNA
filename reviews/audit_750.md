# AlgorithmicDNA 750 題里程碑品質審查報告（LC #1–#939，聚焦 #890–#939）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `750` 題、共 `751` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 940`；`skipped` 累計維持 `189` 題，其中 `#890–#939` **`0` 題跳題**；全庫累計 `139` 題 `paid_only`、`46` 題 `Database`、`4` 題 `Shell`；`failed = {}`）。
- **本視窗統計（LC `#890–#939`）**：共 `50` 題新解（`31` 題非 `misc`、`19` 題 `misc`；難度分布為 `12` 題 Easy、`26` 題 Medium、`12` 題 Hard）；累計 `394` 筆測資（平均每題 `7.88` 筆，範圍 `4–10` 筆）。**`49/50`（`98.0%`）皆已收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1173.5–2583.4`、平均 `1734.2`；僅 `#912 Sort an Array` 為非競賽題無 Rating），其中含 **`5` 題 `Rating >= 2200` 高難度題目**（`#936` `2583.4`、`#913` `2566.6`、`#903` `2433.4`、`#920` `2399.6`、`#932` `2294.1`）、**`8` 題 `2000–2199` 準高難度題目**（`#891` `2182.6`、`#906` `2140.0`、`#910` `2134.5`、`#898` `2133.1`、`#899` `2096.6`、`#895` `2027.9`、`#909` `2019.5`、`#911` `2000.8`），另有 `4` 題 `< 2000` 的 Hard 題目（`#927` `1994.4`、`#902` `1989.5`、`#928` `1985.3`、`#924` `1868.9`）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。本視窗未活化既有零引用模板，全庫零引用資源維持 **`1` 個 Pattern（`graph/mst`）與 `6` 支 `user` Variant**；全部 `24/24` 個 `auto_added` Pattern 與 `40/40` 支 `auto_added` Variant 維持 **100% 實戰引用率**。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`751/751` 全數 `[PASS]`**（全庫驗證總耗時 `4695.06 ms`，歷史最慢仍為 `#479` `2584.51 ms`、`#488` `920.35 ms`、`#629` `99.06 ms`；本視窗僅 `#906` `69.86 ms` 與 `#935` `15.42 ms` 較耗時，其餘 `48/50` 題皆 `< 2 ms`）；`npx tsc --noEmit` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題與實庫 `750` 題 / `751` 筆完全一致；本次審查嚴格維持對 `solutions/`、`patterns/`、`scripts/`、`progress.json` 與 `PATTERN_INDEX.md` 之唯讀限制，僅寫入本報告 [audit_750.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_750.md)。

> [!NOTE]
> **`audit_700.md` 追蹤落地總結**：
> - **本視窗已兌現項目**：
>   1. **#919 硬阻塞與 `#905/#922/#932/#936` 性質驗證器如期落地**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已於 `run_class_commands` 新增 `isinstance(res, TreeNode)` 自動轉陣列（[L617–L618](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L617-L618)，打通 `#919 CBTInserter.get_root()`），並實作 `sortParityTest`（[L1090–L1098](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1090-L1098)，`#905`）、`sortParity2Test`（[L1099–L1107](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1099-L1107)，`#922`）、`beautifulArrayTest`（[L1108–L1129](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1108-L1129)，`#932`）與 `stampingSequenceTest`（[L1130–L1147](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1130-L1147)，`#936`）；`advantageShuffleTest`（[L1086](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1086)）亦補入 `all(type(x) is int for x in actual)`。
>   2. **`binary-tree/dfs` 紀律連續 `17/17` 零誤選**：[#897](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/897.json)（`dfs_1` Inorder）與 [#938](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/938.json)（`dfs_2` Preorder）全數精準對齊，延續自 `#589` 以來連續 `17` 題零誤選紀錄。
>   3. **#912 無 Rating Schema 規範如期遵守**：[#912 Sort an Array](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/912.json#L7-L8) 正確設 `"rating": null` 並省略 `"contest"` 鍵，且採手寫 `O(n log n)` Merge Sort 避開內建排序。
> - **仍待處理之缺口與新發現問題**：
>   1. **#907 AST `variableMapping` 模板佔位符殘留（P1 新發現）**：[#907](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/907.json#L20-L27) 殘留 `standard_2.py` 原模板鍵 `heights`、`h`、`max_area`（實際變數為 `arr`、`num`、`total`，且缺 `MOD`），中斷上期 `50/50` 完美 AST 紀錄。
>   2. **本視窗與上期遺留的多解驗證器缺口（P0/P1）**：[#888](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/888.json)（`fairCandySwapTest`）、[#889](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/889.json)（`constructPrePostTest`）與 [#927](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/927.json)（`threeEqualPartsTest`，全零測資 `TC#3`/`TC#4` 允許多組合法切點）仍未補齊；`advantageShuffleTest` 尚未兼容示範串列型 `expected`；`tree_to_list` 仍缺成環防呆（#897 本身有斷開 `node.left = None`，但錯誤解法仍會引發無窮迴圈）。
>   3. **既有安全網與歷史模板待辦（延續自 `audit_700.md`）**：`rectPointTest`/`weightedPickTest`/`randomBlacklistTest` 固定容差與 `valid_count > 50` 跳檢、`randomFlipTest` 均勻性、`rand10Test` 容差與 `bool` 型別、`linked_to_list` 成環斷言、`treeNodeLookupArgs` 空指標斷言、[L808](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L808) 排除清單、`try ... finally` 清理 `ns`、`devPreview`/`titleZh` 與 AST `variableMapping` 納入驗證，以及歷史模板遷移／錯置修復。

---

## 1. `#890–#939` 品質稽核、評分校準與模板對齊

### 1.1 全庫衛生與 `#890–#939` 靜態檢驗結果

透過唯讀靜態掃描檢驗全庫 `751` 份解題 JSON 與本視窗 `#890–#939`（`50` 份），結果如下：

| 稽核項目 | 全庫 (`751`) | `#890–#939` (`50`) | 實測明細與定位 |
| :--- | :---: | :---: | :--- |
| `validate_solution.py --all` | **751/751 `[PASS]`** | **50/50 `[PASS]`** | 全庫耗時 `4695.06 ms`；視窗內 `48/50` 題 `< 2 ms` |
| `[[core\|` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| 標註程式碼欄含 `\|` 拆欄 | **`1` 檔** | **`0` 筆** | 僅歷史題 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 殘留 `Σ\|)` |
| 標註第 3/4 欄中英分離 | **751/751 合規** | **50/50 合規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字 |
| 註解括號截斷 | **`1` 檔** | **`0` 筆** | 僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 殘留 `s[right` / `s[left` |
| `variableMapping` 語法與 AST | `675/751` 實存解碼 AST | **`49/50` 實存解碼 AST** | 本視窗 `1` 檔違例：[907.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/907.json#L20-L27) 殘留 `heights`/`h`/`max_area`；全庫餘 `75` 題歷史舊鍵 |
| `devPreview` 與 `annotatedCode` 同步 | **751/751 同步** | **50/50 同步** | 與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py#L21-L37) `build_dev_preview` 逐行一致 |
| JSON 鍵序、Schema 與無漏欄 | **751/751 合規** | **50/50 合規** | `49` 題標準鍵序、`1` 題（`#912`）依規省略 `contest`，無漏欄 |
| Zerotrac `rating` / `"contest"` / `titleZh` | **全合規** | **50/50 合規** | `49` 題與 `leetcode_ratings.json` 完全吻合、`#912` 為 `null`，`titleZh` 全繁中化 |

### 1.2 Zerotrac `rating` 與 `contest` 資料校準

逐題比對 [data/leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與 `#890–#939` 共 `50` 份解題 JSON：
- **校準結果**：有競賽紀錄的 `49/49` 題之 `rating`（四捨五入至小數點後一位）與 `contest`（`Weekly Contest 98` 至 `Weekly Contest 110`）與官方 Zerotrac 資料源 **100% 精確一致**；`#912 Sort an Array` 屬非競賽題，正確設 `"rating": null` 並省略 `"contest"` 鍵；全部 `50` 題 `titleZh` 均已完成繁體中文在地化。
- **評分級距分布（`50` 題）**：
  - **無 Rating**：`1` 題（Medium：`#912` `Sort an Array`）
  - **`< 1600`**：`21` 題（全部 `12` 題 Easy `1173.5–1507.9`，及 `9` 題 Medium `1242.5–1591.5`）
  - **`1600–1999`**：`15` 題（`11` 題 Medium `1601.5–1975.6`，及 `4` 題 Hard：`#924` `1868.9`、`#928` `1985.3`、`#902` `1989.5`、`#927` `1994.4`）
  - **`2000–2199`**：`8` 題（`4` 題 Medium：`#911` `2000.8`、`#909` `2019.5`、`#898` `2133.1`、`#910` `2134.5`；`4` 題 Hard：`#895` `2027.9`、`#899` `2096.6`、`#906` `2140.0`、`#891` `2182.6`）
  - **`>= 2200`**：**`5` 題**（`1` 題 Medium：`#932` `2294.1`；`4` 題 Hard：`#920` `2399.6`、`#903` `2433.4`、`#913` `2566.6`、`#936` `2583.4`）

### 1.3 模板對齊、`binary-tree/dfs` 紀律與標註密度（`31` 題非 `misc`）

1. **`binary-tree/dfs` 紀律推進至連續 `17/17` 零誤選 & 核心模板高度貼合**：
   - **`binary-tree/dfs` 連續 `17/17`**：[#897 Increasing Order Search Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/897.json#L38-L53) 沿用 [dfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/dfs_1.py)（Inorder）以虛擬頭節點串接右傾 BST 並明確斷開 `node.left = None`；[#938 Range Sum of BST](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/938.json#L38-L48) 沿用 [dfs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/dfs_2.py)（Preorder）於前序進入子樹前執行 BST 值域剪枝，兩題皆精準對位。
   - **高難題與經典變體貼合範例**：[#894](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/894.json) 依左／右奇數子樹切分對齊 `dp/interval_1.py`（與 `#95/#96` 建樹同宗）；[#901](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/901.json)（`standard_1`）、[#907](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/907.json)（`standard_2` 哨兵 `0` + `(mid - left) * (i - mid)` 貢獻法）、[#902](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/902.json)（`dp/digit_1` `dfs(pos, tight, is_num)`）、[#904](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/904.json)（`variable_2`）與 [#930](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/930.json)（`variable_1` `atMost(goal) - atMost(goal - 1)`）、[#911](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/911.json)（`bound_2` 上界二分）、[#919](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/bfs/919.json)（`binary-tree/bfs_1` `CBTInserter`）、[#924](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/924.json) 與 [#928](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/928.json)（`union-find_2` 並已補齊按大小合併 `self.size`！）、[#934](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph-bfs+graph-dfs/934.json)（雙模板組合 `bfs_2` + `dfs_3`）、[#936](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/936.json)（`topo-sort_1` Kahn 逆向拓撲）及 [#935](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/935.json)（將 `state-machine_1` 雙純量推廣為 10 鍵滾動狀態陣列）皆貼合自然。
   - **微瑕定位**：除 [#907](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/907.json#L20-L27) `variableMapping` 殘留舊模板鍵外，另留意 [#931 Minimum Falling Path Sum](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/931.json) 採 `dp/grid_1.py` `O(N^2)` 空間寫法，未來萃取 `dp/grid_2.py`（滾動列）時可一併優化為 `O(N)`。
2. **紅字標註密度再創低檔**：
   - 非 `misc`（`31` 題）平均標註密度再降至 **`0.302`**（較上期 `0.314` 再降，僅次於 `#225–#315`），平均每題 `[MOD/NEW]` 僅 **`4.87` 筆**，`0` 筆過度貼標長函式（`> 0.40` 僅 **`6/31`（`19.4%`）**，全屬 `9–12` 行極短函式：`#939` `6/10 = 0.600`、`#907` `6/12 = 0.500`、`#935` `6/12 = 0.500`、`#920` `5/11 = 0.455`、`#901` `4/9 = 0.444`、`#926` `4/9 = 0.444`；其中 `#939` 於 10 行內對 `set()`、`return` 等細節逐段加註而密度較高，無結構性偏差）。
   - `misc`（`19` 題）平均標註密度為 **`0.355`**（平均 `4.16` 筆），`5/19` 超過 `0.40` 亦全為 `5–11` 行極短解法（`#899` `3/5 = 0.600`、`#910` `5/9 = 0.556`、`#893` `4/8 = 0.500`、`#898` `5/11 = 0.455`、`#896` `4/9 = 0.444`）。

### 1.4 跨里程碑量化趨勢（LC #1–#939）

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
| **LC #890–#939** | **`50`** | **`31`** | **`19` (`38.0%`)** | **`0.302`** | **`4.87`** | **`0`** | **`6` (`19.4%`)** |
| **全庫合計** | **`751`** | **`465`** | **`286` (`38.1%`)** | **`0.346`** | **`5.68`** | **`45`** | **`169` (`36.3%`)** |

---

## 2. 高難度題組深度審查（Rating >= 2200 全 5 題 + 2000–2199 與其餘 Hard）

### 2.1 Rating >= 2200 梯隊全數深度檢驗（`5` 題）

本視窗包含 **`5` 題 `Rating >= 2200`** 高難度題目（`4` 題 Hard、`1` 題 Medium，共 `46` 筆測資），逐行檢驗演算法最優性、數學不變量與驗證器覆蓋：

1. **[#936 Stamping The Sequence](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/936.json#L45-L70)（Rating `2583.4` 本視窗最高分, Hard, `graph/topo-sort_1.py`, 25L, `D=0.16`）**：
   - **逆向拓撲拆解不變量**：將正向前綴覆蓋反轉為「從 `target` 將完全吻合 `stamp` 的視窗還原為萬用字元 `?`」。針對每個合法起點 `i`（`0..n - m`）統計錯配數為 `in_degree[i]` 並建立「目標位置 `pos -> 依賴視窗 i`」的反向邊；凡 `done[pos]` 首次轉為 `True` 即把依賴視窗入度減 1，入度歸零即入隊。由於最多 `n - m + 1` 個視窗各入隊一次，正序反轉 `order[::-1]` 必滿足 `len <= 10 * n` 且必能覆蓋出 `target`（若存在解）。
   - **複雜度與驗證覆蓋**：`time: O(N * M)`、`space: O(N * M)` 精確（`n, m <= 1000`）；`8` 筆測資涵蓋不可解（`TC#2, TC#3, TC#7` 回傳 `[]`）、整串等於印章（`TC#4`）、單字元重複蓋印（`TC#5`）與交疊拆解（`TC#6`），並由新增的 `stampingSequenceTest`（[L1130–L1147](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1130-L1147)）以模擬蓋印驗證任意合法序列（`0.28 ms`）。
2. **[#913 Cat and Mouse](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/913.json#L55-L92)（Rating `2566.6`, Hard, `graph/bfs_1.py`, 36L, `D=0.22`）**：
   - **拓撲逆推博弈著色（Retrograde BFS）**：捨棄會因對稱狀態在超過 `2n` 步才分出勝負而誤判的步數上限記憶化 DFS，直接以 `(m, c, turn)` 建構博弈狀態圖：預先從貓行動出度 `degree[m][c][1]` 扣除洞口 `0`（`1 if 0 in graph[c] else 0`），並將鼠進洞 `(0, i, *)` 設為 `MOUSE_WIN`、貓抓鼠 `(i, i, *)` 設為 `CAT_WIN`（`1 <= i < n`）作多源起點。逆推前驅 `(pm, pc, prev_turn)`（跳過 `pc == 0` 且僅處理尚為 `DRAW` 者）：若 `prev_turn` 可主動走入己方必勝態則立即著色並入隊；否則遞減出度，僅於所有合法走法皆通往必敗態（`degree == 0`）時才標記敗局，最終未著色狀態即屬雙方最佳策略下的環狀平局 `0`。
   - **複雜度與測資**：`time: O(n^3)`、`space: O(n^2)` 精確（緊界 `O(n * E)`，`1.35 ms`）；`8` 筆測資涵蓋標準平局（`TC#0, TC#5`）、老鼠必勝（`TC#1, TC#3, TC#6`）、貓必勝（`TC#2, TC#4`）與著名的 20 節點高難平局圖（`TC#7`，對數種錯判 `2n` 步法的陷阱圖皆可正確輸出 `0`）。
3. **[#903 Valid Permutations for DI Sequence](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/903.json#L37-L56)（Rating `2433.4`, Hard, `dp/linear_2.py`, 18L, `D=0.39`）**：
   - **相對排名滾動 DP + 前後綴優化**：將 `dp[j]` 定義為前 `i + 1` 個元素（等價於 `0..i` 的相對排名）結尾排名為 `j` 的方案數；插入第 `i` 個元素為排名 `j`（原 `>= j` 元素全體 `+1`）後，`'I'` 對應前一位排名 `< j`（左至右前綴和累加 `curr + dp[j - 1]`），`'D'` 對應前一位排名 `>= j`（即原排名 `j..i-1`，右至左後綴和累加 `curr + dp[j]`），將單步轉移由 `O(n^2)` 壓至 `O(n)`。
   - **複雜度與測資**：`time: O(n^2)`、`space: O(n)` 最優（`0.24 ms`）；`10` 筆測資涵蓋長度 1（`TC#1, TC#2`）、全遞增／全遞減（`TC#3, TC#4`）與長度 24 大數取模（`TC#9` `588643010`）。
4. **[#920 Number of Music Playlists](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/920.json#L36-L46)（Rating `2399.6`, Hard, `dp/grid_1.py`, 11L, `D=0.45`）**：
   - **二維組合計數 DP**：`dp[i][j]` 表示長度 `i` 恰含 `j` 首不同歌的清單數，僅初始化 `dp[0][0] = 1`；第 `i` 首可選未播新歌（`dp[i-1][j-1] * (n - j + 1)`）或冷卻窗口外之舊歌（當 `j > k` 時 `dp[i-1][j] * (j - k)`，題設保證 `0 <= k < n <= goal`）。
   - **複雜度與測資評估**：`time: O(goal * n)`、`space: O(goal * n)` 與實作吻合（`1.13 ms`）；`10` 筆測資覆蓋 `k = 0`（`TC#1, TC#3, TC#4`）、`n = goal`（`TC#0, TC#8`）與 `n = 50, goal = 100` 大數取模（`TC#9` `663536800`）。*(註：本解法也可壓為 1D 滾動陣列降空間至 `O(n)`，而數學極限最優解為排容原理搭配快速冪，可達 `O(n log goal)` 時間、 `O(1)` 空間。)*
5. **[#932 Beautiful Array](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/932.json#L35-L47)（Rating `2294.1`, Medium, `misc`, 11L, `D=0.36`）**：
   - **奇偶分離 + 仿射變換分治記憶化**：將奇數（`2x - 1`）全置左側、偶數（`2x`）全置右側使跨半部之和必為奇數（永不等於偶數 `2 * nums[k]`），再利用線性變換保持無三項等差性質遞迴構造；因每層子問題僅出現至多兩種相鄰規模 `(m + 1) // 2` 與 `m // 2`，搭配 `memo` 使總計算量與記憶體成幾何級數收斂。
   - **複雜度與驗證覆蓋**：`time: O(n)`、`space: O(n)` 雙雙最優（`0.81 ms`）；`10` 筆測資涵蓋 `n = 1..8, 10, 50, 100`，並由新增的 `beautifulArrayTest`（[L1108–L1129](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1108-L1129)）對回傳排列逐對檢驗無等差中項落於區間內，支援任意合法排列（包含自底向上迭代位元反轉排序寫法）。

### 2.2 準高難（2000–2199）與其餘 Hard 題組檢驗（`#891, #895, #898, #899, #902, #906, #909, #910, #911, #924, #927, #928`）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與風險深度評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#891](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/891.json) | Sum of Subsequence Widths（`2182.6`, Hard） | `misc`（11L, `0.36`） | 排序後合併極值貢獻 $\sum (nums[i] - nums[n-1-i]) \cdot 2^i \bmod (10^9+7)$，單純量 `p` 遞推 $2^i$ 省去次方陣列；時間 `O(n log n)`、輔助空間 `O(1)`，8 筆測資含重複值、單元素與長度 40 極值交替取模。 | **數學精煉、零瑕疵** |
| [#906](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/906.json) | Super Palindromes（`2140.0`, Hard） | `misc`（22L, `0.36`） | 因 $R < 10^{18} \implies p < 10^9$，分兩趟枚舉 $k \in [1, 99999]$ 構造奇偶長迴文根並在 $p^2 > hi$ 提前中斷；時間 `O(R^{1/4} \log R)`、空間 `O(\log R)`，`TC#4` `[1, 10^18]` 跑 `2e5` 次約 `70 ms` 全數命中。 | **簡潔正確、邊界嚴密** |
| [#910](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/910.json) | Smallest Range II（`2134.5`, Medium） | `misc`（9L, `0.56`） | 排序後枚舉前綴 `+k`／後綴 `-k` 分割點，以 `max(nums[-1] - k, nums[i] + k) - min(nums[0] + k, nums[i+1] - k)` 更新同向極差基準；`O(n log n)` / `O(n)` 精確，8 筆測資含 `n=1`、全同值與大 `k=10`。 | **最優解、無瑕疵** |
| [#898](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/898.json) | Bitwise ORs of Subarrays（`2133.1`, Medium） | `misc`（11L, `0.45`） | 維護前緣集合 `curr`（因 `0 <= arr[i] <= 10^9 < 2^30`，每個前綴鏈最多 31 個不重複子集），逐位元轉移並匯入 `ans`；時間／空間 `O(n * 30)` 精確，8 筆測資含全 0、單元素與 2 次方遞增。 | **經典前緣集合 DP** |
| [#899](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/899.json) | Orderly Queue（`2096.6`, Hard） | `misc`（5L, `0.60`） | 依對稱群性質二分：`k == 1` 枚舉全部 `n` 個循環左移取最小（`O(n^2)`，`n <= 1000`）；`k >= 2` 任意相鄰交換皆可達直接排序（`O(n log n)`）。*(理論極限最優解可用 Booth/Duval 最小表示法將 `k == 1` 降至 `O(n)`。)* | **數學分類嚴密、極簡** |
| [#895](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/895.json) | Maximum Frequency Stack（`2027.9`, Hard） | `misc`（18L, `0.39`） | `freq` 計數表 + 保留低頻複本的 `group[f]` LIFO 桶 + `max_freq` 指標；嚴格 `O(1)` `push`/`pop`、空間 `O(n)`，5 筆 `classCommands` 測資涵蓋交替壓彈與 `10^9` 大數。 | **設計最優、零瑕疵** |
| [#909](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/909.json) | Snakes and Ladders（`2019.5`, Medium） | `graph/bfs_1`（27L, `0.26`） | 牛耕式座標換算 `get_rc` + 逐層 BFS；嚴守「單次擲骰最多觸發一次蛇梯不連鎖」並用 `1`-indexed `visited`；`O(n^2)` 時空最優，8 筆測資含不可達 `-1` 與多階傳送。 | **無權最短路徑典範** |
| [#911](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/911.json) | Online Election（`2000.8`, Medium） | `binary-search/bound_2`（23L, `0.17`） | 預處理每票後 `leaders` 快照（`>=` 使平手歸最近一票），`q(t)` 以上界二分尋首個 `times[mid] > t` 並回傳 `leaders[left - 1]`（題設 `t >= times[0]` 保證 `left >= 1`）；`O(N)` 建表、`O(log N)` 查詢。 | **模板貼合、零瑕疵** |
| [#927](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/927.json) | Three Equal Parts（`1994.4`, Hard） | `misc`（27L, `0.19`） | 三指標錨定第三段尾端零同步比對，`O(n)` / `O(1)` 最優；惟全零測資 `TC#3`/`TC#4` 僅硬寫預期 `[0, n-1]`，**尚缺 `threeEqualPartsTest`**（若別解回傳 `[0, n-2]` 等合法切分會誤判失敗）。 | **演算法最優；P1 補驗證器** |
| [#902](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/902.json) | Numbers At Most N Given Digit Set（`1989.5`, Hard） | `dp/digit_1`（20L, `0.30`） | `dfs(pos, tight, is_num)` 支援前導跳過與上界貼齊，利用題設 `digits` 遞增無 `'0'` 在 `d > limit` 提前 `break`；`O(log n)` 時空最優，8 筆測資含 `n = 10^9`。 | **數位 DP 標準典範** |
| [#928](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/928.json) | Minimize Malware Spread II（`1985.3`, Hard） | `graph/union-find_2`（47L, `0.15`） | 排除 `infected_set` 建立乾淨連通分量（已補齊按大小合併），僅統計恰接觸單一感染源的乾淨分量大小累加；`O(n^2 α(n))` / `O(n)` 嚴密，8 筆測資涵蓋斷橋與平手取小索引。 | **DSU 補 size、零瑕疵** |
| [#924](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/924.json) | Minimize Malware Spread（`1868.9`, Hard） | `graph/union-find_2`（37L, `0.16`） | 同上補齊 `self.size` 按大小合併，僅統計連通分量內恰有 1 個初始感染源之分量大小；`O(n^2 α(n))` / `O(n)` 精確，8 筆測資涵蓋單點全染與多感染源平手。 | **DSU 補 size、零瑕疵** |

---

## 3. `solutions/misc/` 審查、零引用盤點與 `auto_added` 覆蓋率

### 3.1 `#890–#939` 共 `19` 題 `misc` 歸類逐題檢視（`0` 題明確模板錯置）

本視窗 `misc` 佔比由上期 `42.0%` 續降至 **`38.0%`（`19/50`）**，全庫累計 `286/751`（`38.1%`）。經逐題核對現有 `61` 個 Pattern，**`19/19` 皆無明確模板錯置**，詳細清點如下：

- **確定屬 `misc` 之模擬、構造、數學貢獻與獨立設計題（`16` 題）**：
  - **數學／貢獻／組合分治（`6` 題）**：`#891 Sum of Subsequence Widths`（貢獻法）、`#892 Surface Area of 3D Shapes`（立體表面積扣除相鄰面）、`#906 Super Palindromes`（迴文根枚舉）、`#908 Smallest Range I`（極差伸縮上下界）、`#910 Smallest Range II`（排序前綴/後綴分割貪心）、`#932 Beautiful Array`（奇偶仿射分治記憶化）。
  - **陣列／字串邏輯與排序客製化（`9` 題）**：`#890 Find and Replace Pattern`（雙射對映檢查，與同宗 `#205`/`#290` 一致留置 `misc`）、`#896 Monotonic Array`（單趟雙旗標）、`#898 Bitwise ORs of Subarrays`（前緣集合位元單調 DP）、`#899 Orderly Queue`（`k=1` 循環最小 vs `k>=2` 全排序）、`#915 Partition Array into Disjoint Intervals`（前綴最大值追蹤）、`#916 Word Subsets`（最大字元頻率下界彙總）、`#927 Three Equal Parts`（三指標位元比對）、`#929 Unique Email Addresses`（字串正規化雜湊去重）、`#937 Reorder Data in Log Files`（客製多鍵排序）。
  - **設計／迭代器模擬（`1` 題）**：`#900 RLE Iterator`（遊標與剩餘計數狀態追蹤）。
- **邊緣鄰接與新模板演化觀察（`3` 題，現維持 `misc` 完全合理）**：
  1. **[#893 Groups of Special-Equivalent Strings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/893.json)**：計算 `(tuple(sorted(word[0::2])), tuple(sorted(word[1::2])))` 正規化簽名並以 `set` 計數不重複群組；邏輯接近 [hashmap/lookup_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/hashmap/lookup_2.py)（「依規範鍵分組」），惟後者以 `defaultdict(list)` 收集分組清單（如 `#49`, `#609`），本題僅需計數故留 `misc`（同 `#929`）合理。
  2. **[#895 Maximum Frequency Stack](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/895.json)**：採用雙雜湊表與頻率分桶堆疊，與同樣置於 `misc` 的 [#460 LFU Cache](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/460.json) 皆屬「頻率分層結構設計」；因目前 `patterns/design/` 僅收錄 `lru-cache`，留置 `misc` 一致。
  3. **[#912 Sort an Array](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/912.json)**：自實作共用緩衝區歸併排序（Merge Sort）；目前模板庫尚未建立基礎排序家族（亦呼應歷史待辦 `sorting/bucket-sort_1`），若後續收錄基礎排序比較章節可考慮萃取，現階段歸 `misc` 適切。

### 3.2 零引用 Pattern／Variant 盤點與 `auto_added` 覆蓋率

1. **零引用 Pattern（維持僅 `1` 個，原始 `user` 預備模板）**：
   - **`graph/mst`**（含 `mst_1.py` Kruskal、`mst_2.py` Prim）— 免費題庫經典 MST 題主要出現於 `#1135`（付費）與 `#1489`, `#1584`。
2. **零引用 Variant（維持 `6` 支，全為 `user` 變體）**：
   - 來自 `graph/mst`（`2` 支）：`graph/mst_1`, `graph/mst_2`
   - 來自已活化 Pattern（`4` 支）：`dp/number-of-lis_2`（BIT 版）、`graph/dijkstra_2`（限步 Dijkstra）、`interval/max-overlap_2`（Min-Heap 版）、`quick-select/partition_1`（Lomuto 版）
3. **`auto_added` 覆蓋率**：**`24/24`（100%）** `auto_added` Pattern 與 **`40/40`（100%）** `auto_added` Variant 皆有活躍解題實例引用（依規範維持 `origin: "auto_added"`）。

---

## 4. 驗證器審查與 `#940–#995` 前瞻掃描

### 4.1 本視窗驗證器補強覆核與既有缺口追蹤（`validate_solution.py`）

1. **本視窗已補齊之關鍵強化（`5` 項）**：
   - `run_class_commands` 新增 `isinstance(res, TreeNode)` 轉換（[L617–L618](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L617-L618)），順利驗證 `#919 CBTInserter.get_root()`；
   - `advantageShuffleTest` 新增 `all(type(x) is int for x in actual)`（[L1086](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1086)）防呆非整數崩潰與 `bool` 混入；
   - 新增 `sortParityTest`（[L1090–L1098](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1090-L1098)，護航 `#905`）、`sortParity2Test`（[L1099–L1107](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1099-L1107)，護航 `#922`）、`beautifulArrayTest`（[L1108–L1129](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1108-L1129)，護航 `#932`）與 `stampingSequenceTest`（[L1130–L1147](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1130-L1147)，護航 `#936`）。
2. **本視窗與前視窗尚未實作之驗證器缺口（`4` 項）**：
   - **`#927 Three Equal Parts` 缺 `threeEqualPartsTest`**：[927.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/927.json#L115-L142) 全零測資（`[0,0,0]`、`[0,0,0,0,0]`）僅以靜態 `expected: [0, n - 1]` 比對，任意合法 `[i, j]`（如 `[0, 2]`、`[0, 3]`）於全零時應同為有效；
   - **`#888` (`fairCandySwapTest`) 與 `#889` (`constructPrePostTest`) 仍待補齊**，且 `advantageShuffleTest`（[L1088](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1088)）仍僅接受整數 `expected`；
   - **`tree_to_list`（[L302–L317](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L302-L317)）仍缺成環與節點上限防呆**（雖 `#897` 實作安全，但若遇誤連左指標仍會進入無窮迴圈）；
   - **`run_class_commands` `TreeNode` 回傳（[L617](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L617)）建議補充顯式 `methodTreeOutputs` 旗標**，以確保未來若有方法回傳 `None`（空樹）時能準確轉為 `[]` 而非 `None`。
3. **既有安全網待修補項（延續追蹤）**：`rectPointTest`（[L685](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L685), [L699](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L699)）、`weightedPickTest`（[L744](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L744)）、`randomBlacklistTest`（[L763–L765](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L763-L765)）固定容差地板與 `valid_count > 50` 跳檢；`randomFlipTest`（[L708](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L708)）均勻性；`rand10Test`（[L970–L975](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L970-L975)）`bool` 與固定半寬；`deBruijnTest`/`reorganizeStringTest`/`customSortStringTest`（[L1037–L1067](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1037-L1067)）嚴格 `type(...) is int`/`str` 檢查；`linked_to_list`（[L273–L280](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L273-L280)）成環斷言；`treeNodeLookupArgs`（[L920–L922](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L920-L922)）`None` 斷言；補齊 [L808](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L808) 輔助類別／函式排除清單、`try ... finally` 清理 `ns` 注入全域函式，並整合 `devPreview`/`titleZh`/AST `variableMapping` 檢驗。

### 4.2 `#940–#995` 全區題庫前瞻實掃（`56` 題全為免費有 Rating 演算法題）

透過 GraphQL 與 `leetcode_ratings.json` 對 `#940–#995` 共 `56` 個題號進行唯讀實掃，確認 **`0` 題 `paid_only`、`0` 題 Database/Shell、`0` 題無 Rating，全部 `56` 題皆為免費有評分演算法題**（且無 `ListNode` / `QuadNode` / `NaryNode` / `TreeNode` 回傳型別）。依 Python3 簽名與測資判定規範盤點如下：

#### A. P0 必備之多重合法解性質驗證器（`4` 題）

| 優先級 | 題號與題目（難度 / Rating） | 多重合法解特性 | 建議實作規格（`validate_solution.py`） |
| :---: | :--- | :--- | :--- |
| **P0** | **#942 DI String Match**（Easy / `1444.2`） | 允許回傳**任意**滿足 `'I'`/`'D'` 大小關係的 `0..n` 排列（雙指標高低取值 vs 區間反轉等做法） | 新增 **`diStringMatchTest`**：驗證 `isinstance(actual, list)`、`all(type(x) is int for x in actual)`、`sorted(actual) == list(range(len(s) + 1))` 且逐位滿足 `(actual[i] < actual[i+1]) if s[i] == 'I' else (actual[i] > actual[i+1])` |
| **P0** | **#943 Find the Shortest Superstring**（Hard / `2185.5`） | 允許回傳**任意**達成最短長度的超級字串（狀態壓縮 DP 平手路徑或無重疊全排列） | 新增 **`shortestSuperstringTest`**：驗證 `isinstance(actual, str)`、`len(actual) == (expected if type(expected) is int else len(expected))`（兼容整數長度或範例字串）且 `all(w in actual for w in inp["words"])` |
| **P0** | **#969 Pancake Sorting**（Medium / `1590.6`） | 允許回傳**任意**步數 `<= 10 * len(arr)` 且每次反轉前 `k` 項（`1 <= k <= len(arr)`）後能完成升序排序的序列 | 新增 **`pancakeSortTest`**：驗證 `isinstance(actual, list)`、`len(actual) <= 10 * len(arr)`、`all(type(k) is int and 1 <= k <= len(arr) for k in actual)`，並複製 `arr` 依序反轉 `buf[:k]` 後檢查 `buf == sorted(arr)` |
| **P0** | **#984 String Without AAA or BBB**（Medium / `1474.0`） | 允許回傳**任意**含 `a` 個 `'a'`、`b` 個 `'b'` 且不含 `"aaa"`、`"bbb"` 之字串（如 `a=1, b=2` 接受 `"abb"`、`"bab"`、`"bba"`） | 新增 **`strWithout3a3bTest`**：驗證 `isinstance(actual, str)`、`len(actual) == a + b`、`actual.count("a") == a`、`actual.count("b") == b`、`"aaa" not in actual` 且 `"bbb" not in actual` |

#### B. `#940–#995` 既有驗證器支援與題組備忘（`18` 題）

- **無序集合輸出（既有 `unordered: true` 可直接支援，`4` 題）**：
  - `#967 Numbers With Same Consecutive Differences`（`1433.0`）、`#970 Powerful Integers`（`1338.8`）、`#971 Flip Binary Tree To Match Preorder Traversal`（`1786.5`，搭配 `treeInputs: ["root"]`；因題意要求「最少翻轉數」且節點值 `1..n` 唯一，單子節點絕不需翻轉、雙子節點翻轉集合唯一，僅回報順序可變，故 `unordered: true` 即可覆蓋）、`#973 K Closest Points to Origin`（`1213.8`，`list[list[int]]` 可由 `sorted()` 比較）。
- **二元樹輸入與設計類別（既有 `treeInputs` / `classCommands` 可直接支援，`9` 題）**：
  - **二元樹（`8` 題皆只收 `TreeNode` 不回傳 `TreeNode`）**：`#951 Flip Equivalent Binary Trees`（`treeInputs: ["root1", "root2"]`）、`#958 Check Completeness of a Binary Tree`、`#965 Univalued Binary Tree`、`#968 Binary Tree Cameras`（Hard / `2124.1`）、`#979 Distribute Coins in Binary Tree`、`#987 Vertical Order Traversal of a Binary Tree`（Hard / `1676.0`，同 `(row, col)` 須依值升序）、`#988 Smallest String Starting From Leaf`、`#993 Cousins in Binary Tree`。
  - **設計類**：`#981 Time Based Key-Value Store`（`TimeMap`: `__init__`, `set`, `get`，全回傳 `None` / `str`，由現行 `classCommands` 直接支援）。
- **浮點精度與關鍵演算法預警**：
  - **`#963 Minimum Area Rectangle II`（`1990.8`）**：回傳浮點數（誤差容許 `1e-5`，無解為 `0`），現行 `validate_solution.py` [L1153–L1156](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1153-L1156) 已同時支援 `int`/`float` 混合比對 `math.isclose(..., rel_tol=1e-5, abs_tol=1e-5)` 與整數 `0 == 0`。
  - **高難題組預警（`Rating >= 2200` 共 `5` 題）**：`#952 Largest Component Size by Common Factor`（`2272.1`，質因數分解 + DSU，務必使用按大小／秩合併）、`#956 Tallest Billboard`（`2381.5`，差值 DP / Meet-in-the-Middle）、`#960 Delete Columns to Make Sorted III`（`2246.9`，多序列 LIS）、`#964 Least Operators to Express Number`（`2594.1`，進位拆解記憶化 DP）、`#992 Subarrays with K Different Integers`（`2210.4`，`sliding-window/variable_1` `atMost(k) - atMost(k - 1)`）；另留意 `#947`、`#959`、`#990` 將密集考驗 `graph/union-find` 家族，以及 `#980 Unique Paths III` 回溯需保持輸入網格潔淨（`copy.deepcopy` 已護航）。

---

## 5. 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 `#940–#995` 實作前應優先補齊之性質驗證器
1. **預先實作 `#942/#943/#969/#984` 多重合法解性質驗證器（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 依第 4.2.A 節規格新增 **`diStringMatchTest`**（`#942`）、**`shortestSuperstringTest`**（`#943`）、**`pancakeSortTest`**（`#969`）與 **`strWithout3a3bTest`**（`#984`）。
2. **補齊上期／本視窗遺留的多解驗證器與核心防呆（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 補入 **`constructPrePostTest`**（`#889`）、**`fairCandySwapTest`**（`#888`）、**`threeEqualPartsTest`**（`#927` 全零切分）、`advantageShuffleTest` `list` 型 `expected` 相容，以及 `run_class_commands` `methodTreeOutputs` 顯式支援；
   - 為 `tree_to_list`（[L302–L317](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L302-L317)）與 `linked_to_list`（[L273–L280](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L273-L280)）補上成環／節點上限斷言，並補 `treeNodeLookupArgs` `None` 斷言與 [L808](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L808) 排除清單、`try ... finally` 清理 `ns`。

#### P1 — 修復 `#907` AST 衛生與延續模板萃取／歷史遷移
1. **修復本視窗唯一 AST `variableMapping` 錯位**：
   - 更新 [#907](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/907.json#L20-L27) 的 `variableMapping`，將殘留模板鍵 `heights`/`h`/`max_area` 修正為實際變數 `arr`/`num`/`total` 並補上 `MOD`。
   - 將 `variableMapping` AST 存在性、`devPreview` 同步與 `titleZh` 納入 `validate_solution.py` 靜態檢查，杜絕未來同類模板鍵殘留。
2. **延續高價值缺口模板萃取與歷史修復（延續自 `audit_700.md`）**：
   - 萃取 **`prefix-sum/diff-array_1.py`**（收編 `#798`）、**`dp/grid_2.py`**（滾動列優化，可收編 `#576, #688, #741, #799` 與本視窗 **`#931`**）、**`heap/top-k_1.py`**（`#215, #347, #692, #703, #857`）、**`sorting/bucket-sort_1.py`**（`#347, #451`）與 **`design/ring-buffer_1.py`**（`#622, #641`）；
   - 遷移 `#788 -> dp/digit_1.py`、`#650 -> math/prime-gcd_1.py`；修復 `#832`/`#718` 等歷史 `variableMapping` 舊鍵與早期 `binary-tree/dfs`（`#508/#543/#559/#563/#572`）、`#457`、`#377`、`#647` 錯置。

#### P2 — 隨機測試強化與知識庫收尾
1. **驗證器統計容差與型別收緊**：修正 `rectPointTest`/`weightedPickTest`/`randomBlacklistTest` 固定容差地板與 `valid_count > 50` 跳檢、`randomFlipTest` 均勻性、`rand10Test` `bool` 排除與動態容差，以及 `deBruijnTest`/`reorganizeStringTest`/`customSortStringTest` 嚴格型別檢查。
2. **知識庫細節收尾**：修復 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 與 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 歷史文字微瑕；補齊 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) `36` 個 `user` Pattern 空 `devNote` 及 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `11` 處 `TODO`。
