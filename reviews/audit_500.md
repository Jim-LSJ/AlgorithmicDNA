# AlgorithmicDNA 500 題里程碑品質審查報告（LC #1–#667，聚焦 #582–#667）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `500` 題、共 `501` 份解題 JSON，全庫僅 `#42` 採雙解；`nextProblemId = 668`；`skipped` 累計 `167` 題，其中 `#582–#667` 新增 `36` 題跳題，包含 `21` 題 `non_algorithm:Database`：`#584, #585, #586, #595, #596, #597, #601, #602, #603, #607, #608, #610, #612, #613, #614, #615, #618, #619, #620, #626, #627` 與 `15` 題 `paid_only`：`#582, #588, #604, #616, #625, #631, #634, #635, #642, #644, #651, #656, #660, #663, #666`，且自 `#628` 起至 `#667` 為零 SQL 題；全庫累計 `117` 題 `paid_only`、`46` 題 `Database`、`4` 題 `Shell`；`failed = {}`）。
- **本視窗統計（LC `#582–#667`）**：共 `50` 題新解（`28` 題非 `misc`、`22` 題 `misc`；依難度分布為 `14` 題 Easy、`28` 題 Medium、`8` 題 Hard）；累計 `367` 筆測資（平均每題 `7.34` 筆，範圍 `4–10` 筆）。[leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 最小收錄題號為 `#746`，故全庫 `501` 份解題 JSON 之 `rating` 皆為 `null`。
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 維持 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`106` 個 Variant（`66` 個 `user`、`40` 個 `auto_added`）。本視窗未新增模板或變體，並成功活化 `1` 支既有零引用變體 [lcs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/lcs_2.py)（`#583`），使零引用 Variant 進一步收斂至 **`12` 支**（零引用 Pattern 維持 **`3` 個**），且全部 `40/40` 支 `auto_added` 變體維持 **100% 實戰引用率**。依使用者偏好，所有 `origin: "auto_added"` 項目維持現狀，本報告不建議批次轉正。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，**`501/501` 全數 `[PASS]`**（全庫驗證總耗時 `4173.87 ms`，其中歷史題 `#479` 佔 `2579.75 ms`、`#488` 佔 `928.45 ms`，本視窗最慢為 `#629` `99.52 ms`）；`npx tsc --noEmit` 退出碼 `0`；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md#L7-L10) 標題統計與實庫完全一致（`Next Problem ID: 668` / `500` 題 / `501` 份解題 JSON / `167` 題跳題 / `61` Pattern）；全庫嚴格維持唯讀審查，僅寫入本報告 [audit_500.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_500.md)。

> [!NOTE]
> **`audit_450.md` 追蹤落地總結**：
> - **已落地項目**：
>   1. **修復 `#652` 之 `unordered` + `None` 排序崩潰**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L953-L957) 已將 `except TypeError:` 回退分支從危險的 `sorted(x)` 改為 `None`-安全且保留序列順序的 `json.dumps(x, sort_keys=True)` 鍵值排序，`#652` 已於本視窗順利通過。
>   2. **`binary-tree/dfs` 選板紀律 100% 止血回正**：本視窗新增 `7` 題 `binary-tree/dfs`（`#589, #590, #606, #617, #652, #653, #655`）達成 **`7/7`（100%）精準對應** `dfs_2.py`（Preorder）與 `dfs_3.py`（Postorder），徹底扭轉 `#507–#581` 期間 `2/7` 的系統性誤選潮。
>   3. **預告模板如期活化與強化**：`dp/lcs_2.py`（`#583`）正式破零，`dp/digit_1.py`（`#600`）、`heap/k-way-merge_1.py`（`#632`）、`array/cyclic-sort_2.py`（`#645`）、`interval/max-non-overlapping_1.py`（`#646`）、`palindrome/standard_2.py`（`#647`）、`trie/standard_1.py`（`#648`）、`binary-tree/bfs_2.py`（`#623, #637, #662`）、`dp/interval_2.py`（`#664`）全數如期落地。
> - **仍待處理之歷史待辦（延續自 `audit_400.md` / `audit_450.md`）**：
>   1. 歷史錯選與微瑕：`#508, #543, #559, #563` 仍指向 `dfs_1.py`（應改 `dfs_3.py`）、`#572` 仍指向 `dfs_1.py`（應改 `dfs_2.py`）；`#457` 仍指向 `slow-fast_1.py`（應改 `slow-fast_2.py`）；`#377` 仍指向 `knapsack_1.py`（應改 `knapsack_3.py`）；`#486` 仍採 2D Bottom-Up；[76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 第 49、59 行 `s[right` / `s[left` 截斷未修；
>   2. 家族升格：`#347 + #451` 尚未升格為 `sorting/bucket-sort`；
>   3. 驗證器安全網：`randomFlipTest` 均勻隨機檢驗、`weightedPickTest` / `rectPointTest` 移除固定容差地板、`rand10Test` 收緊、`try ... finally` 清理注入函式、輔助名稱排除清單及 `devPreview` / 完整 `REQUIRED_FIELDS` 檢查仍待補齊；
>   4. 文件同步：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L853-L872) `array/cyclic-sort` 與 `graph/dfs` 之 `devNote` 及 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) `11` 處 `TODO` 仍待補齊。

---

## 1. 500 題全庫衛生與驗證器深度檢查（501/501）

### 1.1 全庫靜態品質稽核結果

以獨立唯讀掃描腳本對全庫 `501` 份解題 JSON、前端類別映射與圖資進行全量檢驗，結果如下：

