# AlgorithmicDNA 150 題里程碑品質審查報告（LC #1–#150）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `150` 題、共 `151` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 151`；`skipped = {}`；`failed = {}`）
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `53` 個 Pattern（`37` 個 `user`、`16` 個 `auto_added`）、`90` 個 Variant（`66` 個 `user`、`24` 個 `auto_added`）
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`151/151` 全數 `[PASS]`；`devPreview` 同步率 `100%`（`151/151`）；非 `misc`（`125` 份）之 `[[core|` 數量維持 `0`；全庫維持唯讀審查，未改動 `patterns/` 或 `solutions/`

> [!NOTE]
> **`audit_100.md` 追蹤摘要**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已完整落地 LC #101–#150 所需的 `NextTreeNode`（`#116, #117`）、`GraphNode` 深拷貝檢查（`#133`）、`RandomListNode` 深拷貝檢查（`#138`）、帶環鏈結串列建構與入口比對（`#141, #142`）及 `classCommands` 狀態類別執行器（`#146`）。唯 [audit_100.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_100.md) 所列舊題清理項目（`#76` 括號截斷、`#84/#85` 改指 `standard_2.py`、`#3/#11/#30/#37/#42/#49/#51/#52/#69` 舊版 `variableMapping` 同步、`dp/interval` 拆分、`graph/dfs` 補齊與既有 `auto_added` 轉正）尚未執行，將於第 5 節併同本階段待辦一併收斂。

---

## 1. LC #101–#150 新增 `auto_added` Pattern／Variant 審查

本階段共新增 `3` 個 `auto_added` Pattern（`5` 個 Variant）及 `1` 個附屬 `auto_added` Variant（共 `6` 個新 `.py` 檔案）：

