# AlgorithmicDNA 700 題里程碑品質審查報告（LC #1–#889，聚焦 #840–#889）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `700` 題、共 `701` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 890`；`skipped` 累計維持 `189` 題，其中 `#840–#889` **`0` 題跳題**；全庫累計 `139` 題 `paid_only`、`46` 題 `Database`、`4` 題 `Shell`；`failed = {}`）。
- **本視窗統計（LC `#840–#889`）**：共 `50` 題新解（`29` 題非 `misc`、`21` 題 `misc`；難度分布為 `10` 題 Easy、`28` 題 Medium、`12` 題 Hard）；累計 `413` 筆測資（平均每題 `8.26` 筆，範圍 `6–10` 筆）。**`50/50`（100%）皆已收錄於 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json)**（評分範圍 `1181.6–2377.4`、平均 `1720.6`），其中含 **`9` 題 `Rating >= 2200` 高難度題目**（`#854` `2377.4`、`#887` `2376.9`、`#882` `2328.4`、`#862` `2306.8`、`#857` `2259.7`、`#864` `2258.6`、`#850` `2236.0`、`#879` `2204.4`、`#847` `2200.7`）及 **`4` 題 `2000–2199` 準高難度題目**（`#843` `2077.5`、`#871` `2074.4`、`#855` `2067.1`、`#880` `2010.6`），另有 `1` 題 Hard `#878`（`1896.8`）。
- **模板庫規模與活化進展**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。本視窗由 **`#865` 如期正式活化零引用變體 [`binary-tree/lca_2.py`](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/lca_2.py)**，使全庫零引用 Variant 再降至 **`6` 支**、零引用 Pattern 維持僅剩 **`1` 個（`graph/mst`）**；全部 `24/24` 個 `auto_added` Pattern 與 `40/40` 支 `auto_added` Variant 維持 **100% 實戰引用率**（依使用者規範，不建議批次將 `origin: "auto_added"` 轉正為 `"user"`）。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`701/701` 全數 `[PASS]`**（全庫驗證總耗時 `4553.80 ms`，歷史最慢仍為 `#479` `2647.54 ms`、`#488` `966.43 ms`、`#282` `143.79 ms`；本視窗最慢為 `#843` `14.19 ms`、`#866` `5.94 ms`、`#887` `2.47 ms`、`#879` `2.04 ms`，其餘 `46/50` 題皆 `< 2 ms`）；`npx tsc --noEmit` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題與實庫 `700` 題 / `701` 筆完全一致；本次審查嚴格維持對程式碼與資料檔案之唯讀限制，僅寫入本報告 [audit_700.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_700.md)。