| 稽核項目 | 檢查範圍 | 實測結果 | 備註與細節 |
| :--- | :---: | :---: | :--- |
| `validate_solution.py --all` | 501 份 | **501/501 `[PASS]`** | 編譯、Schema 與執行測試全數通過（總耗時 `4173.87 ms`） |
| `[[core\|` 違規標記 | 501 份 | **`0` 筆** | 全庫合規（`#582–#667` `0` 筆） |
| `"contest"` 鍵／空值殘留 | 501 份 | **`0` 筆** | 全庫 `0` 檔包含 `"contest"` 鍵（`0` 筆 `null` 或空字串） |
| 非識別字 `variableMapping` 鍵名 | 501 份 | **`0` 筆** | 全數符合 `VAR_KEY_RE` |
| 純英文 `variableMapping` 說明 | 501 份 | **`0` 筆** | 全數含有漢字（`CJK_RE`） |
| 標註第 3/4 欄中英分離 | 501 份 | **`0` 筆違規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字（另於 `#242` 發現 1 處管線字元拆欄瑕疵，見下） |
| `devPreview` 與 `annotatedCode` 同步 | 501 份 | **501/501 同步** | 與 `generate_index.py` `build_dev_preview` 逐行比對完全一致 |
| `summary` / `officialTags` / `complexity` | 501 份 | **501/501 合規** | `summary` 100% 含漢字；`officialTags` 與 `complexity` 皆非空 |
| `titleZh` 含漢字檢查 | 501 份 | `498/501` | 僅歷史題 `#50`、`#412`、`#502` 為英文專有名詞；`#582–#667` 達 `50/50` |
| 註解括號截斷掃描 | 501 份 | **`1` 檔殘留（2 處）** | `#582–#667` **`0` 筆截斷**；僅歷史題 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 仍殘留 `s[right` / `s[left` |
| 前端分類、圖資與 TypeScript | `src/` + `public/` | **100% 對齊** | [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 全數 `23` 個分類皆存在於 [categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L7-L85)，`public/patterns/` 實檔齊全，`npx tsc --noEmit` 退出碼 `0` |

> [!TIP]
> **全庫新發現之極微小格式瑕疵（P2）**：獨立正規檢查發現歷史題 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L38) 第 3 欄英文註解含有絕對值符號 `O(|Σ|)`，因 `ANNO_RE` 採非貪婪比對 `(.+?)`，導致於第一個 `|` 提前斷欄，使 [devPreview L36](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L36) 渲染為 `# <- [NEW] Σ|) space; also naturally handles Unicode|統計並比較...`。全庫 `501` 份檔案僅此 `1` 處，建議改寫為 `O(sigma)` 或 `O(|Sigma|)` 改用 `O(alphabet)` 即可消除。

### 1.2 `#652` `None`-安全 `unordered` 修復驗證與既有驗證器盤點

1. **`unordered` + `treeArrayOutput` `None`-安全修復驗證（[validate_solution.py L953–L957](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L953-L957)）**：
   - 實碼現為：
     ```python
     elif unordered and isinstance(actual, list) and isinstance(expected, list):
         try:
             matched = sorted(actual) == sorted(expected)
         except TypeError:
             matched = sorted(actual, key=lambda x: json.dumps(x, sort_keys=True)) == sorted(expected, key=lambda x: json.dumps(x, sort_keys=True))
     ```
   - **驗證結論**：
     * **已徹底解決 `None` 崩潰與順序破壞問題**：針對含有同根節點值且其中一棵帶有 `None` 左子樹的重複子樹列表（例如實測 `[[2, None, 3], [2, 4]]` vs `[[2, 4], [2, None, 3]]`、`[[1, 2], [1, None, 3]]` vs `[[1, None, 3], [1, 2]]`），外層 `sorted(actual)` 觸發 `TypeError` 後正確進入 `json.dumps(x, sort_keys=True)` 回退分支，將 `None` 序列安全轉為 `"null"` 字串鍵並保留內層層序序列化順序，比對精確回傳 `True`；且當 `actual` 不含 `None`（僅 `expected` 含 `None`）時，`sorted(expected)` 亦會觸發 `TypeError` 進而統一用 `json.dumps` 鍵進行安全比較。
     * **測資補充建議（P2）**：檢視 [652.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/652.json#L65-L212) 現有 `6` 筆測資之 `expected`（分別為 `[[2, 4], [4]]`、`[[1]]`、`[[2, 3], [3]]`、`[]`、`[[0]]`、`[[-1], [-1, -1, -1]]`），湊巧皆未在 `expected` 中同時出現「同根值且含 `None`」之子樹pair；建議可為 `#652` 增補 `1` 筆同時重複出現 `[2, None, 3]` 與 `[2, 4]` 的測資以直接回歸鎖定此分支。
     * **邊界備註**：`json.dumps` 會區分 `1` 與 `1.0`（`"1"` vs `"1.0"`）以及 `1` 與 `True`（`"1"` vs `"true"`），對整數節點樹列完全無礙，惟若未來出現混雜 `int`/`float` 與 `None` 的 `unordered` 測資須留意。
2. **延續自 `audit_450.md` 之既有驗證器漏洞現況**：
   - 經逐行核對 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L642-L900)，下列項目於本視窗**尚未修改**，將與 `#668–#745` 新需求合併列入第 5 節行動建議：
     * `randomFlipTest`（[L669–L692](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L669-L692)）仍缺少跨輪均勻隨機性統計檢定；
     * `weightedPickTest`（[L708](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L708)）`0.03` 下限與 `rectPointTest`（[L663](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L663)）`0.05` 下限、`isinstance(..., int)`、`rand10Test`（[L888–L894](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L888-L894)）`0.5–1.5` 區間與 `isinstance(_val, int)`；
     * `isBadVersion` / `guess` / `rand7`（[L866–L881](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L866-L881)）缺 `try ... finally` 清理；[L747](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L747) 輔助函式排除清單未含 `QuadNode` / `NaryNode` / `DoublyChildNode` / `NestedInteger` 及各轉換函式；`validate_solution.py` 尚未內建 `devPreview` 同步檢查與 `titleZh` / `officialTags` / `rating` 必填檢驗。

---

## 2. `#582–#667` 模板活化、強化、DFS 變體紀律與零引用盤點

### 2.1 新活化與重點強化模板審查

本視窗成功打破最後 1 支屬於已活化家族的獨立零引用 DP 變體（`dp/lcs_2.py`），並同步強化 `5` 個重點預告模板：

