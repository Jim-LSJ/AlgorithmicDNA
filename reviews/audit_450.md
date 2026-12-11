# AlgorithmicDNA 450 題里程碑品質審查報告（LC #1–#581，聚焦 #507–#581）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `450` 題、共 `451` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 582`；`skipped` 累計 `131` 題，其中 `#507–#581` 新增 `25` 題跳題，包含 `13` 題 `paid_only`：`#510, #527, #531, #533, #536, #544, #545, #548, #549, #555, #562, #568, #573` 與 `12` 題 `non_algorithm:Database`：`#511, #512, #534, #550, #569, #570, #571, #574, #577, #578, #579, #580`；全庫累計 `102` 題 `paid_only`、`25` 題 `Database`、`4` 題 `Shell`；`failed = {}`）。
- **本視窗統計（LC `#507–#581`）**：共 `50` 題新解（`26` 題非 `misc`、`24` 題 `misc`；依難度分布為 `15` 題 Easy、`30` 題 Medium、`5` 題 Hard）；累計 `375` 筆測資（平均每題 `7.50` 筆，範圍 `4–12` 筆）。[leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 未收錄 `#507–#581` 任何題目，故 `rating` 皆為 `null`。
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。本視窗新增 `1` 支變體 [knapsack_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_3.py)（`auto_added`），並一口氣活化 `3` 支長期零引用既有模板（`palindrome/standard_3.py`、`prefix-sum/subarray-sum_1.py`、`graph/union-find_1.py`），使零引用 Pattern 收斂至 **`3` 個**、零引用 Variant 收斂至 **`13` 支**。依使用者偏好，所有 `origin: "auto_added"` 項目維持現狀，本報告不提出轉正建議。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`451/451` 全數 `[PASS]`（全庫總耗時 `4011.27 ms`，其中歷史題 `#479` 佔 `2568.52 ms`、`#488` 佔 `909.54 ms`，本視窗最慢為 `#526` `35.75 ms`）；`npx tsc --noEmit` 零錯誤通過；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題統計與實庫一致（`450` 題 / `451` 份解題 JSON / `131` 題跳題 / `61` Pattern）；全庫嚴格維持唯讀審查，僅寫入本報告 [audit_450.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_450.md)。

> [!NOTE]
> **`audit_400.md` 追蹤落地總結**：
> - **已落地項目**：
>   1. **4 大新驗證器介面全部實裝完成**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已於本視窗如期補上 `list_to_quad_tree` / `quadTreeInputs`（`#558`）、`randomFlipTest`（`#519`）、`weightedPickTest`（`#528`）與 `codecUrlRoundTrip`（`#535`）。
>   2. **預告之 3 支零引用模板與計數背包變體全數落地**：`palindrome/standard_3.py`（`#516`）、`prefix-sum/subarray-sum_1.py`（`#523, #525, #560`）、`graph/union-find_1.py`（`#547`）均順利活化，且已新增 `dp/knapsack_3.py` 精準接住 `#518 Coin Change II`。
> - **仍待處理之歷史待辦（延續自 `audit_400.md`）**：
>   1. [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 第 49、59 行註解尾端 `s[right` / `s[left` 截斷未修；
>   2. [457.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/457.json#L18) 仍指向 `slow-fast_1.py`（應改為 `slow-fast_2.py`）；[486.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/486.json#L21) 仍於 `interval_2.py` 下採由下而上 2D DP；
>   3. [347.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/347.json) + [451.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/451.json) 尚未升格為 `sorting/bucket-sort`；
>   4. [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 尚未補上 `devPreview` 同步檢查、完整 `REQUIRED_FIELDS`、`try ... finally` 清理注入函式、擴充輔助名稱排除清單，以及 `rand10Test` / `rectPointTest` 嚴謹度修補；
>   5. [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L853-L872) 中 `array/cyclic-sort` 與 `graph/dfs` 的 `devNote` 及 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 剩餘 `*(TODO)*` 區段仍待補齊。

---

## 1. 全庫衛生與驗證器深度檢查（451/451）

### 1.1 全庫靜態品質稽核結果

以獨立唯讀掃描腳本檢查全庫 `451` 份解題 JSON、前端類別映射與圖資，結果如下：

| 稽核項目 | 檢查範圍 | 實測結果 | 備註與細節 |
| :--- | :---: | :---: | :--- |
| `validate_solution.py --all` | 451 份 | **451/451 `[PASS]`** | 編譯、執行與 Schema 檢驗全數通過（總耗時 `4.01 s`） |
| `[[core|` 違規標記 | 451 份 | **`0` 筆** | `#507–#581` 全數合規 |
| `"contest"` 鍵／空值殘留 | 451 份 | **`0` 筆** | 全庫 `0` 檔包含 `"contest"` 鍵 |
| 非識別字 `variableMapping` 鍵名 | 451 份 | **`0` 筆** | 全數符合 `VAR_KEY_RE` |
| 純英文 `variableMapping` 說明 | 451 份 | **`0` 筆** | 全數含有漢字（`CJK_RE`） |
| 標註第 3/4 欄中英分離 | 451 份 | **`0` 筆違規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字 |
| `devPreview` 與 `annotatedCode` 同步 | 451 份 | **451/451 同步** | 依 `generate_index.py` `build_dev_preview` 比對完全一致 |
| `summary` / `officialTags` / `complexity` | 451 份 | **451/451 合規** | `summary` 100% 含漢字；`officialTags` 與 `complexity` 皆非空 |
| `titleZh` 含漢字檢查 | 451 份 | `448/451` | 僅歷史題 `#50`、`#412`、`#502` 為英文專有名詞；`#507–#581` 達 `50/50` |
| 註解括號截斷掃描 | 451 份 | **`1` 檔殘留（2 處）** | `#507–#581` **`0` 筆截斷**（`#528` 之 `[0, len(self.prefix))` 為合法半開區間符號）；僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 仍殘留 `s[right` / `s[left` |
| 前端分類、圖資與 TypeScript | `src/` + `public/` | **100% 對齊** | [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 全數 `23` 個分類皆存在於 [categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L7-L85)，`public/patterns/` 實檔齊全，`npx tsc --noEmit` 退出碼 `0` |

### 1.2 本視窗新增 4 大驗證器介面 Soundness（嚴密性）審查

針對 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 本階段新增的 4 組專用驗證介面進行逐行嚴密性審查：

1. **`randomFlipTest`（[L669–L692](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L669-L692)，用於 [519.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/519.json)）**：
   - **優點**：嚴格檢查 `type(pt[0]) is int and type(pt[1]) is int`（成功排除 `bool`）、邊界 `0 <= r < m and 0 <= c < n`、單輪內 `seen` 不重複且精確產出 `k` 個座標、`reset()` 跨多輪重置，且透過 `TC #4`（`10000 x 10000`, `flips=200`, `rounds=2`）有效阻擋 `O(m*n)` 配置爆記憶體的錯誤解法。
   - **重大漏洞（P0 級盲點）**：**完全缺少跨輪次的隨機性／均勻分佈檢驗**。現有迴圈僅驗證每輪 `len(seen) == k` 且無重複，若有人實作完全確定性的行優先掃描 `flip()`（每輪固定依序回傳 `[0,0], [0,1], [1,0], [1,1]`），**現有 5 筆測資將 100% `[PASS]`**！建議針對小盤面（例如 `2x2`）新增多輪首次抽樣統計測試（如 `trials=1000` 檢驗各格首次命中率落於 `[0.18, 0.32]` 或卡方檢定）。

2. **`weightedPickTest`（[L693–L713](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L693-L713)，用於 [528.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/528.json)）**：
   - **優點**：傳入 `copy.deepcopy(w)` 避免原地修改污染預期權重；嚴格使用 `type(idx_p) is int` 排除 `bool` 與越界索引；涵蓋單元素、極端偏態 `[10, 1, 1, 1]` 與等權重 `[5, 5, 5, 5]` 統計驗證。
   - **漏洞（P1 級盲點）**：[L708](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L708) 設有 **`tol = max(0.03, ...)` 下限地板**（與 `rectPointTest` 的 `0.05` 地板同病相憐）。若未來測資出現權重為 `[100, 1]`（期望機率 `~0.0099 < 0.03`），即使錯誤實作永遠只回傳索引 `0`、完全忽略索引 `1`，仍會因 `|0 - 0.0099| <= 0.03` 而靜默放行。建議移除 `0.03` 固定下限，改為純二項標準誤 `max(5.0 * math.sqrt(exp_p * (1.0 - exp_p) / trials), 5.0 / trials)` 或卡方檢定，並於測試前後保存／還原 `random` 狀態。

3. **`codecUrlRoundTrip`（[L714–L731](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L714-L731)，用於 [535.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/535.json)）**：
   - **優點**：在單一 `Codec()` 實例上依序編碼多筆 URL 後再統一解碼比對，確保狀態不會被後續寫入覆蓋；檢驗回傳非空 `str` 與短網址無碰撞（`short_to_long[s] != u`），且不強迫重複編碼必須回傳相同短網址（符合 LeetCode #535 允許隨機短碼的規格）；測資涵蓋重複網址、Query String 與 Hash Fragment（`?`, `&`, `#`, `%20`）。
   - **備註**：現行檢查未禁止恆等映射（`encode(u) -> u`），雖 LeetCode 規格亦未硬性限制短網址長度，日後若有需要可選擇性補充 `s != u` 或記錄編碼長度檢查。

4. **`list_to_quad_tree` / `quadTreeInputs`（[L142–L160](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L142-L160)、[L518–L519](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L518-L519)、[L773–L774](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L773-L774)、[L830–L831](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L830-L831)，用於 [558.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/558.json)）**：
   - **優點**：已將 `ns["Node"] = QuadNode` 的偵測條件正確擴充為 `quadTreeOutput or quadTreeInputs`；`list_to_quad_tree` 精準對應 LeetCode `[isLeaf, val]` 層序編碼（`QuadNode(arr[i][1], bool(arr[i][0]))`），並能正確跳過同層葉節點後的 4 個 `null` 佔位符（已在 `#558` TC #0 驗證）。
   - **邊界提醒（P2）**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L969) 比對四叉樹輸出時採用序列化串列全等（`actual == expected`）。然而 LeetCode #558 明文規定內部節點（`isLeaf == False`）的 `val` 可為 `0` 或 `1`（例如 TC #0 輸入使用 `[0, 1]`，輸出使用 `[0, 0]`）；若未來測資出現 `quadTree1 = [[1, 0]]`、`quadTree2 = [[0, 1], ...]` 而解法直接回傳 `quadTree2`，在 `expected` 為 `[0, 0]` 時將誤報失敗。可考慮對內部節點忽略 `val` 欄位或進行語意網格比對。

---

## 2. `#507–#581` 模板新增、活化、選板審查與零引用盤點

### 2.1 新增與首度活化模板審查

本視窗成功消除了 `3` 支長期零引用模板，並以 `1` 支精簡新變體解決計數完全背包高改寫痛點：

| 模板／變體 | 來源狀態 | 覆蓋題號（標註密度） | 設計品質與對齊審查 |
| :--- | :---: | :--- | :--- |
| `dp/knapsack` → [knapsack_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/knapsack_3.py) | `auto_added`（**新增**） | [#518](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/518.json)（`0.00`, 0/8） | **精準補齊計數型完全背包拼圖**：`9` 行函式 `complete_knapsack_count`（外層 `item`、內層正向 `range(item, target + 1)`、`dp[x] += dp[x - item]`）與 `knapsack_1`（最少次數）、`knapsack_2`（0-1 存在性）形成完整三部曲；`#518` 達成 `0.00` 零改寫吻合，且 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1082) `devNote` 已同步更新納入 `#518`。**延伸優化**：建議將歷史題 [377.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/377.json#L16) 由 `knapsack_1.py`（`0.78` 密度）改指 `knapsack_3.py`（僅交換內外迴圈即可，密度可降至 `~0.33`）。 |
| `palindrome/standard` → [standard_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/palindrome/standard_3.py) | `user`（**首度活化**） | [#516](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/516.json)（`0.00`, 0/13） | **1 對 1 原型完美活化**：`#516 Longest Palindromic Subsequence` 與 `longest_subsequence_palindrome_len` 逐行完全同構，`O(N^2)` 時間、`O(N)` 空間且 `8` 筆測資全過。 |
| `prefix-sum/subarray-sum` → [subarray-sum_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/prefix-sum/subarray-sum_1.py) | `user`（**首度活化**） | [#560](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/560.json)（`0.00`, 0/13）<br>[#523](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/523.json)（`0.75`, 9/12）<br>[#525](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/prefix-sum/subarray-sum/525.json)（`0.75`, 9/12） | **單窗從 `0` 躍升至 `3` 題**：`#560` 為 `0.00` 零改寫原型；`#523`（同餘 `% k`＋最早索引）與 `#525`（`0 -> -1`＋最早索引）雖皆正確歸類此模板，因兩者均須將計數 `defaultdict(int)` 改為最早索引 `{0: -1}`，故呈現 `0.75` 合理結構改寫（未來若累積更多最早索引長度題如 `#974, #1124`，可視需求評估 `subarray-sum_2`）。 |
| `graph/union-find` → [union-find_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/graph/union-find_1.py) | `user`（**首度活化**） | [#547](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/547.json)（`0.60`, 12/20） | **成功打破零引用**：上三角掃描 `isConnected` 並改寫 `union(i, j) -> bool` 即時遞減 `provinces`。**細節提醒**：`union-find_1.py` 僅含路徑壓縮、未實作按秩／按大小合併（Union by Rank/Size），理論最壞均攤時間上界應為 `O(n^2 log n)`，[547.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/union-find/547.json#L30) 寫作 `O(n^2 * alpha(n))` 係沿用一般帶秩優化之常見標記（若為求理論嚴密，可補充說明或考慮於模板加入 `rank`）。 |

### 2.2 `#507–#581` 非 `misc` 選板錯誤診斷與密度分析

本視窗非 `misc` 比例由上期 `44.0%`（`22/50`）回升至 **`52.0%`（`26/50`）**，顯示新變體與活化模板確實提升了結構化覆蓋率；然而非 `misc` 平均密度由 `0.455` 微升至 **`0.478`**、`> 0.40` 佔比由 `68.2%` 升至 **`73.1%`（`19/26`）**。主要原因如下：

1. **系統性錯選 `binary-tree/dfs_1.py`（Inorder）代替 `dfs_2.py` / `dfs_3.py`（P1 必須修正）**：
   - 在 `#1–#506` 期間，`binary-tree/dfs` 均嚴格區分中序（`dfs_1`）、前序（`dfs_2`）與後序（`dfs_3`）；但進入 `#507–#581` 後，**全部 `7` 題 `binary-tree/dfs` 解法一面倒指向 `dfs_1.py`（Inorder）**，導致其中 **`5` 題變體錯配**：
     * [#508 Most Frequent Subtree Sum](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/508.json#L19)（`0.53`）：自底向上累加子樹和 `node.val + dfs(left) + dfs(right)`，明確為**後序遍歷**，應指向 **`dfs_3.py`**（標註甚至寫道「將原模板的 inorder 改為後序遞迴」）；
     * [#543 Diameter of Binary Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/543.json#L18)（`0.71`）：先求 `left_h`、`right_h` 再更新直徑並回傳 `1 + max(...)`，應指向 **`dfs_3.py`**；
     * [#559 Maximum Depth of N-ary Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/559.json#L17)（`0.33`）：對照同題型的 [#104](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/104.json)（使用 `dfs_3.py`），本題應指向 **`dfs_3.py`**；
     * [#563 Binary Tree Tilt](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/563.json#L18)（`0.71`）：先算 `left_sum`、`right_sum` 再累加 `abs(left_sum - right_sum)`，應指向 **`dfs_3.py`**；
     * [#572 Subtree of Another Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/572.json#L19)（`0.56`）：先判斷 `is_same(node, subRoot)` 再遞迴左右子樹（對照 [#100 Same Tree](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/100.json) 使用 `dfs_2.py`），為標準**前序遍歷**，應指向 **`dfs_2.py`**。
     * *（僅 [#530](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/530.json#L19) BST 中序與 [#538](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/538.json#L19) BST 反向中序正確使用 `dfs_1.py`。）*
2. **純量／計數與複雜狀態擴展之結構性改寫**：
   - [#552](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/552.json)（`0.77`）將 `state-machine_1.py` 的 2 狀態擴展為 6 狀態；[#532](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/532.json)（`0.79`）因 `k == 0` 與 `num + k` 兩分支不同於純補數查詢；[#526](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/526.json)（`0.71`）省略 `curr_idx` 參數（另可將 L15 `used_mask + (1 << (i - 1))` 改為更慣用的位元聯集 `|`）；[#542](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/542.json)（`0.68`）為多源網格 BFS；[#576](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/576.json)（`0.52`）為 `maxMove` 步數滾動 2D 狀態 DP；[#567](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/567.json)（`0.52`）增加 `need` / `valid` 匹配邏輯（備註：`complexity.time` 寫 `O(n)` 可更精確補充 `O(len(s1) + len(s2))`）。

### 2.3 跨里程碑量化趨勢與剩餘零引用盤點（3 Pattern / 13 Variant）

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
| **LC #507–#581** | `50` | `26` | `24` (`48.0%`) | **`0.478`** | `7.38` | **`3`** | **`19` (`73.1%`)** |
| **全庫合計** | **`451`** | **`290`** | **`161` (`35.7%`)** | **`0.343`** | **`5.47`** | **`41`** | **`113` (`39.0%`)** |

**剩餘零引用統計（全數為原始 `user` 預備模板；`40/40` 支 `auto_added` 變體維持 100% 實戰引用率）**：
- **零引用 Pattern（`3` 個，較上期 `5` 個再降 `2` 個）**：`dp/number-of-lis`、`graph/mst`、`graph/bellman-ford`。
- **零引用 Variant（`13` 支，較上期 `16` 支再降 `3` 支）**：
  1. **來自上述 3 個零引用 Pattern（`5` 支）**：`dp/number-of-lis_1`、`dp/number-of-lis_2`、`graph/mst_1`、`graph/mst_2`、`graph/bellman-ford_1`。
  2. **來自既有已活化 Pattern（`8` 支）**：`dp/lcs_2`、`graph/union-find_2`、`graph/topo-sort_2`、`graph/dijkstra_2`、`interval/max-overlap_2`、`sliding-window/variable_1`、`binary-tree/lca_2`、`quick-select/partition_1`。

---

## 3. `solutions/misc/` 審查（聚焦 #507–#581 共 24 題）

本階段 `misc` 佔比由上期 `56.0%` 明顯回落至 **`48.0%`（`24/50`）**，且 `24` 題全數遵守 `[[new|` 規範與雙語分離原則（`0` 筆違規）：

| 題號 | 題目（難度） | 解法核心（非空行數） | 歸類與家族升格評估結論 |
| :---: | :--- | :--- | :--- |
| [#507](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/507.json) | Perfect Number（Easy） | `math.isqrt(num)` 成對試除真因數累加（12L） | 維持 `misc`（基礎數論因數枚舉，同 `#492`） |
| [#514](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/514.json) | Freedom Trail（Hard） | `pos[ch]`＋`@lru_cache(None) dp(ring_idx, key_idx)` 環狀距離 DP（19L） | 維持 `misc`（雙狀態環狀字串 DP，見第 4 節） |
| [#517](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/517.json) | Super Washing Machines（Hard） | 前綴流量淨盈虧 `abs(balance)` 與單機正盈餘 `diff` 取極大（14L） | 維持 `misc`（專屬結構不變量貪心，見第 4 節） |
| [#519](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/519.json) | Random Flip Matrix（Medium） | 稀疏雜湊表虛擬尾端交換 Fisher-Yates（16L） | 維持 `misc`（隨機採樣設計題） |
| [#520](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/520.json) | Detect Capital（Easy） | `isupper() / islower() / word[0].isupper() and word[1:].islower()`（3L） | 維持 `misc`（基礎字串規則判斷） |
| [#521](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/521.json) | Longest Uncommon Subsequence I（Easy） | 腦筋急轉彎：`a == b -> -1` 否則 `max(len(a), len(b))`（5L） | 維持 `misc`（思維特判） |
| [#522](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/522.json) | Longest Uncommon Subsequence II（Medium） | 依長度降序排序＋雙指標 `is_subseq` 檢查唯一非子序列（14L） | 維持 `misc`（排序＋雙指標輔助，非 `same-direction_1` 原地分割構型） |
| [#524](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/524.json) | Longest Word in Dictionary through Deleting（Medium） | 長度／字典序剪枝＋雙指標 `is_subseq` 匹配（17L） | 維持 `misc`（同 `#522`，不強套 `same-direction_1`） |
| [#535](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/535.json) | Encode and Decode TinyURL（Medium） | 雙向雜湊表＋單調計數器 `O(1)` 編解碼（15L） | 維持 `misc`（系統設計雜湊映射） |
| [#537](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/537.json) | Complex Number Multiplication（Medium） | `split("+")` 拆實虛部套用複數乘法公式（5L） | 維持 `misc`（基礎字串解析與數學） |
| [#539](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/539.json) | Minimum Time Difference（Medium） | `len > 1440` 鴿籠特判＋轉分鐘排序求相鄰與跨午夜差（11L） | 維持 `misc`（鴿籠排序模擬） |
| [#541](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/541.json) | Reverse String II（Easy） | 步長 `2 * k` 分段反轉前 `k` 字元（6L） | 維持 `misc`（字串分區反轉） |
| [#551](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/551.json) | Student Attendance Record I（Easy） | `s.count("A") < 2 and "LLL" not in s`（3L） | 維持 `misc`（基礎計數與子字串檢查） |
| [#553](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/553.json) | Optimal Division（Medium） | 數學貪心最大化分子與連除分母 `nums[0]/(nums[1]/...)`（9L） | 維持 `misc`（數學貪心） |
| [#554](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/554.json) | Brick Wall（Medium） | 略過末磚累計前綴縫隙座標頻率求 `len(wall) - max_edges`（10L） | 維持 `misc`（前綴邊界統計，不同於目標和查詢） |
| [#556](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/556.json) | Next Greater Element III（Medium） | 轉字元陣列求下一個排列＋`2^31 - 1` 溢位檢查（15L） | 暫維持 `misc`（與 `#31 Next Permutation` 同構，全庫僅 2 題暫不獨立建模板） |
| [#557](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/557.json) | Reverse Words in a String III（Easy） | `split(" ")`＋逐字反轉拼接（5L） | 維持 `misc`（基礎字串處理） |
| [#558](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/558.json) | Logical OR of Two Binary Grids Represented as Quad-Trees（Medium） | 四叉樹葉節點吸收律＋四象限遞迴合併壓縮（13L） | 維持 `misc`（專題四叉樹分治，同 `#427`） |
| [#561](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/561.json) | Array Partition（Easy） | 升序排序取偶數索引和 `sum(nums[::2])`（4L） | 維持 `misc`（排序配對貪心） |
| [#564](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/564.json) | Find the Closest Palindrome（Hard） | `10^(k-1)-1, 10^k+1`＋前綴 `{p-1, p, p+1}` 鏡像 5 候選（12L） | 維持 `misc`（專屬數論構造，見第 4 節） |
| [#565](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/565.json) | Array Nesting（Medium） | 就地 `-1` 標記求置换有向環最大長度（14L） | 維持 `misc`（`O(1)` 空間置換環分解，優於額外 `visited` 模板） |
| [#566](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/566.json) | Reshape the Matrix（Easy） | 一維線性索引 `idx // c, idx % c` 座標映射（11L） | 維持 `misc`（基礎矩陣模擬） |
| [#575](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/575.json) | Distribute Candies（Easy） | `min(len(set(candyType)), len(candyType) // 2)`（3L） | 維持 `misc`（集合去重計數） |
| [#581](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/581.json) | Shortest Unsorted Continuous Subarray（Medium） | 左右雙向掃描 `max_seen` / `min_seen` 定位失序邊界（17L） | **維持 `misc`**：`O(n)` 時間、`O(1)` 空間，**嚴格優於單調棧解法的 `O(n)` 空間**，刻意不強套模板為正確決策 |

**家族升格綜合評估**：本視窗新增之 `24` 題 `misc` 均為各題最佳實作或無可替代之專題解法，**無任何錯歸或急需拆分新家族之條目**；跨期優先度最高的升格案仍為 `audit_400.md` 所列之 **`#347` + `#451` → `sorting/bucket-sort`**（啟用 `"Sorting"` 分類），以及待即將登場之 `#630 Course Schedule III` 決定是否與 `#502 IPO` 合併建立 `heap/greedy-schedule`。

---

## 4. `#507–#581` 全部 5 題 Hard 深度審查

本區間共有 `5` 題 Hard（`rating` 全為 `null`），經逐行檢驗演算法最優性、複雜度精確度與邊界測試，整體品質極高，未發現任何功能性錯誤：

| 題號 | 題目 | 歸屬（密度） | 最優性／正確性／複雜度／邊界深度分析 | 發現與結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#514](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/514.json) | Freedom Trail | `misc`（19L） | 預建 `pos[ch]` 索引串列搭配 `@lru_cache(None) dp(ring_idx, key_idx)`，以 `min(diff, n - diff) + 1` 計數圓盤最短旋轉與確認成本。`7` 筆測資含單字元 `"a"/"a"`、全同字元 `"aaaa"/"aaa"` 及 45 字長串壓力測試（`-> 137`）。**複雜度備註**：標註 `O(len(key) * len(ring)^2)` 時間與 `O(len(key) * len(ring))` 空間對本寫法準確（於 `R, K <= 100` 下極快，僅 `1.4 ms` 級別）；若追求漸近最優，可補充說明 Bottom-Up 雙向環狀鬆弛 DP 可進一步壓至 `O(len(key) * len(ring))` 時間與 `O(len(ring))` 空間。 | **簡潔嚴謹；可補充 `O(K*R)` 進階筆記** |
| [#517](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/517.json) | Super Washing Machines | `misc`（14L） | 先判 `total % n != 0 -> -1`，單遍維護前綴累積淨流量 `balance += diff`（對跨切口雙向流取 `abs(balance)`）與單機淨流出 `diff = num - avg`（不取絕對值，因機器單步僅能送出 1 件但可同時收左右各 1 件），取 `max(ans, abs(balance), diff)`。`8` 筆測資涵蓋單台 `[5]->0`、全零 `[0,0,0]->0`、單機瓶頸 `[0,3,0]->2` 與切口瓶頸 `[0,0,11,5]->8`。時間 `O(n)`、空間 `O(1)` 最優且精確。 | **數學嚴密、零瑕疵最優解** |
| [#546](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/546.json) | Remove Boxes | `dp/interval_2`（`0.41`, 7/17） | 標準 3D 區間記憶化 `dp(left, right, k)`，先以 `while right > left and boxes[right - 1] == boxes[right]` 將右端連續同色塊貪心併入 `k` 進行狀態剪枝，再取「立即消除 `(k+1)^2`」或「枚舉同色切分點 `mid` 合併」最大值。`6` 筆測資涵蓋單盒 `[1]`、全異色 `[1,2,3,4]` 與 50 元素壓力測試（TC #5 `-> 136`，總耗時僅 `2.22 ms`）。時間 `O(n^4)`、空間 `O(n^3)` 準確。 | **模板對齊佳、最優剪枝完整** |
| [#552](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/552.json) | Student Attendance Record II | `dp/state-machine_1`（`0.77`, 10/13） | 將 `A ∈ {0, 1}` × `L ∈ {0, 1, 2}` 拆為 6 個純量滾動狀態並每輪對 `MOD = 10**9 + 7` 取模，確保所有中間值嚴格小於 `MOD` 不會在大數時產生 Python 大整數膨脹。`7` 筆測資涵蓋 `n=1..5`, `n=100` 與 `n=10101`（耗時僅 `2.71 ms`）。在題目限制 `n <= 10^5` 下 `O(n)` 時間、`O(1)` 空間屬實戰最優（理論上超大 `n` 可用 `6x6` 矩陣快速冪達 `O(log n)`，但常數大不適合常規 `n`）。 | **取模嚴謹、與狀態機模板高度契合** |
| [#564](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/564.json) | Find the Closest Palindrome | `misc`（12L） | 集合納入跨位數 `{10**(k-1) - 1, 10**k + 1}` 與前半段 `prefix - 1, prefix, prefix + 1` 依奇偶性鏡像構造之迴文數，排除自身 `candidates.discard(num)` 後依 `(abs(x - num), x)` 取最小。已以獨立腳本對 `1..49999` 全整數窮舉暴力標準答案比對，**49,999/49,999 全數吻合**；`12` 筆測資涵蓋 `"1"->0`、`"10"->9`、`"11"->9`、`"99"->101`、`"100"->99`、`"1000"->999` 與 18 位大數 `"807045053224792883"`。時間 `O(k)`、空間 `O(k)` 精確。 | **數論無死角、12 行精品** |

---

## 5. 下一階段視窗預測（LC `#582–#660` 及第 500 題里程碑）與分級行動建議

### 5.1 區間題數與第 500 題里程碑落點預估

- **`#582–#660` 區間統計（共 `79` 題編號）**：
  - 預期跳過 **`21` 題 `Database`**：`#584, #585, #586, #595, #596, #597*, #601, #602*, #603*, #607, #608, #610, #612*, #613*, #614*, #615*, #618*, #619, #620, #626, #627`（`*` 含付費 SQL；留意 `#631–#660` 起全區間 `0` 題 SQL）。
  - 預期跳過 **`~13` 題演算法 `paid_only`**：`#582, #588, #604, #616, #624*, #625, #631, #634, #635, #642, #651, #656, #660`（`*` 視 LeetCode 帳號權限而定）。
  - 可解約 `45–46` 題；因此第 **500 題里程碑（`451 → 500`, +50 題）** 預期將向後延伸至 **`#665–#667`** 左右（`#661–#665` 皆免費演算法題、`#666` 為 `paid_only`、`#667` 免費）。

### 5.2 `#582–#660` 驗證器相容性盤點與 P0 修復項

1. **P0 阻斷型 Bug：`#652 Find Duplicate Subtrees` 將觸發 `unordered` + `treeArrayOutput` 崩潰**：
   - `#652` 需同時啟用 `treeInputs: ["root"]`、`treeArrayOutput: true` 與 `unordered: true`（回傳多個重複子樹根節點）。
   - 經審查 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L953-L957)，目前 `unordered` 比對執行 `sorted(actual)`；當兩棵重複子樹具有相同根節點值且其中一棵含有 `None`（例如 `[[2, None, 3], [2, 4]]`）時，**`sorted(actual)` 會直接拋出 `TypeError: '<' not supported between instances of 'NoneType' and 'int'`**，而 `except TypeError:` 回退分支 `sorted(sorted(x) ...)` 不但**再次於 `None` 崩潰**，更會在無 `None` 時把樹的層序序列化打亂排序！
   - **修法**：針對 `tree_array_output` 與 `unordered` 組合，使用 `None`-安全排序鍵（例如 `key=lambda tree: tuple((0, 0) if v is None else (1, v) for v in tree)`）排序外層陣列，絕不可對內層樹列呼叫 `sorted(x)`。
2. **確認已原生支援（無需新增 Hook）之特殊題型**：
   - **`#589` / `#590` N-ary Tree Preorder / Postorder Traversal**：由既有 `naryTreeInputs` + `NaryNode` + `list_to_nary_tree` 原生支援（`#559` 已驗證通過）。
   - **`#622 Design Circular Queue` / `#641 Design Circular Deque`**：由既有 `classCommands` 原生支援。
   - **`#655 Print Binary Tree`**：輸入 `treeInputs: ["root"]`、輸出 `list[list[str]]`，原生支援。
   - **`#587 Erect the Fence`**：回傳 2D 整數座標陣列 `list[list[int]]` 且順序不拘，`unordered: true` 可正常比對（無 `None`）。
   - **`#637 Average of Levels in Binary Tree` / `#644 Maximum Average Subarray II`**：[L958–L967](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L958-L967) 已原生支援浮點數與浮點數串列的 `1e-5` 容差比對。
   - **`#642 Design Search Autocomplete System`**：屬 `paid_only`，抓取階段將跳過，無需為其預先開發專屬測試掛鉤。

### 5.3 未來模板活化預告（`#582–#685`）

- **`#582–#660` 視窗內預計活化／多題強化**：
  - **`#583 Delete Operation for Two Strings`**：可直接活化剩餘零引用變體 **`dp/lcs_2.py`**（1D 滾動 LCS）或重用 `dp/lcs_1.py`；
  - **`#600 Non-negative Integers without Consecutive Ones`**：為 `dp/digit_1.py` 提供第 2 題實戰落地（符合 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1052) 原註解規劃）；
  - **`#630 Course Schedule III`**：可與 `#502 IPO` 正式評估合併升級為 `heap/greedy-schedule`；
  - **`#632 Smallest Range Covering Elements from K Lists`**：`heap/k-way-merge_1.py` 第 4 題落地；
  - **`#647 Palindromic Substrings`**：`palindrome/standard_2.py` 中心擴展經典落地；
  - **`#648 Replace Words`**：`trie/standard_1.py` 落地；
  - **`#662 Maximum Width of Binary Tree`**：`binary-tree/bfs_2.py` 落地；`#664 Strange Printer`：`dp/interval_2.py` 落地。
- **緊接於第 500 題里程碑後（`#673+`）之零引用清倉預告**：
  - **`#673 Number of Longest Increasing Subsequence`**：正式活化最後 3 個零引用 Pattern 之一的 **`dp/number-of-lis`（`_1` / `_2`）**；
  - **`#684 Redundant Connection`**：為 `graph/union-find` 補上第 2 題實戰案例（若採類別實作可同步活化 `union-find_2.py`）；
  - **`#743 Network Delay Time` / `#787 Cheapest Flights Within K Stops`**：將陸續活化 `graph/dijkstra_2.py` 與 `graph/bellman-ford_1.py`。

### 5.4 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 `#582–#660` 前必修之驗證器阻斷項與隨機驗證漏洞
1. **修復 `#652` `unordered` + `treeArrayOutput` 排序崩潰（[validate_solution.py L953–L957](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L953-L957)）**：以 `None`-安全元組鍵排序樹陣列，移除對內層子樹序列化呼叫 `sorted(x)` 的危險回退。
2. **為 `randomFlipTest`（[L669–L692](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L669-L692)）補上均勻隨機性統計檢驗**：針對小型網格（如 `2x2`）執行多輪首次翻轉頻率檢驗，防止確定性順序 `flip()` 靜默通過。
3. **移除 `weightedPickTest`（[L708](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L708)）`0.03` 地板與 `rectPointTest`（[L663](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L663)）`0.05` 地板**：改用純二項標準誤／卡方檢定，並為 `rectPointTest` 補上矩形內部多點多樣性檢查及將 `isinstance(..., int)` 改為 `type(...) is int`；同步收緊 `rand10Test`（[L888–L894](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L888-L894)）為 `trials=10000`、`±15%` 及 `type(_val) is int`。
4. **補齊驗證器環境隔離與靜態門檻**：為 `isBadVersion` / `guess` / `rand7` 補上 `try ... finally` 清理；將 `QuadNode`、`NaryNode`、`DoublyChildNode`、`NestedInteger` 及各轉換函式納入 [L747](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L747) 排除清單；於 `validate_solution.py` 納入 `devPreview == build_dev_preview(annotatedCode)` 與完整 `REQUIRED_FIELDS` 檢查。

#### P1 — 模板對齊修正與分類家族擴充
1. **修正本視窗 `5` 題錯選 `binary-tree/dfs_1.py` 的題目（高優先）**：
   - 將 [#508](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/508.json)、[#543](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/543.json)、[#559](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/559.json)、[#563](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/563.json) 由 `dfs_1.py` 改指 **`patterns/binary-tree/dfs_3.py`（Postorder）**，並同步重整「將 `inorder` 改為後序」之過時註解；
   - 將 [#572](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/572.json) 由 `dfs_1.py` 改指 **`patterns/binary-tree/dfs_2.py`（Preorder）**。
2. **落地 `audit_400.md` 既有錯選修正與高價值家族升格**：
   - 將 [#457](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/457.json#L18) 改指 `slow-fast_2.py`（Cycle Detection）；將 [#377](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/377.json#L16) 改指新建立的 `dp/knapsack_3.py`；評估重整 [#486](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/486.json) 為頂層記憶化以對齊 `dp/interval_2.py`；
   - 建立 **`sorting/bucket-sort_1.py`** 收編 [#347](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/347.json) 與 [#451](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/451.json)，正式啟用前端既有的 `"Sorting"` 分類；待 `#630 Course Schedule III` 完成後評估與 `#502 IPO` 合建 `heap/greedy-schedule`。

#### P2 — 文本微瑕、效能與文件同步
1. **清理歷史文本與微瑕**：修正 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 第 49、59 行 `s[right` / `s[left` 截斷；視需要優化 [#479](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/479.json) `n=8`（目前單題耗時 `2.57 s`，佔全庫驗證時間 `64%`）；微調 `#526` 位元運算子 `+ -> |`、`#547` 補齊理論複雜度說明（無 rank 優化下為 `O(n^2 log n)`）與 `#567` 時間複雜度 `O(len(s1) + len(s2))`。
2. **文件資產同步**：更新 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 中 `array/cyclic-sort`（補充 `Sign-Marking`）與 `graph/dfs`（補充 `dfs_3`）之 `devNote`，並逐步補齊 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 之 `*(TODO)*` 區段。
