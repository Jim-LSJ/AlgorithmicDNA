# AlgorithmicDNA 100 題里程碑品質審查報告（LC #1–#100）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `100` 題、共 `101` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 101`；`skipped = 0`）
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `50` 個 Pattern（`37` 個 `user`、`13` 個 `auto_added`）、`84` 個 Variant（`66` 個 `user`、`18` 個 `auto_added`）
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`101/101` 全數 `[PASS]`；`devPreview` 同步率 `100%`（`101/101`）；全庫皆維持唯讀審查，未改動 `patterns/` 或 `solutions/`

---

## 1. `audit_50.md` P0／P1 修復追蹤驗證

對比 [audit_50.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_50.md) 所列 P0／P1 項目與現行 `101` 份解題 JSON、驗證腳本及模板庫，修復落實狀況如下：

| 追蹤項目 | 驗證結果 | 現況與殘留問題 |
| :--- | :---: | :--- |
| **`validate_solution.py` 二元樹支援** | **已落地** | [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L70-L104) 已補齊 `list_to_tree`、`tree_to_list` 與 `treeInputs`／`treeOutput`／`treeArrayOutput`，LC `#94–#100` 與 `#95` 均通過實測 |
| **Schema 嚴格檢查與批次清洗** | **已落地（小缺口）** | `101/101` 皆統一為 17 個標準頂層欄位；`variableMapping` `101/101` 為 `dict`；`summary` `101/101` 為繁中 `str`；孤立欄位 `contest` 與 `complexity.explanation` 已全數清除。唯 `REQUIRED_FIELDS` 仍只列 12 欄，尚未納入 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` |
| **非 `misc` 禁絕 `[[core]]`** | **已落地** | `79/79` 非 `misc` 題的 `[[core|` 數量已歸 `0`；`101/101` `devPreview` 同步率 `100%`。（註：全零標註題由 `6` 題增至 `15` 題，包含 `#1, #21, #23, #33, #35, #46, #47, #50, #53, #56, #62, #70, #77, #87, #92`，均屬與模板 1-to-1 吻合） |
| **重構 5 個回呼風格模板** | **模板已修，JSON 未同步** | `constraint_1.py`、`variable_2.py`、`lookup_2.py`、`converging_1.py`、`same-direction_1.py` 皆已改為具體命令式 Python 骨架；**但多份舊 JSON 的 `variableMapping` 與標註說明未隨模板同步更新**（見下方清單） |
| **既有無爭議 `auto_added` 轉正** | **未執行** | LC `#1–#50` 的 `8` 個 `auto_added` Pattern（含 `lookup_1`、`converging_2`、`matching_1`、`k-way-merge_1`、`cyclic-sort_1`、`fast-pow_1` 等）與 `variable_2` 仍全數標記為 `auto_added` |

> [!WARNING]
> **模板重構後的跨檔案脫鉤清單（建議立即同步）**：
> 1. **`backtracking/constraint`（[#37](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/37.json), [#51](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/51.json), [#52](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/52.json)）**：[constraint_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/backtracking/constraint_1.py) 已重寫為 `solve_n_queens(n)`（變數為 `cols, diag1, diag2, count, backtrack, row, col`），但三題 `variableMapping` 仍殘留舊回呼鍵名（`slots, idx, candidates, can_place, place / undo`），且 `#51`、`#52` 的 `[[mod]]` 說明仍在對照舊版「回傳 True／False 短路」骨架（實際上重構後的 `constraint_1.py` 與 `#52` 幾乎 1-to-1 吻合）。
> 2. **`sliding-window/variable`（[#3](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/3.json), [#30](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/30.json)）**：[variable_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_2.py) 已改用 `s` 並移除 `is_valid`，但 `#3`、`#30` 仍殘留 `"seq"`，`#30` 仍殘留 `"is_valid"`。
> 3. **`two-pointers/converging`（[#11](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/11.json), [#42](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/42.json)）**：[converging_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/two-pointers/converging_1.py) 參數為 `height`，兩題仍映為 `"nums"`。
> 4. **`hashmap/lookup`（[#49](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/49.json)）**：[lookup_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/hashmap/lookup_2.py) 已具體化為 `strs / word`，`#49` 仍殘留 `"items" / "item"`；且 Pattern 名稱仍為 `"HashMap Complement Lookup"`，建議對齊語義改名或將分組拆分至 `hashmap/grouping`。

---

## 2. LC #51–#100 新增 Pattern／Variant 審查

此階段共新增 `5` 個 `auto_added` Pattern（`5` 個 Variant）、`2` 個附屬 `auto_added` Variant，以及 `1` 個依使用者要求新增的 `user` Pattern（`2` 個 Variant）：

| Pattern / Variant | 覆蓋題目 | Cheetsheet 風格契合度 | 審查發現與處置建議 |
| :--- | :--- | :---: | :--- |
| `dp/kadane` → [kadane_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/kadane_1.py) | [#53](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/kadane/53.json) | 優良 | 8 行具體命令式寫法，`nums[0]` 初值與索引迴圈精準（避開切片 `O(N)` 空間），與 `dp/linear` 分工明確 | **直接轉正 (`user`)** |
| `dp/grid` → [grid_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/grid_1.py) | [#62](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/62.json), [#63](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/63.json), [#64](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/64.json) | 優良 | 10 行具體網格填表，顯式初始化首列／首欄讓 `#63`、`#64` 皆能自然改寫邊界邏輯 | **直接轉正 (`user`)** |
| `dp/linear` → [linear_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/linear_1.py) | [#70](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/70.json), [#91](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/91.json) | 優良 | 8 行 `prev2 / prev1` 滾動狀態簡潔具體，`#91` Decode Ways 延伸改寫極自然 | **直接轉正 (`user`)**（後續可為 `#139`/`#198` 補 `linear_2` 陣列版） |
| `sliding-window/variable` → [variable_3.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_3.py) | [#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json) | 優良 | 與 [variable_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_1.py) 採用一致的 `# expand` / `# shrink while valid & update` 具體風格，補足最短合法視窗模板 | **直接轉正 (`user`)** |
| `backtracking/grid` → [grid_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/backtracking/grid_1.py) | [#79](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/grid/79.json) | 優良 | 24 行具體四方向原地標記／復原回溯，高度契合 [Cheetsheet](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 風格 | **直接轉正 (`user`)**；同步 `#79` 的 `board/word` 對照說明 |
| `monotonic-stack/standard` → [standard_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/monotonic-stack/standard_2.py) | （理應覆蓋 [#84](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/84.json), [#85](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/85.json)） | 優良 | 10 行「索引＋尾端 `0` 哨兵」寫法極精煉；**但 `#84` 與 `#85` 仍錯誤指向 `standard_1.py`**，導致 `#84` 標註密度高達 `0.73` | **轉正 (`user`)**，並立即將 `#84`、`#85` 的 `templateVariant` 改指 `standard_2.py` |
| `dp/interval` → [interval_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/interval_1.py) | [#87](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/87.json), [#95](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/95.json), [#96](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/96.json) | **過於特化** | 模板直接照搬 `#87` Scramble String 的雙字串 `(i1, i2, length)` + `Counter` 剪枝 + 交換分支；造成 `#95`（`dp(left, right)`）與 `#96`（1D 卡塔蘭數 `dp(length)`）完全無法對齊模板變數 | **拆分／重構後再轉正**：將通用單區間 `[left, right]` 切分 DP 抽為 `interval_1.py`（覆蓋 `#95`、未來 Burst Balloons／Matrix Chain），將 `#87` 雙字串切分改列為 `interval_2.py` |
| `binary-search/solution-space` → [solution-space_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-search/solution-space_1.py), [solution-space_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-search/solution-space_2.py) | [#69](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/solution-space/69.json) | 良好（微帶抽象參數） | 半開區間 `[low, high + 1)` 與 `bound_1/2` 一致，最小化／最大化可行解分工清晰。兩點建議：(1) `is_feasible` 參數略偏回呼，可在註解說明無解時分別回傳 `high + 1` 與 `low - 1` 的邊界語義；(2) **`#69` 仍殘留 `bound_2.py` 的 `nums`／`target` 映射與說明**，須改對齊 `low, high, is_feasible` | **保留 (`user`)**，並修正 `#69` 的 `variableMapping` 與 `[[mod]]` 說明 |

---

## 3. 新增 `solutions/misc/` 審查（LC #51–#100 共 10 題）

目前 [solutions/misc/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc) 總數達 `22` 題（佔全庫 `21.8%`），其中 LC `#51–#100` 新增以下 `10` 題：

| 題號 | 題目 | 解法核心 | 歸類審查結論 |
| :---: | :--- | :--- | :--- |
| [#54](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/54.json) | Spiral Matrix | 四邊界閉區間 `[top, bottom]`, `[left, right]` 順時針剝層 | **矩陣模擬觀察群組**（與 `#59` 高度共用骨架） |
| [#58](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/58.json) | Length of Last Word | 由右至左跳過尾隨空白並計數 | **維持 `misc`**（純字串掃描） |
| [#59](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/59.json) | Spiral Matrix II | 與 `#54` 相同的四邊界閉區間順時針填入 `1..n^2` | **矩陣模擬觀察群組**（與 `#54` 高度共用骨架） |
| [#60](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/60.json) | Permutation Sequence | 康托展開／階乘進位制 `divmod(k, fact[rem])` | **維持 `misc`**（特定數學／組合計數法，非通用回溯） |
| [#65](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/65.json) | Valid Number | `seen_digit / seen_dot / seen_exp` 單趟有限狀態機 | **維持 `misc`**（Ad-hoc 語法解析狀態機） |
| [#66](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/66.json) | Plus One | 由右至左進位模擬＋全 `9` 補前導 `1` | **維持 `misc`**（基礎陣列進位） |
| [#67](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/67.json) | Add Binary | 雙指標由低位至高位二進位直式加法 | **維持 `misc`**（算術直式模擬） |
| [#68](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/68.json) | Text Justification | 貪婪裝行與 `divmod` 餘數空白均分模擬 | **維持 `misc`**（純字串排版模擬 Hard） |
| [#73](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/73.json) | Set Matrix Zeroes | 第一列／第一行作為 `O(1)` 原地置零標記 | **維持 `misc`**（題目專屬原地標記技巧） |
| [#89](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/89.json) | Gray Code | 位元反射格雷碼公式 `i ^ (i >> 1)` | **維持 `misc`**（數學位元公式） |

**關於 Matrix Simulation（`#48, #54, #59, #73`）是否獨立為 `matrix/simulation`**：
- **建議「不強行將 4 題塞入同一個 `matrix/simulation` 模板」**。原因在於程式碼骨架差異過大：`#48`（轉置＋列反轉）與 `#73`（首列／首行旗標置零）沒有共通的程式結構，若硬套單一模板只會導致 60%–80% 標紅改寫，違背模板對照學習本意。
- **較佳折衷方案**：
  1. 若要拆出模板，**僅針對四邊界螺旋遍歷獨立 `matrix/spiral`**（覆蓋 `#54`、`#59` 與後續 `#498`、`#885`、`#2326`），`#48` 與 `#73` 則繼續留存 `misc`。
  2. 更輕量的做法是在前端對 `misc` 提供依 `officialTags`（如 `Matrix`、`String`、`Math / Bit Manipulation`）的二級篩選標籤，免除過度細碎的單題模板。
- **Misc 格式統一事項**：LC `#1–#50` 的 `12` 份 `misc` 全部使用 `[[core|...]]`，而 LC `#51–#100` 的 `10` 份 `misc` 全部改用 `[[new|...]]`（導致前者 `devPreview` 完全沒有 `# <-` 註解而後者滿版 `# <- [NEW]`），建議統一規範；此外 `misc` 的複合鍵名（如 `"top / bottom"`、`"m, n"`、`"i ^ (i >> 1)"`）仍常見，若前端欲聯動變數高亮需改為單一識別字。

---

## 4. LC #51–#100 解題品質量化巡檢與代表性抽查

全庫 `101` 份解題平均標註密度維持穩定：LC `#1–#50` 非 `misc` 平均 `0.29`（`5.1` 處／檔），LC `#51–#100` 非 `misc` 平均 `0.30`（`4.7` 處／檔）。但仍有 **12 份 LC `#51–#100` 非 `misc` 解答高於 `0.40` 軟性上限**（`#51, #52, #63, #71, #72, #76, #84, #85, #86, #88, #97, #99`；連同 `#1–#50` 的 11 份共 23 份），抽樣檢查 Hard（`#51, #52, #60, #65, #68, #76, #84, #85, #87`）與 Tree（`#94–#100`）發現以下具體缺陷：

1. **Regex 截斷 Defect — [#76](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json)（密度 `0.67`，18/27 行）**：
   - `annotatedCode` 中 `[[mod|ch = s[right]|...|取出右指標新加入視窗的字元 s[right]]` 與 `s[left]]` 的中文解說結尾與結尾符 `]]` 少了一個 `]`（應為 `s[right]]]` 但又會觸發 `ANNO_RE` 的非貪婪 `.+?` 提前截斷 `]]`），導致 `devPreview` 與前端 tooltip 顯示殘缺的 `s[right` 與 `s[left`！建議將說明改寫為避免結尾出現 `]`（如 `s[right] 字元`），並合併重複的計數標註壓低密度。
2. **錯指舊版模板 — [#84](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/84.json)（`0.73`，8/11 行）與 [#85](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/85.json)（`0.69`，11/16 行）**：
   - 兩題解法與哨兵設計皆極精良，但因 `templateVariant` 仍指向 `standard_1.py` 而非已存在的 `standard_2.py`，造成全庫最高標註密度。切換至 `standard_2.py` 後 `#84` 可直接降為 `0` 標註。
3. **行內嵌套中括號語法 — [#97](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/97.json)（`0.64`，9/14 行）**：
   - 延續 `#10`、`#44` 的 `dp = [[[[mod|False|...]] ...]]` 寫法，建議連同 `#10`、`#44` 改為標記整個初始化表達式以提升可讀性。
4. **過度拆行標註 — [#86](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/86.json)（`0.63`）、[#99](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/99.json)（`0.47`）、[#63](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/grid/63.json)（`0.42`）**：
   - 如 `#63` 將 `if obstacleGrid[i][0] == 1:` 與下一行 `break` 分拆為兩條 `[NEW]`；`#99` 將 `if not first:` 與 `first = prev` 疊加 3 層 `[NEW]`；`#86` 將每個鏈結重接步驟逐行標紅綠。建議採「語義區塊合併標註」。
5. **Tree 題型（[#94](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/94.json), [#98](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/98.json), [#99](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/99.json), [#100](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/dfs/100.json)）表現穩健**：
   - 皆正確對齊 `dfs_1.py`（中序）與 `dfs_2.py`（前序），時間／空間複雜度（含鏈狀樹最壞 `O(H) = O(N)`）與測資覆蓋完整。

---

## 5. LC #101–#150 前瞻佈局與行動建議

### 5.1 P0 — 進入 LC #101 前必做的測試引擎與資料修復

1. **補齊 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 的 LC #101–#150 專屬資料結構與驗證器**：
   - **`NextTreeNode`（`#116`, `#117` Populating Next Right Pointers I & II）**：支援含 `.next` 指標的樹節點與逐層 `#` 序列化驗證。
   - **`GraphNode`（`#133` Clone Graph）**：新增 `Node(val, neighbors)`、無向圖鄰接表雙向轉換 helper（`adj_to_graph` / `graph_to_adj`），並**強制驗證深拷貝節點物件身份（`cloned is not orig`）**，防止直接回傳原圖節點混過測試。
   - **`RandomListNode`（`#138` Copy List with Random Pointer）**：新增含 `random` 指標的鏈結串列建構與序列化（`[[val, random_idx], ...]`），同樣須驗證深拷貝物件身份。
   - **帶環鏈結串列建構器（`#141`, `#142` Linked List Cycle I & II）**：`list_to_linked` 目前僅能建構無環串列；須支援依 `pos` 參數將尾節點連回指定索引節點，並針對 `#142` 提供「回傳節點是否等於預期入口節點物件」的檢查。
   - **狀態式類別指令執行器（`#146` LRU Cache）**：目前驗證器僅支援無狀態的 `Solution().entryPoint(**kwargs)`，無法驗證 `["LRUCache", "put", "get", ...]` 型序列呼叫測試。
   - **多解二元樹彈性驗證（`#108`, `#109` Convert Sorted Array/List to BST）**：高度平衡 BST 合法答案不唯一，建議支援 `expectedAny` 或自訂 `is_balanced + inorder == nums` 驗證模式。
2. **修復本次審計發現的 P0 錯位與 Bug**：
   - 將 `#84`、`#85` 改指 `patterns/monotonic-stack/standard_2.py`。
   - 同步 `#37, #51, #52`（對齊重構後 `constraint_1.py`）、`#69`（對齊 `solution-space_2.py`）、`#3, #30`（`variable_2.py`）、`#11, #42`（`converging_1.py`）、`#49`（`lookup_2.py`）的 `variableMapping` 與過時標註說明。
   - 修正 `#76` 的 `s[right` / `s[left` 括號截斷，並在 `validate_solution.py` 新增檢查防止標記解說文字內部含有未成對 `]` 導致截斷。

### 5.2 P1 — LC #101–#150 缺失模板預備清單

現行 `patterns/` 已覆蓋 Level Order BFS（`#102, #103, #107`：`binary-tree/bfs_2.py`）、Path Sum（`#112, #113, #124`：`path-sum_1/2/4`）、Word Ladder BFS（`#126, #127`：`graph/bfs_2.py`）與 Cycle Detection（`#141, #142`：`slow-fast_2.py`），**但仍缺以下高頻核心骨架（多數對應 Cheetsheet 的 `*(TODO)*` 與舊前端 `src/data/patterns/` 既有規劃）**：

| 預計題目 | 建議新增／補齊模板 | 說明 |
| :--- | :--- | :--- |
| `#105`, `#106` Construct Binary Tree | `binary-tree/construct`（`construct_1.py` / `_2.py`） | 補齊 Cheetsheet 中序＋前序／後序建樹 `*(TODO)*`（`inorder_idx` 雜湊表 `O(N)` 建樹） |
| `#121`, `#122`, `#123` Best Time to Buy & Sell Stock | `dp/state-machine`（`state-machine_1.py`） | 補齊 Cheetsheet `State Machine` 純文字章節，對應 `hold / unhold` 狀態轉移 |
| `#130` Surrounded Regions, `#133` Clone Graph | `graph/dfs`（`dfs_1.py`） | 補齊 Cheetsheet `Graph -> DFS` `*(TODO)*`（鄰接表 `visited` 遞迴與邊界 flood-fill） |
| `#139` Word Break（及後續 `#198`, `#322`） | `dp/linear` → `linear_2.py` | 1D 陣列版前綴／狀態 DP（`dp = [False] * (n + 1)`），補齊滾動變數無法覆蓋依賴任意前驅的 1D DP |
| `#146` LRU Cache | `design/lru-cache`（`lru-cache_1.py`） | `OrderedDict` 或「雙向鏈結串列＋HashMap」骨架（`public/patterns/design.png` 與前端 `lru-cache.ts` 已就緒） |
| `#95`, `#131`, `#132`（Interval / Partition DP） | 重構 `dp/interval`（通用 `interval_1.py` + 雙字串 `interval_2.py`） | 將通用 `[left, right]` 切分／區間 DP 抽離 `#87` 特化邏輯 |

### 5.3 P2 — Registry 治理與自動化防呆

- **批次轉正無爭議模板**：將通過審查的既有 `8` 個 `auto_added` Pattern（或先對 `hashmap/lookup` 改名／拆分後）與本批確認符合風格的 `dp/kadane`、`dp/grid`、`dp/linear`、`backtracking/grid`、`sliding-window/variable_3`、`monotonic-stack/standard_2` 轉正為 `origin: "user"`，保持 `auto_added` 審查佇列精簡。
- **補全 `validate_solution.py` 靜態防呆**：將 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` 納入 `REQUIRED_FIELDS`；新增「`variableMapping` 鍵名不得含 `,` / `/` / 空白（非 `misc`）」警告，以及「非 `misc` `variableMapping` 至少需涵蓋主要模板參數」之提醒，避免重構模板後再次發生靜默脫鉤。