| 模板／變體 | 來源狀態 | 本窗覆蓋題號（標註密度） | 實庫總引用 | 設計品質與對齊審查 |
| :--- | :---: | :--- | :---: | :--- |
| `dp/lcs` → [lcs_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/lcs_2.py) | `user`（**首度活化**） | [#583](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/583.json)（`0.14`, 2/14） | `1` 題 | **低改寫經典活化**：先交換確保 `word2` 較短將空間壓縮至 `O(min(M, N))`，以 `pre_dp = dp[:]` 完成滾動 1D LCS，僅尾端 `2` 行換算總刪除次數 `len(word1) + len(word2) - 2 * lcs`，密度僅 `0.14`。 |
| `dp/digit` → [digit_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/digit_1.py) | `auto_added`（**第 2 題**） | [#600](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/600.json)（`0.38`, 6/16） | `2` 題 | **精準對齊二進位數位 DP**：如 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L1052) `devNote` 預期落地，將十進位字串改為 `bin(n)[2:]`、計數參數改為 `prev_one: bool` 並加入 `if prev_one and d == 1: continue` 剪枝，結構純淨、`O(log n)` 時間空間。 |
| `array/cyclic-sort` → [cyclic-sort_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/array/cyclic-sort_2.py) | `auto_added`（**第 3 題**） | [#645](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/645.json)（`0.55`, 6/11） | `3` 題 | **Sign-Marking 再強化**：在負號標記時多記錄一次 `if nums[idx] < 0: dup = idx + 1`，並以 `next(i + 1 for i, val in enumerate(nums) if val > 0)` 找出缺失數，`O(n)` 時間 `O(1)` 空間。（`registry.json` 之 `devNote` 仍待補充 `cyclic-sort_2` 說明。） |
| `interval/max-non-overlapping` → [max-non-overlapping_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/interval/max-non-overlapping_1.py) | `user`（**第 3 題**） | [#646](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/interval/max-non-overlapping/646.json)（`0.30`, 3/10） | `3` 題 | **極簡貪心對齊**：沿用依右端點升序排序與 `end` 維護，僅改 `count = 1`、嚴格不等式 `end < interval[0]` 及累積選擇數 `count += 1`，密度僅 `0.30`。 |
| `palindrome/standard` → [standard_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/palindrome/standard_2.py) | `user`（**第 3 題**） | [#647](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/647.json)（`0.81`, 13/16） | `3` 題 | **發掘模板對照錯位瑕疵（P1）**：雖然 [647.json L17](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/647.json#L17) 正確指定 `standard_2.py`（中心擴展），但 [summary L30](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/647.json#L30) 誤引用「`standard_1.py`」，且行內標註以「對照 `standard_1.py` 向內收縮」之口吻標記 `expand_from_center`、`while left >= 0 and right < len(s)` 與 `for i in range(len(s))`，造成密度虛高至 `0.81`（其實 `standard_2.py` 本就具備上述完整結構，若改以 `standard_2.py` 作為基準，標註密度僅約 `0.38`）。 |
| `heap/k-way-merge` → [k-way-merge_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/heap/k-way-merge_1.py) | `auto_added`（**第 4 題**） | [#632](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/632.json)（`0.37`, 7/19） | `4` 題 | **多路歸併經典擴充**：將鏈結串列節點改為 `(val, list_idx, elem_idx)` 並額外維護即時右端點 `curr_max`，任一串列耗盡立即 `break`，密度 `0.37`、`O(N log k)` 最優。 |

- **其餘本窗高頻強化模板**：`binary-tree/bfs_2.py`（`#623, #637, #662`，累計 `12` 題）、`stack/matching_1.py`（`#591, #636`，累計 `10` 題）、`hashmap/lookup_1.py`（`#594, #599`，累計 `12` 題）與 `lookup_2.py`（`#609`，累計 `2` 題）、`two-pointers/converging_1.py`（`#633`，累計 `6` 題）與 `converging_2.py`（`#611`，累計 `5` 題）、`trie/standard_1.py`（`#648`，累計 `5` 題）、`monotonic-stack/standard_1.py`（`#654`，累計 `8` 題）、`dp/linear_1.py`（`#639`，累計 `6` 題）、`dp/interval_2.py`（`#664`，累計 `6` 題）、`binary-search/bound_1.py`（`#658`，累計 `10` 題）。

### 2.2 `binary-tree/dfs` 變體紀律審查（`#589, #590, #606, #617, #652, #653, #655`）

經逐檔核對本視窗全部 `7` 題 `binary-tree/dfs` 解法，**`7/7`（100%）嚴格遵守 `dfs_1`（Inorder）/ `dfs_2`（Preorder）/ `dfs_3`（Postorder）變體紀律**：

| 題號 | 題目 | 實測 `templateVariant` | 演算法走訪順序 | 結論 |
| :---: | :--- | :--- | :--- | :---: |
| [#589](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/589.json) | N-ary Tree Preorder Traversal | `patterns/binary-tree/dfs_2.py` | 先 `res.append(node.val)` 再遞迴 `node.children`（Preorder） | **正確** |
| [#590](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/590.json) | N-ary Tree Postorder Traversal | `patterns/binary-tree/dfs_3.py` | 先遞迴 `node.children` 最後 `res.append(node.val)`（Postorder） | **正確** |
| [#606](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/606.json) | Construct String from Binary Tree | `patterns/binary-tree/dfs_2.py` | 先加入 `str(node.val)` 再括號遞迴左右子樹（Preorder） | **正確** |
| [#617](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/617.json) | Merge Two Binary Trees | `patterns/binary-tree/dfs_2.py` | 前序建立合併節點 `TreeNode(node1.val + node2.val)` 再接左右子樹（Preorder） | **正確** |
| [#652](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/652.json) | Find Duplicate Subtrees | `patterns/binary-tree/dfs_3.py` | 先求 `left_id, right_id` 再自底向上組裝三元組簽名（Postorder） | **正確** |
| [#653](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/653.json) | Two Sum IV - Input is a BST | `patterns/binary-tree/dfs_2.py` | 先查 `k - node.val in seen` 並加入集合，再短路遞迴左右子樹（Preorder） | **正確** |
| [#655](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/655.json) | Print Binary Tree | `patterns/binary-tree/dfs_2.py` | 先將 `str(node.val)` 填入 `res[r][c]` 再遞迴左右子樹偏移座標（Preorder） | **正確** |

*(註：上期 `#507–#581` 誤指 `dfs_1.py` 之 `5` 題歷史檔案 `#508, #543, #559, #563` [應為 `dfs_3`] 與 `#572` [應為 `dfs_2`] 仍維持原狀，已列於第 5 節 P1 跟催。)*

### 2.3 跨里程碑量化趨勢與剩餘零引用盤點（3 Pattern / 12 Variant）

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
| **LC #582–#667** | **`50`** | **`28`** | **`22` (`44.0%`)** | **`0.435`** | **`6.64`** | **`0`** | **`15` (`53.6%`)** |
| **全庫合計** | **`501`** | **`318`** | **`183` (`36.5%`)** | **`0.351`** | **`5.58`** | **`41`** | **`128` (`40.3%`)** |

**趨勢解讀**：進入 `#582–#667` 後，非 `misc` 結構化覆蓋率連續兩期走升（`44.0% -> 52.0% -> 56.0%`），而平均標註密度（`0.478 -> 0.435`）與 `> 0.40` 佔比（`73.1% -> 53.6%`）同步明顯改善；其中若修正 `#647` 錯誤參照 `standard_1.py` 的標註，該指標將進一步下探。

**剩餘零引用統計（全數為原始 `user` 預備模板；`40/40` 支 `auto_added` 變體維持 100% 引用率）**：
- **零引用 Pattern（`3` 個，與 450 相同）**：`dp/number-of-lis`、`graph/mst`、`graph/bellman-ford`。
- **零引用 Variant（`12` 支，較上期 `13` 支再降 `1` 支）**：
  1. **來自上述 3 個零引用 Pattern（`5` 支）**：`dp/number-of-lis_1`、`dp/number-of-lis_2`、`graph/mst_1`、`graph/mst_2`、`graph/bellman-ford_1`。
  2. **來自既有已活化 Pattern（`7` 支）**：`graph/union-find_2`、`graph/topo-sort_2`、`graph/dijkstra_2`、`interval/max-overlap_2`、`sliding-window/variable_1`、`binary-tree/lca_2`、`quick-select/partition_1`。

---

## 3. `solutions/misc/` 審查（聚焦 `#582–#667` 共 22 題與既有候補群）

本視窗 `misc` 佔比進一步下降至 **`44.0%`（`22/50`）**，且全部 `22` 題均嚴格遵守 `[[new|` 與雙語分離規範。逐題盤點與升格評估如下：

| 題號 | 題目（難度） | 解法核心（非空行數） | 歸類與家族升格評估結論 |
| :---: | :--- | :--- | :--- |
| [#587](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/587.json) | Erect the Fence（Hard） | Andrew 單調鏈二維凸包（`cross < 0` 保留共線邊界點，16L） | 維持 `misc`（專屬計算幾何凸包，見第 4 節） |
| [#592](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/592.json) | Fraction Addition and Subtraction（Medium） | 單遍解析正負號、分子／分母並以 `math.gcd` 即時通分約分（27L） | 維持 `misc`（字串解析模擬為主體） |
| [#593](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/593.json) | Valid Square（Medium） | 排序 6 組點對平方距離檢驗 `d0 > 0`、四邊等長與兩對角線等長（7L） | 維持 `misc`（固定 4 點幾何性質判斷） |
| [#598](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/598.json) | Range Addition II（Easy） | 求所有操作 `[a, b]` 之交集面積 `min_r * min_c`（7L） | 維持 `misc`（數學交集極值） |
| [#605](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/605.json) | Can Place Flowers（Easy） | 單趟由左至右檢查三連空位貪心種花（12L） | 維持 `misc`（陣列貪心模擬） |
| [#621](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/621.json) | Task Scheduler（Medium） | 頻率統計與貪心框架下界公式 `max(len(tasks), (max_freq - 1) * (n + 1) + max_count)`（7L） | 維持 `misc`（專屬排程計數公式） |
| [#622](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/622.json) | Design Circular Queue（Medium） | 固定長陣列環形緩衝區 `buf + head + count + capacity`（32L） | **建議與 `#641` 合評升格為 `design/ring-buffer`**（詳見下） |
| [#624](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/624.json) | Maximum Distance in Arrays（Medium） | 單遍維護跨陣列 `min_val` / `max_val` 先配對再更新（10L） | 維持 `misc`（陣列極值追蹤貪心） |
| [#628](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/628.json) | Maximum Product of Three Numbers（Easy） | 單遍維護前三大與前二小數 `O(n)` / `O(1)`（16L） | 維持 `misc`（線性極值選取） |
| [#629](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/629.json) | K Inverse Pairs Array（Hard） | 滾動 1D DP 搭配前綴滑動視窗和 `window` 優化（14L） | 維持 `misc`（專屬逆序對轉移方程，見第 4 節） |
| [#630](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/630.json) | Course Schedule III（Hard） | 依截止日排序＋最大堆反悔貪心替換最長課程（12L） | **建議與 `#502` 合評雙變體家族 `heap/greedy-schedule`**（詳見下） |
| [#638](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/638.json) | Shopping Offers（Medium） | 預過濾優惠禮包＋`@lru_cache(None)` 狀態元組記憶化搜尋（16L） | 維持 `misc`（多維有界狀態空間記憶化搜尋，非 1D 背包） |
| [#640](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/640.json) | Solve the Equation（Medium） | 等號拆邊線性解析 `x` 係數與常數項並處理無解／無限多解（34L） | 維持 `misc`（線性代數方程式解析模擬） |
| [#641](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/641.json) | Design Circular Deque（Medium） | 固定長陣列雙端環形緩衝區 `buf + head + count + capacity`（43L） | **建議與 `#622` 合評升格為 `design/ring-buffer`**（詳見下） |
| [#643](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/643.json) | Maximum Average Subarray I（Easy） | 固定寬度 `k` 滑動視窗和 `window += nums[i] - nums[i - k]`（7L） | 暫維持 `misc`（目前僅此 1 題純固定寬度數值滑窗，列為未來 `sliding-window/fixed` 觀察名單） |
| [#649](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/649.json) | Dota2 Senate（Medium） | `radiant` / `dire` 雙佇列貪心模擬淘汰並以 `+ n` 排入下輪（19L） | 維持 `misc`（雙佇列博弈模擬） |
| [#650](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/650.json) | 2 Keys Keyboard（Medium） | 試除法分解 `n` 之質因數並累加總和 `steps`（12L） | **可直接歸入既有 `math/prime-gcd_1.py`（`prime_factors`）**（詳見下） |
| [#657](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/657.json) | Robot Return to Origin（Easy） | 檢查 `U == D` 與 `L == R` 次數抵銷（3L） | 維持 `misc`（基礎計數模擬） |
| [#659](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/659.json) | Split Array into Consecutive Subsequences（Medium） | `remain` + `tails` 雙雜湊表貪心延長既有序列或新開長度 3 序列（20L） | 維持 `misc`（特定題型雙表貪心） |
| [#661](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/661.json) | Image Smoother（Easy） | 邊界夾限之 3×3 鄰域均值矩陣模擬（14L） | 維持 `misc`（基礎 2D 矩陣模擬） |
| [#665](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/665.json) | Non-decreasing Array（Medium） | 單遍檢查遞減對並在 `i > 0 and nums[i - 1] > nums[i + 1]` 時調升右側（13L） | 維持 `misc`（局部不變量貪心） |
| [#667](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/667.json) | Beautiful Arrangement II（Medium） | 前段升序 `1..n-k-1` 接後段 `[n-k, n]` 雙指標鋸齒構造（12L） | 維持 `misc`（數學構造法） |

### 3.1 重點升格／歸併評估結論

1. **直接命中既有模板（立即可收編，無須建新板）— `#650 2 Keys Keyboard` → `math/prime-gcd_1.py`**：
   - [prime-gcd_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/math/prime-gcd_1.py#L23-L33) 內建之 `prime_factors(n)` 為 `while i * i <= n: while n % i == 0: ... n //= i` 接 `if n > 1:`；而 [650.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/650.json#L29-L41) 除了將 `factors.append(i)` 改為 `steps += d` 並以 `steps` 取代列表總和外，**控制流程與終止條件與 `prime_factors(n)` 100% 逐行同構**（僅約 `3` 行改寫，密度約 `0.25–0.33`）。將 `#650` 收編至 `math/prime-gcd` 可首度實際對接 `prime_factors`，並使該家族從 `2` 題擴充至 `3` 題。
2. **評估 `#502 IPO` + `#630 Course Schedule III` → `heap/greedy-schedule`**：
   - 兩題雖同為 Hard 且皆採用「排序 + `heapq` 負值模擬最大堆」，但核心演算法骨架屬**兩個清楚區隔的子流派**：
     * **流派一（Regret-Heap 反悔貪心）**：[630.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/630.json#L37-L45) 依截止日排序、樂觀累加時間並推入 `-duration`，超時時從堆中淘汰最大耗時項目（未來適用於 `#871 Minimum Number of Refueling Stops`、`#1642 Furthest Building You Can Reach`）；
     * **流派二（Unlock-Heap 門檻解鎖貪心）**：[502.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/502.json#L40-L51) 依門檻排序、搭配單調指標 `idx` 將所有 `threshold <= w` 的候選推入最大堆並取最優 `k` 輪（未來適用於 `#857`、`#1383`、`#1834`、`#2542`）。
   - **結論**：若硬將兩題塞入同一支單一變體，會造成超過 80% 行數重寫；建議若要建立 `heap/greedy-schedule`，**應設計為雙變體家族**（`greedy-schedule_1` 對應反悔堆、`greedy-schedule_2` 對應門檻解鎖堆），或先保留至 `#857`/`#871` 登場使每支變體各有 2 題實例時再一併建置。
3. **評估 `#622 Design Circular Queue` + `#641 Design Circular Deque` → `design/ring-buffer`**：
   - 比較 [622.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/622.json#L35-L73) 與 [641.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/641.json#L33-L84)：兩者採用**完全一致的資料結構不變量**（固定陣列 `self.buf = [0] * k`、`self.head`、`self.count`、`self.capacity`）與完全一致的環形索引公式（尾寫入 `(head + count) % capacity`、尾查詢 `(head + count - 1) % capacity`、首前移 `(head + 1) % capacity`），`MyCircularQueue` 實質上是 `MyCircularDeque` 的嚴格子集（僅少 `insertFront` 與 `deleteLast`）。
   - **結論**：**高度推薦建立 `design/ring-buffer_1.py` 收編 `#622` 與 `#641`**。目前 `"Design"` 分類僅有 `1` 個 Pattern（`design/lru-cache`，且僅 `#146` 1 題），環形緩衝區是系統設計與嵌入式面試的教科書級基礎結構，建置後可將 `Design` 分類充實為 `2` 個正統家族；惟須留意 LeetCode 題庫中後續直接使用固定長度環形陣列的題目較少（大多屬一次性擴充深度有限之雙題家族）。
4. **既有高優先升格提醒**：跨期最高優先仍為 **`#347` + `#451`（及即將登場之 `#692 Top K Frequent Words`）→ `sorting/bucket-sort_1.py`**，可正式啟用前端已備妥的 `"Sorting"` 分類。

---

## 4. `#582–#667` 全部 8 題 Hard 深度審查

本區間共有 `8` 題 Hard（較上期 `5` 題明顯增加，`rating` 全為 `null`），經逐行檢驗演算法最優性、複雜度精確度、邊界條件與標註紀律，**`8/8` 邏輯正確且漸近時間皆達最優**，細節審查如下：

| 題號 | 題目 | 歸屬（非空行／密度） | 最優性／正確性／複雜度／邊界深度分析 | 發現與結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#587](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/587.json) | Erect the Fence | `misc`（16L） | Andrew 單調鏈演算法（先依 `(x, y)` 排序，再分別由左至右、右至左掃描建立下／上凸殼），關鍵於 `cross(o, a, b) < 0` 僅在嚴格順時針右轉時彈出，完整保留邊界共線點；最後 `set(map(tuple, lower + upper))` 自動處理端點重複與全共線退化情況。`6` 筆測資覆蓋單點 `[[0,0]]`、兩點、三點全共線、九宮格含內點及凹包剔除。時間 `O(n log n)`、空間 `O(n)` 最優且精確。 | **幾何嚴密、零瑕疵最優解** |
| [#591](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/591.json) | Tag Validator | `stack/matching_1`（38L, `0.21`） | 以索引游標 `i` 搭配堆疊 `stack` 線性解析：正確以 `if i > 0 and not stack: return False` 阻擋多根標籤 `<A></A><B></B>`；依序分流 `<![CDATA[`（須位於標籤內且跳過至首個 `]]>`）、`</`（彈出比對 `stack[-1] == tag`）與開始標籤（驗證 `1 <= len(tag) <= 9` 且全大寫 `A-Z`），最後 `return not stack`。`10` 筆測資覆蓋 CDATA 巢狀 `]]>`、`</A>`、無根 CDATA、10 字元過長標籤與大小寫混雜。每個字元僅掃描常數次，時間 `O(n)`、空間 `O(n)` 且標註密度僅 `0.21`。*(微註：依題目約束 `len(code) >= 1` 成立；若為防禦空字串呼叫，目前 `while i < n` 後會回傳 `True`，實戰無礙但可留意。)* | **解析無死角、模板對齊極佳** |
| [#600](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/digit/600.json) | Non-negative Integers without Consecutive Ones | `dp/digit_1`（16L, `0.38`） | 將 `n` 轉二進位字串 `bin(n)[2:]`，以 `dp(pos, prev_one, tight)` 記憶化遞迴，遇 `prev_one and d == 1` 剪枝跳過。前導零 `0` 等價於 `prev_one = False`，故無須額外維護前導零旗標。`7` 筆測資涵蓋 `n=1, 2, 3, 5, 10, 15` 及 `10^9 -> 2178309`（連 `n=0` 亦可正確回傳 `1`）。時間與空間 `O(log n)` 與 `dp/digit_1` 高度一致。*(補充：迭代式 Fibonacci 數數法可將空間壓至 `O(1)`，但 `dp/digit_1` 模板重用性與可讀性更佳。)* | **模板精準活化、狀態設計極簡** |
| [#629](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/629.json) | K Inverse Pairs Array | `misc`（14L） | 滾動一維陣列搭配滑動視窗和 `window = (window + dp[j] - (dp[j - i] if j >= i else 0)) % MOD`，利用 Python 負餘數特性安全實作模減，每輪將 `O(k)` 內層轉移壓為 `O(1)`。`8` 筆測資涵蓋 `n=1, k=0/1`、`n=3, k=0..4` 及最大規模 `n=1000, k=1000 -> 663677020`。時間 `O(n * k)`、空間 `O(k)` 正確。**效能微註**：本題以 `99.52 ms` 位居全庫第 3 慢（`10^6` 次迴圈）；若補上 `max_inv = n * (n - 1) // 2`、超界 `k > max_inv -> 0`、對稱性 `k = min(k, max_inv - k)` 及 `k == 0 -> 1` 剪枝，極端邊界可再提速。 | **轉移最優、可補對稱性早停剪枝** |
| [#630](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/630.json) | Course Schedule III | `misc`（12L） | 依 `last_day` 升序排序後以最大堆 `-duration` 執行反悔貪心：若 `total_time > last_day` 則彈出已選（含剛加入）耗時最長課程，嚴格保證相同選課數下累積時間最小化，連單課 `duration > last_day` 也能在入堆後立即彈出維持總數不變。`7` 筆測資涵蓋全部超時 `-> 0` 與經典反悔替換案例。時間 `O(n log n)`、空間 `O(n)` 最優。 | **交換論證完美、12 行精品** |
| [#632](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/632.json) | Smallest Range Covering Elements from K Lists | `heap/k-way-merge_1`（19L, `0.37`） | 最小堆維護 `(val, list_idx, elem_idx)` 並追蹤即時全域右端點 `curr_max`。由於每次彈出的 `min_val` 單調非遞減，以嚴格小於 `curr_max - min_val < best_r - best_l` 更新最佳區間即可自然在寬度平手時保留最小左端點；一旦任一串列到達末端立即 `break`。`7` 筆測資涵蓋 `k=1` 單串列、`k=4` 單元素串列、負數區間及零寬區間 `[1, 1]`。時間 `O(N log k)`、空間 `O(k)` 最優。 | **不變量嚴密、模板擴充典範** |
| [#639](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/639.json) | Decode Ways II | `dp/linear_1`（20L, `0.25`） | `ways1` 與 `ways2` 完整拆分單雙字元（含 `*`、`0`、`*0`、`**`、`a*`、`*b`）所有合法解碼權重，`prev2, prev1 = 1, ways1(s[0])` 滾動更新並每步對 `10^9 + 7` 取模，有效避免大數乘法膨脹。`10` 筆測資全面測試 `"0"`, `"0*"`, `"*0"`, `"*7"`, `"**"`, `"*1*1*0"` 與 `"**********"`。時間 `O(N)`、空間 `O(1)` 最優，標註密度僅 `0.25`。 | **邊界無漏、低密度最優實作** |
| [#664](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/664.json) | Strange Printer | `dp/interval_2`（16L, `0.44`） | 先壓縮連續重複字元為 `chars`，再以 `@lru_cache(None) dp(left, right)` 求解閉區間最小列印次數：基準 `1 + dp(left + 1, right)`，若 `chars[mid] == chars[left]` 則代表首筆列印可延伸覆蓋至 `mid`，合併拆為 `dp(left, mid - 1) + dp(mid + 1, right)`。`8` 筆測資包含單字元、全同字元 `"aaaa"`、交替 `"abacaba"` 與 49 字元長串（壓縮至實戰毫秒級）。時間 `O(n^3)`、空間 `O(n^2)` 精確（其中 `n` 為壓縮後長度 `<= len(s)`）。 | **壓縮剪枝到位、狀態轉移最優** |

---

## 5. 下一階段視窗預測（LC `#668–#745` 及 `#746+` Rating 啟動）與分級行動建議

### 5.1 區間題型分布、`#668–#745` 驗證器缺口與 `#746+` Contest Rating 銜接

1. **區間性質與跳題預測（`#668–#745`，共 `78` 題編號）**：
   - 本區間預期包含 **`0` 題 Database/SQL**（SQL 題目集中於早期 `#175–#627` 及後期 `1000+`），僅含部分付費演算法題（如 `#681, #683, #694, #702, #708, #711, #716, #723, #727, #734, #737, #742` 等），免費演算法題比例高（約 `~62–65` 題），預計第 `550` 題里程碑將落於 **`#732–#736`** 附近。
2. **`#668–#745` 將觸發之 `3` 個 P0 級驗證器新介面缺口**：
   經逐題檢查 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L525-L910) 支援範圍，以下 **3 題免費演算法題**目前尚無對應驗證掛鉤，進入實作前必須先行補齊：
   - **缺口 1 — `#690 Employee Importance`（缺 `Employee` 類別與 `employeeInputs` 轉換器）**：
     * 題目簽名為 `getImportance(self, employees: List['Employee'], id: int) -> int`，其中 `Employee` 具 `.id`、`.importance`、`.subordinates` 三個屬性。目前 `validate_solution.py` L525–L536 僅注入 `ListNode`、`TreeNode`、`Node` 與 `NestedInteger`，**尚無 `Employee` 定義與輸入轉物件流程**。
   - **缺口 2 — `#710 Random Pick with Blacklist`（缺 `randomBlacklistTest` 隨機抽樣檢驗）**：
     * 與 `#519`（`randomFlipTest`）、`#528`（`weightedPickTest`）相同，`Solution(n, blacklist).pick()` 具隨機輸出，無法直接以一般 `classCommands` 固定 `expected` 斷言；需新增 `randomBlacklistTest`（檢驗 `type(val) is int`、`0 <= val < n`、`val not in blacklist`，並於小規模白名單測試均勻分佈統計檢定）。
   - **缺口 3 — `#725 Split Linked List in Parts`（缺 `linkedListArrayOutput` 輸出轉換）**：
     * 題目簽名為 `splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]`。目前 [validate_solution.py L767–L771](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L767-L771) 與 [L902–L910](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L902-L910) 雖支援 `linkedListArrayInputs`、`linkedListOutput` 與 `treeArrayOutput`，**唯獨缺少 `linkedListArrayOutput`**（對回傳串列之每個頭節點執行 `[linked_to_list(node) for node in actual]`）。
   - *(確認已原生支援：`#676 MagicDictionary`、`#677 MapSum`、`#703 KthLargest`、`#705 MyHashSet`、`#706 MyHashMap`、`#707 MyLinkedList`、`#715 RangeModule`、`#729 MyCalendar`、`#731 MyCalendarTwo`、`#732 MyCalendarThree`、`#745 WordFilter` 皆可由既有 `classCommands` 原生支援；`#679 24 Game` 回傳 `bool` 無需浮點掛鉤；`#721 Accounts Merge` 可用 `unordered: true` 原生比對。)*
3. **`#746+` Contest Ratings 系統正式啟動注意**：
   - 確認 [data/leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 共收錄 `2,656` 筆競賽難度分，**最小題號正是 `#746 Min Cost Climbing Stairs`（`Rating: 1358.4`）**。
   - 自 `#746` 起，[fetch_problem.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/fetch_problem.py#L173-L188) 將開始寫入非空 `rating` 與 `contest`（`ContestID_en`）。務必留意：
     1. 若工作流選擇省略 `"contest"` 鍵（沿用前 501 題風格），須持續遵守「不可出現 `"contest": null` 或空字串」（[validate_solution.py L473](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L473)）；若工作流開始保留非空 `"contest"`，應確保其為非空字串；
     2. 確保生成題目 JSON 時直接寫入四捨五入至小數點後一位之 `rating`（與 [generate_index.py L96–L97](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py#L96-L97) 一致），讓 `PATTERN_INDEX.md` 的 `Rating Avg (Min–Max)` 欄位與前端難度篩選自 `#746` 起正式啟用。

### 5.2 `#668–#745` 模板活化與強化預告（清倉剩餘零引用模板）

- **零引用模板重磅破冰（`#673` 及後續）**：
  - **`#673 Number of Longest Increasing Subsequence`**：正式活化最後 3 個零引用 Pattern 之一的 **`dp/number-of-lis`（`_1` 或 `_2`）**！*(提醒：若選用 [number-of-lis_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/number-of-lis_2.py#L40) BIT 版本，注意其模板末行回傳元組 `bit.query(len(index))`，實作 `#673` 時需改為 `bit.query(len(index))[1]`；若選 `number-of-lis_1.py` 則直接回傳 `total_count`。)*
  - **`#684 Redundant Connection`（及 `#685`, `#721 Accounts Merge`）**：為 `graph/union-find` 補上第 2–4 題實戰落地；若 `#684` 或 `#721` 採類別形式，可同步活化零引用變體 **`graph/union-find_2.py`**（建議順手加上 `size`/`rank` 合併或補充複雜度說明）。
  - **`#732 My Calendar III`**：可直接於 `classCommands` 中套用 **`interval/max-overlap_1.py`**（差分掃描線，將線上 `book` 對應事件累計統計），強化目前僅 `1` 題（`#218`）的 `interval/max-overlap`（`max-overlap_2` 為離線 Min-Heap，暫不適用線上 `book`）。
  - **`#743 Network Delay Time`**：正式強化目前僅 `1` 題（`#407`）的 **`graph/dijkstra_1.py`**（並為緊隨其後的 `#787` 鋪墊 `dijkstra_2.py` / `bellman-ford_1.py` 雙零引用收官）。
- **其餘既有模板高頻覆蓋預覽**：
  - `#668 Kth Smallest Number in Multiplication Table` & `#719 Find K-th Smallest Pair Distance` → `binary-search/solution-space_1.py`
  - `#680 Valid Palindrome II` → `palindrome/standard_1.py`
  - `#687 Longest Univalue Path` → `binary-tree/dfs_3.py`（Postorder）
  - `#692 Top K Frequent Words` → 若升格 `sorting/bucket-sort` 可直接併入 `#347 + #451`
  - `#695 Max Area of Island` & `#733 Flood Fill` → `graph/dfs_3.py`（Flood-fill DFS）
  - `#704 Binary Search` → `binary-search/standard_1.py`；`#744 Find Smallest Letter Greater Than Target` → `binary-search/bound_2.py`
  - `#712 Minimum ASCII Delete Sum for Two Strings` & `#718 Maximum Length of Repeated Subarray` → `dp/lcs_1.py` / `lcs_2.py`
  - `#714 Best Time to Buy and Sell Stock with Transaction Fee` → `dp/state-machine_1.py`
  - `#739 Daily Temperatures` → `monotonic-stack/standard_1.py`
  - `#740 Delete and Earn` & `#746 Min Cost Climbing Stairs` → `dp/linear_1.py`

### 5.3 分級行動建議（P0 / P1 / P2）

#### P0 — 進入 `#668–#745` 前必修之驗證器新介面與嚴密性修補
1. **新增 `#690`、`#710`、`#725` 所需之 3 項驗證器介面（[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py)）**：
   - 實作 `Employee` 類別與 `employeeInputs` 轉換器以支援 `#690 Employee Importance`；
   - 實作 `randomBlacklistTest`（含整數型別、黑名單排除與小規模均勻性檢定）以支援 `#710 Random Pick with Blacklist`；
   - 新增 `linkedListArrayOutput` 轉換（`[linked_to_list(node) for node in actual]`）以支援 `#725 Split Linked List in Parts`。
2. **補齊既有隨機驗證器漏洞與安全隔離（延續 `audit_450.md`）**：
   - 為 `randomFlipTest`（[L669–L692](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L669-L692)）補上小網格跨輪均勻性統計檢定；
   - 移除 `weightedPickTest`（[L708](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L708)）`0.03` 與 `rectPointTest`（[L663](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L663)）`0.05` 固定下限地板，將 `isinstance(..., int)` 改為 `type(...) is int`，並為 `rectPointTest` 補上單矩形內部多點覆蓋多樣性檢查；收緊 `rand10Test`（[L888–L894](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L888-L894)）為 `trials=10000`、`±15%` 及 `type(_val) is int`；
   - 為 `isBadVersion` / `guess` / `rand7`（[L866–L881](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L866-L881)）補上 `try ... finally` 清理；於 [L747](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L747) 排除清單補齊 `QuadNode`、`NaryNode`、`DoublyChildNode`、`NestedInteger`、`Employee` 及對應轉換函式；並將 `devPreview` 同步檢查與完整 `REQUIRED_FIELDS` 納入 `validate_solution.py`。

#### P1 — 模板對齊修正與 `misc` 家族收編／升格
1. **收編 `#650` 與修正 `#647` 基準錯置**：
   - 將 [#650 2 Keys Keyboard](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/650.json) 從 `misc` 收編至既有 **`patterns/math/prime-gcd_1.py`**（對接 `prime_factors`）；
   - 修正 [#647 Palindromic Substrings](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/647.json#L30) 之 `summary` 錯引 `standard_1.py` 問題，並改以 `standard_2.py` 為基準重新精簡標註（密度可由 `0.81` 降至 `~0.38`）。
2. **落地歷史錯選修復（延續 `audit_450.md`）**：
   - 將 `#508, #543, #559, #563` 改指 `patterns/binary-tree/dfs_3.py`、將 `#572` 改指 `patterns/binary-tree/dfs_2.py` 並更新過時 `inorder` 註解；
   - 將 [#457](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/457.json#L18) 改指 `slow-fast_2.py`；將 [#377](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/knapsack/377.json#L16) 改指 `dp/knapsack_3.py`；評估將 [#486](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/486.json#L21) 重整為頂層記憶化以對齊 `dp/interval_2.py`。
3. **規劃高價值新 Pattern 家族**：
   - **第一優先**：建立 **`sorting/bucket-sort_1.py`** 收編 [#347](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/347.json)、[#451](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/451.json)（及即將登場的 `#692`），正式啟用 `"Sorting"` 分類；
   - **第二優先**：建立 **`design/ring-buffer_1.py`** 收編 [#622](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/622.json) + [#641](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/641.json)，將 `"Design"` 分類從單一 Pattern 擴充為雙柱架構；
   - **雙變體預備**：針對 [#502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/502.json) + [#630](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/630.json)，若建立 `heap/greedy-schedule`，應切分為 `greedy-schedule_1`（反悔最大堆）與 `greedy-schedule_2`（門檻解鎖最大堆）兩支變體，避免強制合併造成高改寫密度。

#### P2 — 文本微瑕、效能優化與文件同步
1. **文本與效能微調**：修正 [242.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/242.json#L38) 第 3 欄 `O(|Σ|)` 導致 `ANNO_RE` 提前拆欄問題；修正 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) `s[right` / `s[left` 截斷；為 [652.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/652.json) 增補 `1` 筆含 `None` 同根重複子樹之回歸測資；視需要為 [629.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/629.json) 補上 `k > n*(n-1)//2` 早停與對稱性剪枝、及優化歷史慢題 `#479`（`2.58 s`）與 `#488`（`0.93 s`）。
2. **文件資產與 `#746+` 流程銜接**：更新 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 中 `array/cyclic-sort` 與 `graph/dfs` 之 `devNote`，逐步補齊 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 之 `11` 處 `TODO`；並確認進入 `#746+` 時同步填入 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 之 `rating` 與合規處理 `"contest"` 欄位。