> [!NOTE]
> **`audit_650.md` 追蹤落地總結**：
> - **本視窗已兌現項目**：
>   1. **Batch 129 與 `#870` 驗證器如期落地**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已實作 `Master` 類別與 `guessWordTest`（[L183–L198](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L183-L198), [L944–L961](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L944-L961)，護航 `#843`）、`fibonacciSplitTest`（[L1065–L1076](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1065-L1076)，護航 `#842`）與 `advantageShuffleTest`（[L1077–L1085](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1077-L1085)，護航 `#870`）。
>   2. **`binary-tree/lca_2.py` 如期活化 & `binary-tree/dfs` 紀律續保零失誤**：[#865 Smallest Subtree with all the Deepest Nodes](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/lca/865.json) 一對一對齊 `lca_2.py`；[#872 Leaf-Similar Trees](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/872.json) 精準指派至 `dfs_2.py`（Preorder），達成連續 `15/15` 題零誤選。
>   3. **AST `variableMapping` 衛生零失誤**：`#840–#889` 創下 **`50/50`（100%）** 鍵名全數存在於解碼 AST 之紀錄（零模板佔位符殘留）。
> - **仍待處理之本視窗缺口與歷史待辦**：
>   1. **`#888` 與 `#889` 驗證器未補齊（P0/P1）**：[#888](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/888.json) 暫以 `expectedAny` 覆蓋雙解案例（未新增 `fairCandySwapTest`）；[#889](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/889.json) 僅使用 `treeOutput: true` 精確比對，尚缺 `constructPrePostTest`，若遇到將單一子樹掛於右子樹的合法實作會誤判失敗；另有 `advantageShuffleTest` 型別崩潰防呆缺口。
>   2. **既有安全網與歷史模板待辦（延續自 `audit_650.md`）**：`rectPointTest`/`weightedPickTest`/`randomBlacklistTest` 固定容差與 `valid_count > 50` 跳檢、`randomFlipTest` 均勻性、`rand10Test` 容差與 `bool` 型別、`linked_to_list`/`tree_to_list` 成環斷言、`treeNodeLookupArgs` 空指標斷言、[L805](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L805) 排除清單、`try ... finally` 清理 `ns`、`devPreview`/`titleZh` 納入驗證；以及 `#832`/`#718` `variableMapping` 修復、`#788 -> dp/digit_1`、`#798 -> diff-array_1`、`dp/grid_2` / `heap/top-k` / `sorting/bucket-sort_1` / `design/ring-buffer_1` 萃取。

---

## 1. `#840–#889` 品質稽核、評分校準與模板對齊

### 1.1 全庫衛生與 `#840–#889` 靜態檢驗結果

透過唯讀靜態掃描腳本檢驗全庫 `701` 份解題 JSON 與本視窗 `#840–#889`（`50` 份），結果如下：

| 稽核項目 | 全庫 (`701`) | `#840–#889` (`50`) | 實測明細與定位 |
| :--- | :---: | :---: | :--- |
| `validate_solution.py --all` | **701/701 `[PASS]`** | **50/50 `[PASS]`** | 全庫耗時 `4553.80 ms`；視窗內 `46/50` 題 `< 2 ms` |
| `[[core\|` 違規標記 | **`0` 筆** | **`0` 筆** | 完全合規 |
| 標註程式碼欄含 `\|` 拆欄 | **`1` 檔** | **`0` 筆** | 僅歷史題 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L40) 殘留 `Σ\|)` |
| 標註第 3/4 欄中英分離 | **701/701 合規** | **50/50 合規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字 |
| 註解括號截斷 | **`1` 檔** | **`0` 筆** | 僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json) 殘留 `s[right` / `s[left` |
| `variableMapping` 語法與 AST | `626/701` 實存解碼 AST | **50/50 實存解碼 AST** | 本視窗 `0` 違例；全庫餘 75 題歷史舊鍵（含 [832.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/832.json#L19-L24) 與 [718.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/718.json#L21-L24)） |
| `devPreview` 與 `annotatedCode` 同步 | **701/701 同步** | **50/50 同步** | 與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py#L21-L37) `build_dev_preview` 逐行一致 |
| JSON 鍵序、Schema 與無漏欄 | **701/701 合規** | **50/50 合規** | `48` 題採標準鍵序、`2` 題將 `entryPoint` 置於 `variableMapping` 前，欄位完整 |
| Zerotrac `rating` / `"contest"` / `titleZh` | **全合規** | **50/50 合規** | `50/50` 皆與 `leetcode_ratings.json` 完全吻合，`titleZh` 全數繁中化 |

### 1.2 Zerotrac `rating` 與 `contest` 資料校準（`100%` 覆蓋）

逐題比對 [data/leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 與 `#840–#889` 共 `50` 份解題 JSON：
- **校準結果**：`50/50`（**`100%`**）之 `rating`（四捨五入至小數點後一位）與 `contest`（`Weekly Contest 86` 至 `Weekly Contest 98`）與官方 Zerotrac 資料源 **100% 精確一致**，無任何 `null`、空字串或精度誤差；全部 `50` 題 `titleZh` 均已完成繁體中文在地化（如 `#854` 相似度為 K 的字串、`#865` 具有所有最深節點的最小子樹、`#889` 從前序與後序遍歷序列構造二元樹）。
- **評分級距分布（`50` 題）**：
  - `< 1600`：`22` 題（涵蓋全部 `10` 題 Easy `1227.8–1425.4`，及 `12` 題 Medium `1181.6–1590.0`）
  - `1600–1999`：`15` 題（`14` 題 Medium `1648.3–1938.2`，及 `1` 題 Hard：`#878` `1896.8`）
  - `2000–2199`：`4` 題（`2` 題 Medium：`#880` `2010.6`、`#855` `2067.1`；`2` 題 Hard：`#871` `2074.4`、`#843` `2077.5`）
  - **`>= 2200`**：**`9` 題**（全數為 Hard：`#847` `2200.7`、`#879` `2204.4`、`#850` `2236.0`、`#864` `2258.6`、`#857` `2259.7`、`#862` `2306.8`、`#882` `2328.4`、`#887` `2376.9`、`#854` `2377.4`）

### 1.3 模板對齊、活化強化成果與標註紀律（`29` 題非 `misc`）

1. **`binary-tree/lca_2.py` 破冰活化與 `binary-tree/dfs` 紀律連續 `15/15`**：
   - **`binary-tree/lca_2` 正式活化（`0 -> 1`）**：[#865 Smallest Subtree with all the Deepest Nodes](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/lca/865.json#L41-L58) 逐字對齊 [lca_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/lca_2.py)（含函式名 `lcaDeepestLeaves` 與 `(depth, node)` 元組回傳），因與模板完全同構而合理維持 **`0` 筆標註**；[#876 Middle of the Linked List](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/876.json) 同樣完全對齊 [slow-fast_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/linked-list/slow-fast_1.py) `find_middle_node` 而維持 `0` 筆標註。
   - **`binary-tree/dfs` 紀律連續 `15/15` 零誤選**：[#872 Leaf-Similar Trees](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/872.json) 正確指派至 [dfs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/dfs_2.py)（Preorder），直接沿用函式名 `preorder(node, leaves)`，以左至右前序自然收斂葉序列。
   - **其他高貼合度強化範例**：[#841](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/841.json)（`graph/dfs_1` `visited` + `dfs(node)` + `neighbor`）、[#852](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/852.json)（`bound_1` `left, right, mid`）、[#875](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/875.json) 與 [#878](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/878.json)（`solution-space_1` `low, high, is_feasible, left, right, mid`）、[#877](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/877.json#L41-L55)（正確歸入單序列區間 DP [interval_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/interval_2.py) 並將之改寫為由下而上遞推，而非誤選雙字串切分用的 `interval_1.py`）、[#882](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/882.json)（`dijkstra_1` `min_dist, heap, prev_dist, node, next_node, dist`）及 [#889](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/889.json#L43-L61)（`construct_1` `post_idx` + `dfs` 雙閉區間重建）。
2. **紅字標註密度續降與個別過度標註觀察**：
   - 非 `misc`（`29` 題）平均標註密度再降至 **`0.314`**（全期倒數第二低，僅次於 `#225–#315`），平均每題標註數僅 **`4.69` 筆**（創 `audit_315` 以來新低）。
   - 雖然密度 `> 0.40` 者有 **`9/29`（`31.0%`）**，主因為 **`7` 題屬 `9–12` 行極短函式**（如 `#853` `5/9`、`#887` `5/9`、`#879` `5/11`、`#881` `5/11`、`#888` `4/9`、`#844` `5/12`、`#877` `5/12`），僅 `4–5` 筆標註即跨越門檻；另 `#854`（`9/22 = 0.409`）為涵蓋 3 項 BFS 剪枝而略高。
   - **唯一真正的結構性過度標註為 [#868 Binary Gap](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks/868.json#L29-L44)（`bit/tricks_2.py`, `8/13 = 0.615`）**：[tricks_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/bit/tricks_2.py) 核心為 `n &= n - 1` 消除最低位 `1`，而 `#868` 採 `n >>= 1` 逐位右移追蹤位置，致使 `13` 行程式碼中幾乎逐行貼滿 `8` 筆 `[[new|`/`[[mod|` 標記（P2 可精簡初始化標記或改用 `(n & -n).bit_length()` 低位運算）。
   - `misc`（`21` 題）平均標註密度為 **`0.326`**，僅 `3` 題短碼因分母小超過 `0.40`（`#846` `6/14 = 0.429`、`#858` `4/8 = 0.500`、`#869` `2/4 = 0.500`）。

### 1.4 跨里程碑量化趨勢（LC #1–#889）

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
| **LC #840–#889** | **`50`** | **`29`** | **`21` (`42.0%`)** | **`0.314`** | **`4.69`** | **`2`** | **`9` (`31.0%`)** |
| **全庫合計** | **`701`** | **`434`** | **`267` (`38.1%`)** | **`0.350`** | **`5.74`** | **`45`** | **`163` (`37.6%`)** |

---

## 2. 高難度題組深度審查（Rating >= 2200 全 9 題 + 2000–2199 與其餘 Hard）

### 2.1 Rating >= 2200 梯隊全數深度檢驗（`9` 題）

本視窗包含 **`9` 題 `Rating >= 2200`** 高難度題目（全為 Hard，共 `76` 筆測資），逐行檢驗演算法最優性、數學不變量與極端邊界：

1. **[#854 K-Similar Strings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/854.json#L41-L63)（Rating `2377.4` 本視窗最高分, Hard, `graph/bfs_1.py`, 22L, `D=0.41`）**：
   - **剪枝與最優性證明**：以逐層隱式圖 BFS 求最少交換次數，搭配三道關鍵剪枝：(a) 跳過 `node[i] == s2[i]` 定位最左錯位索引 `i`（已對齊前綴永不破壞）；(b) 僅交換 `j > i` 且 `node[j] == s2[i]` 且 `node[j] != s2[j]`（每次交換嚴格消去至少一處錯位）；(c) 若同時滿足 `node[i] == s2[j]` 形成二元互換（2-cycle）則入隊後直接 `break`——依最小環分解定理，任何可抽取的二元互換必存在於某組最優解中，絕不劣化總步數（且因在 `visited` 檢查後仍執行 `break`，即使該狀態曾被更淺層造訪亦安全早停）。
   - **複雜度與測資**：`time: O(S * N^2)`、`space: O(S * N)` 精確（`N <= 20`）；`8` 筆測資涵蓋完全相同（`TC#2, TC#3`）、重複字母錯位（`TC#4, TC#5`）及高長度旋轉重組（`TC#6` 長度 15 需 9 次、`TC#7` 長度 12 需 10 次，`0.48 ms`）。
2. **[#887 Super Egg Drop](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/887.json#L33-L42)（Rating `2376.9`, Hard, `dp/linear_1.py`, 9L, `D=0.56`）**：
   - **反轉狀態 DP 不變量**：將狀態定義為 `dp[e]` = 給定 `moves` 次操作與 `e` 顆蛋最多可確認的樓層數，倒序更新 `dp[e] = dp[e] + dp[e - 1] + 1`（對應蛋破測下方 `dp[e - 1]`、未破測上方 `dp[e]` 與當前測試層 `+1`），並於 `dp[k] >= n` 立刻停機。
   - **複雜度與測資評估**：記載 `time: O(k * m)`（`k >= log n` 時為 `O(k log n)`、固定小 `k` 最壞 `O(k * n^(1/k))`）、`space: O(k)` 數學嚴密；`10` 筆測資涵蓋 `k = 1, n = 10000`（`10000`）、`k = 100, n = 1`（`1`）、`k = 100, n = 10000`（`14`）、`k = 3, n = 10000`（`40`）。*(註：本實作已足夠優雅高效 `2.47 ms`；若論理論極限時間上界，對操作次數 `m` 二分並以遞推計算 $\sum_{i=1}^{\min(k, m)} \binom{m}{i}$ 可再將 `k = 1` 時的 `O(n)` 降為全域 `O(k log n)` / `O(min(k, log n) log n)`。)*
3. **[#882 Reachable Nodes In Subdivided Graph](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dijkstra/882.json)（Rating `2328.4`, Hard, `graph/dijkstra_1.py`, 25L, `D=0.20`）**：
   - **壓縮加權圖與不重覆計數**：將 `cnt` 個細分節點壓縮為邊權 `cnt + 1` 的無向邊，執行帶惰性刪除的 Dijkstra；計算邊上可達細分節點時以 `from_u = max(0, maxMoves - min_dist[u])`（已驗證當 `u` 不可達 `min_dist[u] == math.inf` 時，`max(0, maxMoves - math.inf)` 回傳整數 `0`），並以 `min(cnt, from_u + from_v)` 完美扣除雙向重疊區段。
   - **複雜度與測資**：`time: O((V + E) log V)`、`space: O(V + E)` 最優；`8` 筆測資覆蓋 `maxMoves = 0`（`TC#3`）、不連通圖（`TC#4`）、`cnt = 0`（`TC#5`）、單點無邊（`TC#7`）與交錯細分（`TC#0, TC#1, TC#6`）。
4. **[#862 Shortest Subarray with Sum at Least K](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-queue/standard/862.json)（Rating `2306.8`, Hard, `monotonic-queue/standard_1.py`, 16L, `D=0.25`）**：
   - **前綴和 + 單調遞增雙端佇列不變量**：對負數存在時雙指標失效之本質限制，建構長度 `n + 1` 前綴和，隊首 `cur_sum - prefix[dq[0]] >= k` 彈出（後續右端點必產生更長區間，故安全捨棄），隊尾 `prefix[dq[-1]] >= cur_sum` 彈出（索引更靠左且前綴和不小於當前值，被 `i` 嚴格支配）。
   - **複雜度與測資**：`time: O(n)`、`space: O(n)` 雙雙最優；`10` 筆測資涵蓋全負（`TC#4`）、負數回撤（`TC#2, TC#3, TC#7, TC#9`）、含零元素（`TC#8`）與無解（`TC#1`）。
5. **[#857 Minimum Cost to Hire K Workers](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/857.json)（Rating `2259.7`, Hard, `misc`, 15L, `D=0.33`）**：
   - **比率排序 + 大小為 `k` 最大堆積**：依 `wage[i] / quality[i]` 升序枚舉工資帽 `ratio`，以存負品質的最大堆積淘汰品質最大者，動態維護合格候選中最小的 `k` 份品質總和；即使存在相同分數比率且浮點除法出現 1 ULP 誤差，最後被枚舉之同比率工人必定已納齊所有等比率候選，不影響最優解精度（遠小於 `1e-5` 容差）。
   - **複雜度與測資**：`time: O(n log n)`、`space: O(n)` 最優（若只存排序索引與堆積內 `k` 筆實為 `O(n)`）；`8` 筆測資覆蓋 `k = 1`（`TC#2, TC#6`）、`k = n`（`TC#3`）、同比率平手（`TC#4`）與非整除浮點答案 `30.666666666666668`（`TC#1`）。
6. **[#864 Shortest Path to Get All Keys](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/864.json)（Rating `2258.6`, Hard, `graph/bfs_1.py`, 39L, `D=0.13`）**：
   - **狀態空間擴展 `(r, c, mask)` BFS**：利用鑰匙數 `k <= 6` 性質以位元遮罩記錄已收集鑰匙，允許拿取新鑰匙後回訪既有座標；遇鎖 `'A'..'F'` 驗算位元、遇鑰匙 `'a'..'f'` 檢查 `next_mask == all_keys` 立刻早停回傳 `steps + 1`（題目保證 `k >= 1` 故必在收集最後一把鑰匙時命中）。
   - **複雜度與測資**：`time: O(m * n * 2^k)`、`space: O(m * n * 2^k)` 最優；`8` 筆測資涵蓋鑰匙上鎖死局（`TC#2, TC#6`）、回頭取鑰匙（`TC#0, TC#1, TC#4, TC#5`）與即時早停（`TC#3, TC#7`）。*(微註：目前測資最多僅含 3 把鑰匙 `a..c`，P2 可補 1 筆含 5–6 把鑰匙之折返網格強化壓測。)*
7. **[#850 Rectangle Area II](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/merge/850.json#L40-L71)（Rating `2236.0`, Hard, `interval/merge_1.py`, 30L, `D=0.20`）**：
   - **垂直掃描線 + 活躍區間合併**：將矩形拆解為 `(x1, 1, y1, y2)` 與 `(x2, -1, y1, y2)` 事件，每次於 `x > prev_x and active` 先結算 `[prev_x, x]` 垂直條帶面積再更新 `active`（使同 `x` 的進出事件正確批次處理，且 `merge.append([interval[0], interval[1]])` 保護 `active` 元組不被原地改寫、確保重複矩形精確配對移除）。
   - **複雜度與測資評估**：`time: O(N^2 log N)`、`space: O(N)` 與實作完全吻合（於 `N <= 200` 僅耗時 `0.35 ms`）；`8` 筆測資涵蓋完全重疊矩形（`TC#2`）、相鄰接壤（`TC#5`）與 `10^9` 大座標取模溢位檢驗（`TC#1` `49`、`TC#6` `875000049`）。*(註：理論漸近最優解為座標離散化搭配線段樹計數掃描線，可將時間進一步降至 `O(N log N)`。)*
8. **[#879 Profitable Schemes](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/879.json)（Rating `2204.4`, Hard, `dp/knapsack_2.py`, 11L, `D=0.45`）**：
   - **截斷利潤維度二維 0-1 背包**：將所有 `>= minProfit` 利潤統一截斷收斂至索引 `minProfit`，`j` 由 `n` 倒序至 `g`、`k` 由 `minProfit` 倒序至 `0` 轉移；因題目約束 `group[i] >= 1`（`j - g < j`），即使某工作 `profit[i] == 0`（如 `TC#3`）讀取的 `dp[j - g][k]` 仍嚴格來自上一輪物品，絕無同輪重複累加之隱患。
   - **複雜度與測資**：`time: O(len(group) * n * minProfit)`、`space: O(n * minProfit)` 最優；`8` 筆測資覆蓋 `minProfit = 0`（`TC#2` 含空方案共 `8` 組）、`profit = 0` 工作（`TC#3`）、超額人數（`TC#6`）與 `n = 40` 大數取模（`TC#7` `359678594`）。
9. **[#847 Shortest Path Visiting All Nodes](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/847.json)（Rating `2200.7`, Hard, `graph/bfs_1.py`, 21L, `D=0.29`）**：
   - **多源狀態壓縮 BFS**：特判 `n == 1` 回傳 `0` 後，將所有 `(i, 1 << i)` 同時推入 `visited` 與 `queue` 展開逐層 BFS，首次使 `next_mask == (1 << n) - 1` 即為全局最短路徑；`time: O(n^2 * 2^n)`（緊界 `O((n + E) * 2^n)`）、`space: O(n * 2^n)` 皆屬最優，`8` 筆測資覆蓋單節點（`TC#2`）、星狀圖、環狀圖與鏈狀圖。

### 2.2 準高難（2000–2199）與其餘關鍵題組檢驗（`#843, #871, #855, #880, #878` 等）

| 題號 | 題目（Rating / 難度） | 歸屬（行數／密度） | 演算法、複雜度、邊界與風險深度評估 | 結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#843](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/843.json) | Guess the Word（`2077.5`, Hard） | `misc`（12L, `0.25`） | 確定性 **Minimax 候選桶極小化** 策略，每輪選出最大分桶最小的單字呼叫 `master.guess`，依回傳匹配數過濾；實測全 6 筆測資皆命中（20 個高相似度 `aaa...` 詞僅需 `5/10` 次、50 詞 `9/10` 次、100 詞 `9/10` 次）。複雜度 `O(g * n^2)` / `O(n)` 精確。 | **確定性最優、零瑕疵** |
| [#871](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/871.json) | Minimum Number of Refueling Stops（`2074.4`, Hard） | `misc`（14L, `0.36`） | **反悔貪婪 + 最大堆積** 搭配尾端哨兵 `[target, 0]` 統一達陣檢查；時間 `O(n log n)`、空間 `O(n)` 優於 `O(n^2)` DP，8 筆測資含 `10^9` 距離與無解 `-1`。 | **最優解、結構極簡** |
| [#855](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/855.json) | Exam Room（`2067.1`, Medium） | `misc`（24L, `0.25`） | 有序列表搭配 `bisect_left` / `insort` 與嚴格 `>` 平手決策，支援 `n <= 10^9`；單次操作 `O(m)`（`k` 次共 `O(k^2)`，`k <= 10^4` 完全安全；高頻極限最優解為區間最大堆積＋延遲刪除 `O(log m)`）。 | **簡潔正確、合規通過** |
| [#880](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/880.json) | Decoded String at Index（`2010.6`, Medium） | `misc`（17L, `0.35`） | 正向累加總長度 `size` + 逆向 `k %= size` 摺疊回推，遇 `k == 0 and ch.isalpha()` 立刻返回（無須構造 `2^63` 字串）；時間 `O(n)`、空間 `O(1)` 雙雙最優（9 筆測資含長數字倍增 `k = 10^9`）。 | **數學嚴密、漸近最優** |
| [#878](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/878.json) | Nth Magical Number（`1896.8`, Hard） | `binary-search/solution-space_1`（16L, `0.25`） | 排容原理 `mid // a + mid // b - mid // lcm >= n` 搭配值域 `[min(a, b), n * min(a, b)]` 二分搜尋；時間 `O(log(n * min(a, b)))`、空間 `O(1)` 正確（9 筆測資涵蓋 `a == b`、`n = 10^9` 取模 `999720007` 與 `999860007`）。 | **模板貼合、零瑕疵** |
| [#841](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/841.json) | Keys and Rooms（`1412.3`, Medium） | `graph/dfs_1`（10L, `0.30`） | 邏輯精簡正確，惟題目規模上限 `n <= 1000`，若遇到長鏈狀有向圖將貼近 Python 預設遞迴深度 `1000` 上限（同 `#802`, `#834` 列 P2 遞迴防護備忘）。 | **演算法正確；P2 留意遞迴深度** |

---

## 3. `solutions/misc/` 審查、零引用盤點與 `auto_added` 覆蓋率

### 3.1 `#840–#889` 共 `21` 題 `misc` 歸類逐題檢視（`0` 題明確模板錯置）

本視窗 `misc` 佔比由上期 `48.0%` 降至 **`42.0%`（`21/50`）**，全庫累計 `267/701`（`38.1%`）。經逐題核對現有 `61` 個 Pattern，**`21/21` 皆無明確遺漏之既有演算法骨幹錯置**，唯其中 `2` 題可作為數論邊緣可選候選、`1` 題強化未來堆積模板萃取證據：

- **確定屬 `misc` 之模擬、構造、貪心與雙端／數學技巧（`17` 題）**：
  - 網格／幾何／模擬類（`5` 題）：`#840 Magic Squares In Grid`（3×3 幻方中心為 5 剪枝）、`#874 Walking Robot Simulation`、`#883 Projection Area of 3D Shapes`、`#885 Spiral Matrix III`、`#867 Transpose Matrix`。
  - 貪心／字串／陣列邏輯（`10` 題）：`#845 Longest Mountain in Array`（山峰向兩側擴展，非收斂亦非原地快慢寫入）、`#846 Hand of Straights`（排序鍵頻率貪心）、`#848 Shifting Letters`（單趟後綴和，依 `audit_650` 共識維持 `misc` 不強套 `NumArray` 或差分）、`#849 Maximize Distance to Closest Person`、`#859 Buddy Strings`、`#860 Lemonade Change`、`#861 Score After Flipping Matrix`、`#869 Reordered Power of 2`、`#880 Decoded String at Index`、`#884 Uncommon Words from Two Sentences`。
  - 互動極小化極大與特殊設計（`2` 題）：`#843 Guess the Word`、`#855 Exam Room`。
- **數論邊緣可選候選（`2` 題，歸類 `misc` 亦屬合理，供 P2 參考）**：
  - **[#866 Prime Palindrome](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/866.json)**：演算法由「偶數長迴文必為 11 倍數 + 奇數長迴文根枚舉」結合 `6k ± 1` 質數判定 `is_prime(x)` 構成，核心結構與 [math/prime-gcd_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/math/prime-gcd_1.py) 高度重疊（現置 `misc`，與尚未遷入 `prime-gcd` 的 `#650` 一致）。
  - **[#858 Mirror Reflection](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/858.json)**：核心為鏡面展開幾何推導，後半段使用 `math.gcd(p, q)` 約分判奇偶（同類型之 `#365` 目前歸於 `math/prime-gcd_2.py`）。
- **堆積家族演化觀察（`2` 題）**：
  - **[#857 Minimum Cost to Hire K Workers](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/857.json)** 以大小為 `k` 之最大堆積動態淘汰最大元素，在目前 `patterns/heap/` 僅涵蓋 `k-way-merge` 與 `two-heaps` 下維持 `misc` 正確，且為延續待辦 **`heap/top-k`**（`#215, #347, #692, #703`）提供又一強力高難實戰案例；**[ #871 Minimum Number of Refueling Stops](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/871.json)** 則屬「反悔貪婪（Regret Greedy + Max-Heap）」，與 `#630` 同系維持 `misc`。

### 3.2 零引用 Pattern／Variant 盤點與 `auto_added` 覆蓋率

受惠於 `#865` 正式活化 `binary-tree/lca_2.py`，全庫零引用資源進一步收斂：
1. **零引用 Pattern（維持僅 `1` 個，原始 `user` 預備模板）**：
   - **`graph/mst`**（含 `mst_1.py` Kruskal、`mst_2.py` Prim）— 免費題庫標準 MST 題主要位於中後期（`#1584`, `#1489`）。
2. **零引用 Variant（共 `6` 支，較上期 `7` 支再減 `1` 支，全為 `user` 變體）**：
   - 來自 `graph/mst`（`2` 支）：`graph/mst_1`, `graph/mst_2`
   - 來自已活化 Pattern（`4` 支）：`dp/number-of-lis_2`（BIT 版）、`graph/dijkstra_2`（限步 Dijkstra）、`interval/max-overlap_2`（Min-Heap 版）、`quick-select/partition_1`（Lomuto 版）
3. **`auto_added` 覆蓋率**：**`24/24`（100%）** `auto_added` Pattern 與 **`40/40`（100%）** `auto_added` Variant 皆有活躍解題實例引用（依規範維持 `origin: "auto_added"`，不建議批次轉正為 `"user"`）。

---

## 4. 驗證器審查與 `#890–#950` 前瞻掃描

### 4.1 `#840–#889` 新增驗證器覆核與安全網缺口（`validate_solution.py`）

逐行審查本視窗於 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 新增之 `3` 套驗證器與既有待補清單：

1. **`Master` + `guessWordTest`（[L183–L198](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L183-L198), [L944–L961](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L944-L961)，護航 `#843`）**：
   - 正確先複製 `set(wordlist)` 防篡改、傳入 `copy.deepcopy(inp["words"])`，並驗算 `_master.found` 與 `_master.calls <= _master.allowed_guesses`。*(微註：`Master`、`Employee`、`NestedInteger`、`QuadNode`、`NaryNode`、`DoublyChildNode` 仍未列入 [L805](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L805) 備援排除清單；僅依賴 `getattr(v, "__module__", None) is None` 過濾。)*
2. **`fibonacciSplitTest`（[L1065–L1076](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1065-L1076)，護航 `#842`）**：
   - 嚴格檢驗 `isinstance(actual, list)`、`len(actual) >= 3`、`not isinstance(x, bool)`、`0 <= x < (1 << 31)`、費氏遞迴及 `"".join(str(x) for x in actual) == _num`（同步封堵前導零與切分錯位），邏輯無懈可擊。
3. **`advantageShuffleTest`（[L1077–L1085](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1077-L1085)，護航 `#870`）— 發現 `2` 處邊界缺口**：
   - **未捕捉型別錯誤與 `bool` 混淆**：該區塊位於 `try ... except`（[L945–L1007](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L945-L1007)）之外，若被測解題回傳 `[None, ...]` 或混雜非整數型別，`sorted(actual)`（[L1083](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1083)）將直接拋出未捕捉 `TypeError` 中斷整批測試；且未檢查 `all(type(x) is int for x in actual)`，Python 會令 `[True, False]` 通過 `sorted([0, 1])` 比對。
   - **隱含強制 `expected` 為整數**：`sum(...) == expected`（[L1084](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1084)）假設 `expected` 必為最大優勢場數 `int`，若未來測資於 `expected` 填入示範排列 `list`（如官方範例 `[2,11,7,15]`）將靜默比對失敗；建議兼容 `isinstance(expected, list)` 自動換算目標優勢數。
4. **本視窗遺留未實作的 `2` 項多重解判定器（`#888`, `#889`）**：
   - **[#889 Construct Binary Tree...](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/889.json)** 僅啟用 `treeOutput: true` 精確比對，尚無 **`constructPrePostTest`**（驗算無環節點數與 `preorder`/`postorder` 序列吻合），導致將單子樹掛於右側之等價合法解法會誤判 `[FAIL]`。
   - **[#888 Fair Candy Swap](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/888.json)** 暫用 `expectedAny` 覆蓋多解（已實測現有 8 筆測資各合法對皆已完整列出），長遠仍建議補入 **`fairCandySwapTest`** 以免新增測資漏列等價解。
5. **既有安全網待修補項（延續追蹤）**：`rectPointTest`（[L682](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L682), [L696](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L696)）、`weightedPickTest`（[L741](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L741)）、`randomBlacklistTest`（[L760–L762](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L760-L762)）固定容差地板與 `valid_count > 50` 跳檢；`randomFlipTest`（[L705](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L705)）均勻性；`rand10Test`（[L967–L972](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L967-L972)）`bool` 與固定半寬；`deBruijnTest`/`reorganizeStringTest`/`customSortStringTest`（[L1034–L1064](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1034-L1064)）參數防呆；`linked_to_list`（[L273–L280](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L273-L280)）成環斷言；`tree_to_list`（[L302–L317](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L302-L317)）成環與節點上限防呆；`treeNodeLookupArgs`（[L917–L919](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L917-L919)）`None` 斷言；`try ... finally` 清理 `ns`；[L1091–L1101](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1091-L1101) `bool` 排除；以及整合 `devPreview`/`titleZh` 同步檢驗。

### 4.2 `#890–#950` 全區題庫前瞻實掃（`61` 題全為免費演算法題）

透過 `fetch_problem.py` 對 `#890–#950` 共 `61` 個題號進行唯讀實掃，確認 **`0` 題 `paid_only`、`0` 題 Database/Shell，全部 `61` 題皆為免費演算法題**。逐題核對 Python3 函式簽名與測資判定規範，關鍵阻塞點與需提前備妥之驗證器如下：

#### A. P0 必備之設計類回傳擴充與多重合法解驗證器（共 `8` 題，含硬阻塞 `#919`）

| 優先級 | 題號與題目（難度 / Rating） | 癥結與特殊介面／多重合法解特性 | 建議實作規格（`validate_solution.py`） |
| :---: | :--- | :--- | :--- |
| **P0 (硬阻塞!)** | **#919 Complete Binary Tree Inserter**（Medium / `1690.9`） | 設計類 `CBTInserter` 除建構子傳入 `TreeNode`（可由 `constructorTreeArgs: [0]` 支援）外，**`get_root()` 方法直接回傳 `TreeNode`**！現行 `run_class_commands`（[L616](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L616)）未轉換方法回傳的 `TreeNode`，將導致回傳物件與預期陣列 `[1,2,3,4]` 永遠不相等 | 於 `run_class_commands` 新增 `methodTreeOutputs` 支援（或自動將 `isinstance(res, TreeNode)` / `cmd in method_tree_outputs` 經 `tree_to_list(res)` 轉為層序陣列；需同時檢驗 `None` 空樹與防成環） |
| **P0** | **#905 Sort Array By Parity**（Easy / `1178.5`） | 允許回傳**任意**偶數在前、奇數在後的排列（雙指標原地交換 vs 新建串列 vs 排序將產出相異排列） | 新增 **`sortParityTest`**：驗證 `isinstance(actual, list)`、`all(type(x) is int for x in actual)`、`sorted(actual) == sorted(nums)` 且不存在奇數出現在偶數之前 |
| **P0** | **#922 Sort Array By Parity II**（Easy / `1173.5`） | 允許回傳**任意**奇偶索引與數值奇偶性對齊的排列 | 新增 **`sortParity2Test`**：驗證 `all(type(x) is int for x in actual)`、`sorted(actual) == sorted(nums)` 且 `all(v % 2 == i % 2 for i, v in enumerate(actual))` |
| **P0** | **#932 Beautiful Array**（Medium / `2294.1`） | 允許回傳**任意**不含三項等差數列之 `1..n` 排列（分治奇偶先後或 DP 構造會產出完全不同排列） | 新增 **`beautifulArrayTest`**：驗證 `sorted(actual) == list(range(1, n + 1))`；並建立值域索引表檢查所有同奇偶索引對 `(i, j)`（`i < j`），確認平均值 `(actual[i] + actual[j]) // 2` 的索引不在 `(i, j)` 區間內（`O(n^2)`，`n <= 1000` 極快） |
| **P0** | **#936 Stamping The Sequence**（Hard / `2583.4`） | 允許回傳**任意**步數 `<= 10 * len(target)` 且可蓋印出 `target` 的索引順序（左右掃描順序或拓撲佇列順序皆異） | 新增 **`stampingSequenceTest`**：當 `expected == []` 時驗算 `actual == []`；否則檢驗 `isinstance(actual, list)`、`len(actual) <= 10 * len(target)`、索引皆為有效整數 `0 <= idx <= len(target) - len(stamp)`，並依序模擬蓋印驗證最終等於 `target` |
| **P0** | **#942 DI String Match**（Easy / `1444.2`） | 允許回傳**任意**滿足升降規則的 `0..n` 排列 | 新增 **`diStringMatchTest`**：驗證 `sorted(actual) == list(range(len(s) + 1))` 且逐位滿足 `(actual[i] < actual[i+1]) if s[i] == 'I' else (actual[i] > actual[i+1])` |
| **P0** | **#943 Find the Shortest Superstring**（Hard / `2185.5`） | 允許回傳**任意**達成最短長度的超級字串（狀態壓縮 DP 路徑回溯平手將產出不同拼接串） | 新增 **`shortestSuperstringTest`**：驗證 `isinstance(actual, str)`、`len(actual) == expected_len`（支援 `expected` 給整數長度或範例字串）且 `all(w in actual for w in inp["words"])` |
| **P1** | **#927 Three Equal Parts**（Hard / `1994.4`） | 非全零輸入解唯一，但**全零輸入（如 `[0, 0, 0, 0]`）允許任意合法 `[i, j]` 切分** | 新增 **`threeEqualPartsTest`**（或對全零測資使用）：無解驗 `[-1, -1]`；否則驗 `0 <= i`、`i + 1 < j < len(arr)` 且三段去除前導零後之位元序列完全相等 |

#### B. `#890–#950` 既有驗證器支援與資料特性備忘（`13` 題）

- **設計類 (`classCommands: true`，方法皆回傳 `int`)**：`#895 Maximum Frequency Stack`、`#900 RLE Iterator`、`#901 Online Stock Span`、`#911 Online Election`、`#933 Number of Recent Calls` — 五題皆可由現行 `classCommands` 直接支援。
- **樹與無序輸出**：
  - `#894 All Possible Full Binary Trees`（`treeArrayOutput: true` + `unordered: true`）、`#897 Increasing Order Search Tree`（`treeInputs` + `treeOutput` — **務必先為 `tree_to_list` 補成環防呆**，避免忘清 `node.left = None` 造成無窮迴圈）、`#938 Range Sum of BST`（`treeInputs: ["root"]`）；
  - `#890 Find and Replace Pattern`、`#916 Word Subsets`（兩題皆標記 `unordered: true`）。
- **Rating 缺值預警（`#912 Sort an Array`）**：
  - 經實掃確認 **`#912 Sort an Array`** 非競賽題，在 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 中 `rating` 為 **`null`**（`contest` 亦無），屬本區間唯一無 Rating 題目；`#912` JSON 應依既有 Schema 規範略去或設為 `null`（且 `contest` 鍵必須省略，以符合 [validate_solution.py L504](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L504) 檢驗），並以自實作 `O(n log n)` 排序（如 Merge Sort / Heap Sort）應對禁用內建排序之限制。
- **高難題組預警（`Rating >= 2200` 共 `5` 題）**：`#903 Valid Permutations for DI Sequence`（`2433.4`）、`#913 Cat and Mouse`（`2566.6`，拓撲逆推博弈，需注意 `catMouseGame(graph)` 狀態對稱性與和局判定）、`#920 Number of Music Playlists`（`2399.6`）、`#932 Beautiful Array`（`2294.1`）、`#936 Stamping The Sequence`（`2583.4`）。

---

## 5. 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 `#890–#950` 實作前必須先行補齊之驗證器與缺口修復
1. **優先修補 `#919` 硬阻塞與 `#888`/`#889`/`#870` 驗證器（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 為 `run_class_commands`（[L616](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L616)）補上 `TreeNode` 回傳轉換（`methodTreeOutputs` / `isinstance(res, TreeNode)`），打通 `#919 CBTInserter.get_root()`；
   - 修補 `advantageShuffleTest`（[L1077–L1085](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L1077-L1085)）：補入 `all(type(x) is int for x in actual)` 避免 `sorted()` 未捕捉 `TypeError` 與 `bool` 混入，並兼容 `expected` 為示範串列或整數；
   - 補齊本視窗遺留之 **`constructPrePostTest`**（支援 `#889` 雙側合法建樹）與 **`fairCandySwapTest`**（支援 `#888`）。
2. **預先實作 `#905–#943` 多重合法解性質驗證器與安全網（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 依序新增 **`sortParityTest`**（`#905`）、**`sortParity2Test`**（`#922`）、**`threeEqualPartsTest`**（`#927` 全零切分）、**`beautifulArrayTest`**（`#932`）、**`stampingSequenceTest`**（`#936`）、**`diStringMatchTest`**（`#942`）與 **`shortestSuperstringTest`**（`#943`）；
   - 為 `tree_to_list`（[L302–L317](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L302-L317)，護航 `#897`）與 `linked_to_list`（[L273–L280](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L273-L280)）補入成環／節點上限斷言，並補 `treeNodeLookupArgs` `None` 斷言；
   - 一併清理既有安全網：移除隨機統計固定容差地板、補 `valid_count > 50` 與 `randomFlipTest` 均勻性、`type(...) is int` 嚴格檢查、`deBruijnTest`/`reorganizeStringTest`/`customSortStringTest` 防呆、補齊 [L805](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L805) 排除清單、`try ... finally` 清理 `ns`，以及納入 `devPreview`/`titleZh` 與 `variableMapping` AST 檢驗。

#### P1 — 延續模板建置、遷移與歷史衛生修復
1. **萃取高價值缺口模板與收編既有實例（延續自 `audit_650.md`）**：
   - 正式建置 **`prefix-sum/diff-array_1.py`**（收編 `#798`，對齊前端 `difference-array.ts` 與後續 `#1094`, `#1109`）；
   - 正式萃取 **`dp/grid_2.py`**（滾動列／k-step 網格 DP，收編 `#576, #688, #741, #799`）、**`heap/top-k_1.py`**（收編 `#215, #347, #692, #703` 與本視窗 **`#857`**）、**`sorting/bucket-sort_1.py`**（`#347, #451`）、**`design/ring-buffer_1.py`**（`#622, #641`）；
   - 將 `#788` 遷移至 `dp/digit_1.py`、`#650` 收編至 `math/prime-gcd_1.py`。
2. **歷史錯置與 `variableMapping` 舊鍵修復**：
   - 修復 [832.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/832.json#L19-L24)（`height`/`ans` -> `row`/`image`）與 [718.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/718.json#L21-L24)（`s1`/`s2`）等歷史 AST 未命中鍵；
   - 修正早期 `binary-tree/dfs` 錯置（`#508/#543/#559/#563 -> dfs_3.py`、`#572 -> dfs_2.py`）、`#457 -> slow-fast_2.py`、`#377 -> knapsack_3.py` 及 `#647 summary` 錯引。

#### P2 — 遞迴深度強固、標註精簡與知識庫收尾
1. **遞迴深度與結構細節強化**：
   - 為 [#841](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/841.json)（`n <= 1000`）、[#802](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/topo-sort/802.json)（`n <= 10^4`）與 [#834](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/dfs/834.json)（`n <= 3 * 10^4`）補上 `sys.setrecursionlimit` 或改寫迭代式走訪，並為 [union-find_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_1.py) / [union-find_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_2.py) 統一補入按大小合併（或校準 `#684, #685, #765, #839` 複雜度）；
   - 精簡 [#868](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks/868.json#L29-L44)（`8/13 = 0.615`）逐行初始化標記，或評估將 `#866` / `#858` 隨 `#650` 一併歸入 `math/prime-gcd`；可為 `#864` 補入 1 筆 5–6 把鑰匙之折返網格測資。
2. **知識庫與歷史文本微瑕收尾**：
   - 修復歷史文字微瑕（[242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L40) 拆欄、[76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json) 截斷）；補齊 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) `36` 個 `user` Pattern 空 `devNote` 及 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `11` 處 `TODO`。