| Pattern / Variant | 覆蓋題目 | Cheetsheet 風格契合度 | 審查發現與處置建議 |
| :--- | :--- | :---: | :--- |
| `binary-tree/construct` → [construct_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/construct_1.py), [construct_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/construct_2.py) | [#105](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/105.json), [#106](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/106.json), [#108](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/construct/108.json)（及組合題 [#109](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree-construct+linked-list-slow-fast/109.json)） | **極佳** | 完全延續 [preorder-bst_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/preorder-bst_1.py) 與 [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L923-L958) 的左閉右開 `[left, right)` 分治骨架，並以 `in_idx` 雜湊表達成 `O(N)` 建樹、`construct_2` 正確先右後左。`#105`/`#106` 達 `0` 標註、`#108` 僅 `2` 處 `[MOD]`。**建議直接轉正 (`user`)**，並可回填 Cheetsheet 的兩處 `*(TODO)*` |
| `dp/state-machine` → [state-machine_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/state-machine_1.py), [state-machine_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/state-machine_2.py) | [#121](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/121.json), [#122](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/122.json), [#123](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/123.json) | **優良** | 精準對應 Cheetsheet `State Machine` 條目（`no_stock` / `have_stock` / `-math.inf`）。`state-machine_1` 使用顯式暫存 `prev_no_stock` 利於面試口述與後續延伸冷卻期（`#309`）／手續費（`#714`）；`state-machine_2` 正向迴圈 `t in range(1, k + 1)` 邏輯嚴密（同日買賣不影響「至多 `k` 次」最優性），可直接覆蓋 `#188`。小細節：`#122` 改寫為元組同步賦值 `no_stock, have_stock = (...)` 卻未標註 `[[mod]]`（計為 `0` 標註），可微調對齊模板寫法。**建議直接轉正 (`user`)** |
| `dp/linear` → [linear_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/linear_2.py) | [#139](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/139.json) | **良好（需更名定位）** | 12 行具體 Word Break 一維前綴陣列 `dp = [False] * (n + 1)` 寫法簡潔，`#139` 僅 `3` 處標註（密度 `0.23`）。但有兩點架構建議：(1) [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L913-L931) 的 Pattern 名稱仍為 `"1D Linear DP (Rolling State)"`，加入 `linear_2` 後應更名為 `"1D Linear DP"`；(2) 因 `linear_2` 具體綁定 `(s: str, word_set: set[str]) -> bool`，後續 `#279`/`#322`（金額／最值 1D DP）無法直接對齊，建議轉正時改名並預留 `linear_3` 或 `dp/knapsack`。**建議更名後轉正 (`user`)** |
| `design/lru-cache` → [lru-cache_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/design/lru-cache_1.py) | [#146](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/design/lru-cache/146.json) | **極佳** | 捨棄舊版 [lru-cache.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/design/lru-cache.ts) 的 `OrderedDict` 偷懶寫法，採面試官期望的 `DNode` + 雙向哨兵 `head`/`tail` + `dict[int, DNode]` 完整 `O(1)` 實作，`#146` 達成 `0` 標註且通過序列指令測試。（註：若未來擴展至允許 `capacity == 0` 的題目如 `#460` LFU，須於 `put` 開頭加 `if self.capacity <= 0: return` 防呆。）**建議直接轉正 (`user`)** |

---

## 2. 組合模板（Combined Patterns，`solutions/*+*/*.json`）審查

全庫至今共 `6` 份組合模板解題，**全數於 LC #101–#150 誕生**（#1–#100 為 `0` 份）。逐項核對資料夾命名、排序一致性、欄位對齊與教學品質如下：

| 題號 | 組合資料夾（字母序） | `patternIds` / `templateVariant` 順序對齊 | 標註密度 | 審查評語與細微建議 |
| :---: | :--- | :---: | :---: | :--- |
| [#109](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree-construct+linked-list-slow-fast/109.json) | `binary-tree-construct+linked-list-slow-fast` | 一致（`construct_1` + `slow-fast_1`） | `0.47` (7/15) | 以 `[left, right)` 節點指標免斷鏈切分極清晰；密度偏高主因是將陣列索引改為鏈結串列指標 (`left, right, slow, fast`) |
| [#126](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking-combination+graph-bfs/126.json) | `backtracking-combination+graph-bfs` | 一致（`combination_1` + `bfs_2`） | `0.51` (20/39) | Hard 題結合分層集合 BFS 建最短路徑 DAG（整層結束才 `word_set -= next_level`）與反向回溯，教學極清楚；`20` 處標註對 39 行雙模板 Hard 屬合理範圍 |
| [#131](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking-combination+palindrome-standard/131.json) | `backtracking-combination+palindrome-standard` | 一致（`combination_1` + `standard_1`） | `0.30` (7/23) | 典範級組合寫法！`is_palindrome(left, right)` 原地雙指標避免額外切片，密度僅 `0.30`。（微調：`variableMapping` 值缺少開頭變數名，可與其餘 5 題統一格式） |
| [#143](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list-reverse+linked-list-slow-fast/143.json) | `linked-list-reverse+linked-list-slow-fast` | 一致（`reverse_1` + `slow-fast_1`） | `0.43` (10/23) | 切中點 → 反轉後半 → 交替合併三階段層次分明；`slow-fast_1` 與 `reverse_1` 幾乎零改動，密度高於 `0.40` 僅因第 3 階段穿插邏輯逐行標 `[NEW]` |
| [#148](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list-basic+linked-list-slow-fast/148.json) | `linked-list-basic+linked-list-slow-fast` | 一致（`basic_2` + `slow-fast_1`） | `0.26` (7/27) | `merge()` 與 `basic_2.py` 1-to-1 零標註複用，僅標出 `fast = head.next` 避開兩節點無限遞迴的關鍵微調，**全組合題最佳範例** |
| [#149](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap-lookup+math-prime-gcd/149.json) | `hashmap-lookup+math-prime-gcd` | 一致（`lookup_1` + `prime-gcd_2`） | `0.46` (13/28) | `gcd` 1-to-1 複用、`dx > 0` 斜率正規化正確；缺點為 `variableMapping` 出現複合鍵 `"x1, y1"` 與 `"dx, dy"`，且內層座標處理逐行標 `[NEW]` 偏細碎 |

- **規範遵循總評**：`6/6` 資料夾皆嚴格以 `+` 串接且符合 **Pattern 字母順序**（`patternIds` 與目錄完全一致），`6/6` `templateVariant` 陣列長度與順序皆精準對齊 `patternIds`。建議在 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 加入自動檢查，強制驗證組合題目錄名稱與 `templateVariant[i]` 對應 `patternIds[i]` 的順序一致。

---

## 3. 新增 `solutions/misc/` 審查（LC #101–#150 共 4 題）

LC #101–#150 的 `misc` 題數出現顯著斷崖式下降：由 `#1–#50` 的 **`12` 題（`24.0%`）**、 `#51–#100` 的 **`10` 題（`20.0%`）**，大幅降至 **`4` 題（`8.0%`）**（全庫累計 `26/151`，佔 `17.2%`），顯示主要演算法骨架覆蓋率已趨成熟；且此 `4` 題統一使用 `[[new|...]]`（與 `#51–#100` 一致，僅 `#1–#50` 的 `12` 題仍用 `[[core|...]]`）。

| 題號 | 題目（難度） | 解法核心 | 歸類結論與建議 |
| :---: | :--- | :--- | :--- |
| [#134](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/134.json) | Gas Station（Medium） | 單趟貪婪虧損重設（`total_tank` / `curr_tank` / `start`） | **維持 `misc`** |
| [#135](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/135.json) | Candy（Hard） | 雙向貪婪約束傳遞（左→右、右→左兩趟掃描） | **維持 `misc`** |
| [#136](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/136.json) | Single Number（Easy） | XOR 自反抵銷（`ans ^= num`，4 行核心） | **暫留 `misc`** |
| [#137](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/137.json) | Single Number II（Medium） | 雙遮罩模 3 位元狀態機（`ones, twos`，6 行核心） | **暫留 `misc`** |

- **Greedy（`#134`, `#135`）建議維持 `misc`**：區間貪婪已歸入 `interval/*`、股票貪婪已歸入 `dp/state-machine`，其餘 Greedy 題（如虧損重設 vs 雙向約束傳遞）彼此毫無共通程式碼骨架，強設 `greedy/basic` 模板只會重演高改寫率的抽象回呼反模式。
- **Bit Manipulation（`#136`, `#137`）建議暫留 `misc`**：`#136` 的 XOR 累加與 `#137` 的模 3 位元狀態機在結構上無法由單一骨架自然推導，且 [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 並無獨立 Bit Manipulation 模板章節。建議待推進至 LC `#250–#300`（歷經 `#190, #191, #201, #231, #260, #268`）後，再評估是否需整理輕量多變體的 `bit/tricks`（如 `xor_1` / `kernighan_2`），現階段不為 4–6 行小技巧過度切分模板。

---

## 4. 全庫量化巡檢與 LC #101–#150 代表題抽查

### 4.1 跨里程碑量化指標對照

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`24.0%`) | `0.293` | `5.05` | `8` | `11` |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` |
| **LC #101–#150** | `50` | `46` | `4` (`8.0%`) | `0.308` | `5.00` | `9` | `16` |
| **全庫合計** | **`151`** | **`125`** | **`26` (`17.2%`)** | **`0.301`** | **`4.92`** | **`24`** | **`39`** |

- **標註品質與語法安全**：LC `#101–#150` 全數 `50` 題的 `ANNO_RE` 括號結構與 Python 編譯皆正常，**新增段零截斷缺陷**（全庫僅 `#76` 尚待修復）；`0` 標註題增至 `24` 題（LC `#101–#150` 新增 `#105, #106, #112, #113, #122, #124, #141, #142, #146`）。
- **Schema 輕微回退**：LC `#101–#150` 有 `12` 份檔案（`#105, #106, #108, #109, #123, #126, #131, #139, #143, #146, #148, #149`）重新夾帶了 `"contest": null`（變成 18 欄，與其餘 139 份的 17 欄不一致）。
- **`variableMapping` 鍵名規範**：LC `#101–#150` 僅有 `2` 題出現複合鍵——[#130](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/130.json)（`"n / graph"`, `"node / neighbor"`）與 [#149](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap-lookup+math-prime-gcd/149.json)（`"x1, y1"`, `"dx, dy"`）；另 [#138](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/138.json) 與 [#147](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/147.json) 出現英文 `"added: ..."` 說明，建議日後統一為繁中格式。

### 4.2 代表題抽查摘要（全 9 題 Hard + Design `#146` + 高密度樣本）

- **模板高度契合組（Hard／Design 表現極穩健）**：
  - [#124](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/path-sum/124.json)（Hard，密度 `0.00`）：與 `path-sum_4.py` 完全 1-to-1 吻合，測資涵蓋全負節點（`[-3]`、`[-2,-1,-3]`）並詳註最壞鏈狀樹空間 `O(H) = O(N)`。
  - [#123](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/state-machine/123.json)（Hard，密度 `0.09`）：僅新增 `k = 2` 即完整對齊 `state-machine_2.py`。
  - [#146](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/design/lru-cache/146.json)（Medium Design，密度 `0.00`）：與 `lru-cache_1.py` 1-to-1 吻合，完整通過 `classCommands` 多輪 `get`/`put` 淘汰驗證。
  - [#115](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/115.json)（Hard，密度 `0.33`）、[#132](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/132.json)（Hard，密度 `0.40`）、[#140](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/140.json)（Hard，密度 `0.45`）：對雙字串狀態轉移、中心擴展結合前綴最小切割 DP（`dp[0] = -1` 哨兵）與死路記憶化剪枝的改寫皆準確清晰；唯一小瑕疵是 `#132` 的 `variableMapping` 對 `"s"` 與 `"expand_from_center"` 僅重複識別字而未補中文說明。
- **高標註密度（`> 0.40`）成因分層檢視**：
  - **合理高比例（短碼題或跨問題改寫）**：[#118](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/118.json)、[#119](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/119.json)、[#120](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/120.json) 因主體僅 `7` 行，改為三角形／滾動 1D 轉移佔 `5/7`（`0.71`），實屬精煉；[#128](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/128.json)（`9/11` = `0.82`）將 Two Sum 字典改為連續序列起點集合掃描；[#127](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/127.json)（Hard，`13/22` = `0.59`）則將鄰接表展開為 26 字母隱式圖變換，說明具高度教學價值。
  - **模板缺口所致膨脹（應補模板）**：[#130](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/130.json)（`17/23` = `0.74`）因缺乏 2D 網格 Flood-Fill／`graph/dfs` 模板，硬套鄰接表單源 `graph/bfs_1.py` 導致幾乎整段重標；[#147](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/147.json)（`13/20` = `0.65`）則是將早退與指標重接拆成逐行 `[NEW]` 而略顯細碎。

---

## 5. LC #151–#200（含 #208）前瞻整備與行動建議

LC `#151–#200` 將首度密集遭遇**付費牆題**（如 `#156–#159, #161, #163, #170, #186`）與**非演算法分類題**（Database SQL `#175–#185, #196–#197`；Shell `#192–#195`），同時會出現多類新型資料結構與交互式設計題。建議依以下優先級預先強化工具與模板庫：

### 5.1 P0 — 進入 LC #151 前必補的腳本修復

1. **修正 [fetch_problem.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/fetch_problem.py#L218-L234) 連續跳題截斷風險**：
   - 現行 `fetch_problem_detail` 已正確依序檢查 `category != "Algorithms"`（回傳 `non_algorithm:<category>`）與 `isPaidOnly`（回傳 `paid_only`）。
   - **實戰風險**：`--next N` 的掃描迴圈限制為 `while len(batch) < args.next and scanned < args.next * 10:`。當推進至 **`#175–#186`（連續 12 題略過：11 題 Database + 1 題 paid_only）** 時，若以 `--next 1` 抓題，`scanned` 上限僅 `10` 次便會提前中止並回傳 `0` 題（若忘記加 `--update-skipped` 更會每次重打 10 次 GraphQL 並原地空轉）；另 `lookup_slug_by_id` 僅取 `limit: 20` 搭配 `searchKeywords: str(problem_id)`，在 `categorySlug: ""` 全站搜尋下有較小機率因數字關鍵字碰撞超過 20 筆而漏失。建議將上限提高至 `max(args.next * 25, 50)`（並可考慮先比對題號），且執行時務必攜帶 `--update-skipped`。
2. **補齊 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 的 LC #151–#200 驗證器缺口**：
   - **`#173` Binary Search Tree Iterator（`BSTIterator(root)`）**：現行 `run_class_commands`（L319-L330）直接執行 `target_cls(*arg)`，無法將 `BSTIterator` 建構子輸入的層序陣列（如 `[[7, 3, 15, null, null, 9, 20]]`）轉換為 `TreeNode`。須新增建構子樹參數轉換（例如透過 `initTreeArg` / `classTreeArgs` 旗標於 `cmd == entry_name` 時對 `arg[idx]` 套用 `list_to_tree`）。
   - **`#160` Intersection of Two Linked Lists（`getIntersectionNode(headA, headB)`）**：現行 `list_to_linked` 各自獨立建鏈且無物件身份驗證。須新增「依 `(listA, listB, skipA, skipB)` 建構**共享同一尾段 `ListNode` 物件參考**」的 helper（如 `build_intersecting_linked_lists`），並驗證回傳節點物件與預期交點 `actual is expected_node`（避免同值非交點節點誤判）。
   - （備註：`#155 MinStack` 與 `#208 Trie` 已可直接由現行 `classCommands` 驗證；`#189 Rotate Array` 可用 `inPlaceArg`；`#187` 可用 `unordered`。）

### 5.2 P1 — 缺失模板預備與驗證彈性增強

1. **補齊 `graph/dfs`（含 2D Grid Flood-Fill 變體）**：
   - [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md#L287-L289) 的 `Graph -> DFS` 仍為 `*(TODO)*`，直接導致 `#130` 標註密度膨脹至 `0.74`。進入 **`#200 Number of Islands`**（及後續 `#417, #695`）前，應新增 `patterns/graph/dfs_1.py`（鄰接表 `visited` 遞迴 DFS）與 `dfs_2.py`（4 方向 2D 網格原地標記 Flood-Fill DFS，與保留還原動作的 `backtracking/grid_1.py` 明確區隔）。
2. **增強 `validate_solution.py` 多解容錯（`expectedAny`）**：
   - 支援 **`#162 Find Peak Element`**（多峰值陣列任一回傳皆合法）以及回溯修補 `#108/#109` 的多組平衡 BST 合法輸出。
3. **擴充與重整既有模板定位**：
   - **`#173 BSTIterator`**：可直接對齊既有 [dfs_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/dfs_1.py#L9-L19) 的 `inorder_iterative`（將左斜壓棧拆為 `_push_left`），無須另立重複模板。
   - **`#155 MinStack`**：評估歸入 `design/min-stack`（延續 `design/` 家族對齊面試高頻設計題）或留存 `misc`；`#208 Trie` 則可預先參考 [trie/basic.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/trie/basic.ts) 整理純 Python 版 `patterns/trie/basic_1.py`（覆蓋 `#208, #211, #212`）。
   - **`dp/linear` 與 `dp/knapsack`**：將 `dp/linear` 更名為 `"1D Linear DP"`；`#198 House Robber` 可複用 `linear_1.py`，後續 `#279`／`#322` 可對齊 Cheetsheet `Knapsack *(TODO)*` 或新增通用 `linear_3.py`。

### 5.3 P2 — 雙里程碑累積技術債一次清倉（建議於啟動 #151 前執行）

- **修復既有與新增資料缺陷**：修復 `#76` 的 `s[right`／`s[left` 括號截斷；將 `#84`、`#85` 的 `templateVariant` 改指 `standard_2.py`；清除 `#105–#149` 共 `12` 題殘留的 `"contest": null`；同步 [audit_100.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_100.md) 所列 `9` 題舊版 `variableMapping`（及補齊 `#130, #149` 單一識別字鍵名與 `#132` 缺漏說明）；依 `audit_100.md` 拆解 `dp/interval` 為通用 `[left, right]` 切分與雙字串版本。
- **Registry 批次轉正**：將通過審查的新增模板（`binary-tree/construct`, `dp/state-machine`, `design/lru-cache`, 更名後的 `dp/linear`）與 `audit_100.md` 確認無爭議之舊 `auto_added` 項目批次轉正為 `origin: "user"`，清空審查佇列。
- **補全 `validate_solution.py` 靜態防護**：將 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` 納入 `REQUIRED_FIELDS` 並禁止多餘 `"contest"` 鍵；加入組合題目錄名／`patternIds`／`templateVariant` 順序一致性檢查、說明文字未閉合 `[` 檢查（防止 `#76` 類截斷），以及非 `misc` 複合 `variableMapping` 鍵名警告。
