# AlgorithmicDNA 50 題里程碑品質審查報告（LC #1–#50）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `50` 題、共 `51` 份解題 JSON；`nextProblemId = 51`；`skipped = 0`）
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `44` 個 Pattern（`36` 個 `user`、`8` 個 `auto_added`）、`75` 個 Variant（`64` 個 `user`、`11` 個 `auto_added`）
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`51/51` 全數 `[PASS]`，`devPreview` 同步率 `100%`

---

## 1. Auto-Added Patterns & Variants 審查

目前 `auto_added` 共包含 **8 個獨立 Pattern（10 個 Variant）** 與 **1 個附屬於既有 Pattern 的 Variant**（[variable_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_2.py)），合計 11 個檔案。

**核心發現：風格分裂（Style Bifurcation）**
- **6 個檔案**完全符合 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 的「具體命令式 Python 骨架」風格，可直接轉正為 `user`。
- **5 個檔案**引入了高階回呼函式（`is_valid`、`key_fn`、`should_move_left`、`should_keep`、`candidates/can_place/place/undo`），與 Cheetsheet 風格背離，且在前端左右對照時缺乏可直觀追蹤的具體狀態，導致多題解答出現變數映射錯位或強制硬塞 `[[core]]` 標籤。

| Pattern / Variant | 覆蓋題目 | 重用性 | 風格與命名評估 | 處置建議 |
| :--- | :--- | :---: | :--- | :--- |
| `sliding-window/variable` → [variable_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_2.py) | [#3](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/3.json), [#30](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/30.json) | 高 | 頻率表滑窗必備，但使用抽象回呼 `is_valid(window_count)`，與 [variable_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_1.py) 具體風格不合；#3 與 #30 實作皆未使用回呼 | **保留並精煉**：移除 `is_valid`，改為具體範例（如 `at most k distinct` 或 `Counter` 門檻條件） |
| `hashmap/lookup` → [lookup_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/hashmap/lookup_1.py) | [#1](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/1.json) | 極高 | 單趟補數查詢寫法乾淨、具體，100% 符合 Cheetsheet 風格 | **轉正 (`user`)** |
| `hashmap/lookup` → [lookup_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/hashmap/lookup_2.py) | [#49](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/49.json) | 中高 | **命名語義衝突**：Pattern 命名為 `HashMap Complement Lookup`，但 `lookup_2` 為「依規範鍵分組」，且使用 `key_fn` 回呼 | **重命名／拆分並精煉**：建議 Pattern 改名 `hashmap/basic`（對齊前端）或獨立拆出 `hashmap/grouping`，並移除 `key_fn` 改為具體鍵值範例 |
| `two-pointers/converging` → [converging_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/two-pointers/converging_1.py) | [#11](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/11.json), [#42](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/42.json) | 極高 | 補齊 Cheetsheet 缺口，極具價值；但模板宣告 `ans = 0` 後在迴圈內**未有任何更新**即 `return ans`，且依賴 `should_move_left` 回呼 | **保留並精煉**：移除 `should_move_left`，於迴圈內給出具體狀態比較與 `ans` 更新示範 |
| `two-pointers/converging` → [converging_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/two-pointers/converging_2.py) | [#15](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/15.json), [#16](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/16.json), [#18](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/18.json) | 極高 | 具體、去重邏輯完整，完美覆蓋 k-Sum 家族 | **直接轉正 (`user`)** |
| `stack/matching` → [matching_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/stack/matching_1.py) | [#20](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/20.json), [#32](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/32.json) | 高 | 寫法簡潔具體；惟 [#32](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/32.json) 改為存索引與 `[-1]` 哨兵（改動 7 行） | **直接轉正 (`user`)**；後續遇索引括號題（如 #1249）可補 `matching_2`（索引堆疊版） |
| `heap/k-way-merge` → [k-way-merge_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/heap/k-way-merge_1.py) | [#23](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/23.json) | 高 | 命名清晰，與 [basic_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/linked-list/basic_2.py) 一致採用 `ListNode` 參數傳入，tie-breaker `(node.val, idx, node)` 正確 | **直接轉正 (`user`)**；未來補 `k-way-merge_2`（K 個排序陣列）並填補 Cheetsheet Heap TODO |
| `two-pointers/same-direction` → [same-direction_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/two-pointers/same-direction_1.py) | [#26](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/26.json), [#27](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/27.json) | 極高 | 原地雙指標過濾為高頻考題，但 `should_keep(nums, slow, fast)` 回呼同樣偏離 Cheetsheet 具體風格 | **保留並精煉**：改為具體條件（如原地移除 `target` 或相鄰去重） |
| `backtracking/constraint` → [constraint_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/backtracking/constraint_1.py) | [#37](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/37.json) | 中高 | **最嚴重風格偏離**：單函式傳入 4 個抽象回呼（`candidates, can_place, place, undo`），導致 [#37](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/37.json) `variableMapping` 被迫寫 `"place / undo"` 且硬將實作標為 `core` | **優先重構**：改寫為具體棋盤／行列約束回溯骨架（使用顯式 `rows/cols` 集合與 `add`/`remove`），趁 [#51](https://leetcode.com/problems/n-queens/) N-Queens 前修正 |
| `array/cyclic-sort` → [cyclic-sort_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/array/cyclic-sort_1.py) | [#41](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/41.json) | 高 | 7 行具體程式碼且正確避開 Python 元組交換左值賦值陷阱，完全符合 Cheetsheet 風格 | **直接轉正 (`user`)**；需注意 `Array` 為新增獨立分類，前端需決定是否合併或補圖 |
| `math/fast-pow` → [fast-pow_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/math/fast-pow_1.py) | [#50](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/math/fast-pow/50.json) | 高 | 簡潔具體，覆蓋快速冪經典寫法（小細節：參數含 type hints，與多數無型別模板略異，可接受） | **直接轉正 (`user`)** |

---

## 2. `solutions/misc/` 審查（全數 12 題）

經逐一檢視 [solutions/misc/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc) 全部 12 個檔案，**現階段 12 題全數適合留在 `misc`**，沒有被誤分進 `misc` 的標準模板題，但有 **2 題具備後續升級觀察價值**，以及 **1 項共通格式問題**：

| 題號 | 題目 | 解法核心 | 歸類審查結論 |
| :--- | :--- | :--- | :--- |
| [#6](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/6.json) | Zigzag Conversion | 列桶模擬與方向反轉 | **維持 `misc`**（純模擬） |
| [#7](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/7.json) | Reverse Integer | 逐位取餘與 32-bit 溢位前哨檢查 | **維持 `misc`**（語言／位元邊界數學操作） |
| [#8](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/8.json) | String to Integer (atoi) | 四階段字串解析與溢位截斷 | **維持 `misc`**（Ad-hoc 字串狀態機） |
| [#12](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/12.json) | Integer to Roman | 13 組降序對照表貪婪 `divmod` | **維持 `misc`**（領域特定規則查表） |
| [#13](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/13.json) | Roman to Integer | 7 符號映射與右側相鄰減法判斷 | **維持 `misc`**（領域特定規則解析） |
| [#14](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/14.json) | Longest Common Prefix | 縱向逐欄掃描比較 | **維持 `misc`**（對此題套用 Trie 屬過度設計） |
| [#29](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/29.json) | Divide Two Integers | 負數域位元倍增二進位長除法 | **維持 `misc`**（特定算術限制位元技巧） |
| [#31](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/31.json) | Next Permutation | 右起找樞紐點 + 交換後繼 + 反轉後綴 | **暫留 `misc`（觀察名單）**：核心屬特定組合算法，非通用雙指標；若後續遇到 #556 / #1850 再升級為 `array/next-permutation` |
| [#36](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/36.json) | Valid Sudoku | 單次掃描 `rows/cols/boxes` 集合判重 | **維持 `misc`**：雖與 #37 共用 `(r//3)*3+(c//3)`，但**無回溯與遞迴**，不應強歸 `backtracking/constraint` |
| [#38](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/38.json) | Count and Say | 迭代 RLE 雙指標掃描連續字元 | **維持 `misc`**（字串模擬；若日後累積 #443 等壓縮題可再評估獨立成 RLE） |
| [#43](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/43.json) | Multiply Strings | 直式大數乘法 `res[i + j + 1]` 進位 | **維持 `misc`**（直式算術模擬） |
| [#48](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/48.json) | Rotate Image | 主對角線轉置 + 逐列反轉 | **暫留 `misc`（觀察名單）**：#54 / #59 / #73 將在下一批出現，屆時可評估獨立出 `matrix/traversal` 或維持專題模擬 |

> [!WARNING]
> **Misc 檔案一致性問題**：全部 12 份 `misc` JSON 的 `variableMapping` 皆使用 `list`（`[{"templateVar": ..., "problemMeaning": ...}]`），且全數使用 `[[core|...]]` 標記（#7、#36、#43、#48 標記密度達 50%–55%），格式與標準模板題不一致。

---

## 3. 跨 Wave 一致性與 Schema 漂移審查

對全部 `51` 份 `solutions/**/*.json` 執行自動化腳本檢查與抽樣人工審查後，發現以下結構性漂移：

### 3.1 Schema 與欄位型別漂移（全量 51 檔）

| 檢查項目 | 分佈現況 | 影響與風險 |
| :--- | :--- | :--- |
| **`variableMapping` 型別** | `dict`：**38 檔** vs `list`：**13 檔**（[1.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/1.json) + 全部 12 份 `misc`） | **高風險**：同一個 JSON 欄位並存陣列與物件兩種型別，前端與驗證腳本未約束將直接導致反序列化錯誤 |
| **`summary` 型別** | `str`（純繁中）：**42 檔** vs `dict`（`{en, zh}`）：**9 檔**（#3, 4, 5, 9, 10, 34, 35, 44, 49） | **高風險**：與早期 Wave 混用，42 題缺少英文摘要，無法直接對應前端雙語切換 |
| **`templateVariant` 型別** | `str`：**38 檔** / `null`：**12 檔** / `list`：**1 檔**（[34.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/34.json)） | **中風險**：#34 同時引用 `bound_1.py` 與 `bound_2.py`，前端不可假設 `templateVariant` 永遠是單一字串 |
| **孤立選填欄位** | `complexity.explanation` 僅出現於 **1 檔**（[3.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/3.json)）；`contest: null` 僅出現於 **3 檔**（#35, #37, #50） | Schema 雜訊，建議明確決定保留或統一清除 |
| **`rating` 覆蓋率** | **51/51 皆為 `null`** | 因 [leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 收錄最小題號為 `746`，LC #1–#50 無競賽分屬預期行為 |
| **`devPreview` 同步** | **51/51 全數存在且同步** | 狀態良好，[generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 運作穩定 |

### 3.2 代表性樣本深度審查（變數對齊與紅／綠高亮紀律）

抽查全數 Hard 題（[#4](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/standard/4.json), [#10](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/10.json), [#23](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/23.json), [#25](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/reverse/25.json), [#30](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/30.json), [#32](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/32.json), [#37](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/37.json), [#41](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/41.json), [#42-stack](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/42.json), [#42-2ptr](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/converging/42.json), [#44](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/44.json)）及對照樣本（#1, #3, #17, #26, #27, #33, #35, #45, #46, #50）：

1. **變數對齊品質**：
   - **對齊優良**：#4、#10、#23、#30、#41、#42（雙解）、#44、#49、#50 的 `variableMapping` key 皆精確對應其 `templateVariant` 內的模板變數。
   - **嚴重對齊錯位 — [3.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/3.json)**：`templateVariant` 已指向 `variable_2.py`（變數為 `seq, window_count, is_valid, max_len`），但 `variableMapping` 卻殘留 `variable_1.py` 的 `nums, total, count, target`，需修正。
   - **映射 key 規範不統一**：
     - [#17](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/17.json)、[#22](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/22.json)、[#39](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/39.json) 直接以題目新變數（如 `digits`, `phone`, `open_count`, `candidates`, `remaining`）取代模板變數作 key；相較之下，[#40](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/combination/40.json) 保留模板變數 `"k": "replaced by remaining..."` 明確清楚得多。
     - [#5](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/palindrome/standard/5.json) 與 [#37](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/37.json) 出現複合 key（`"left_odd, right_odd"`、`"place / undo"`），不利未來前端做程式化識別字高亮聯動。

2. **標註紀律（`[[mod]]` / `[[new]]` vs `[[core]]`）四種斷層**：
   - **標準模式（僅標 `[[mod]]` / `[[new]]`，不標 `[[core]]`）**：#4、#10、#25、#30、#32、#42（雙解）、#44 等主流題目遵循此紀律，且與 [generate_index.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/generate_index.py) 的 `build_dev_preview` 只轉譯 `MOD/NEW` 註解的機制完全吻合。其中 **#42（雙指標版）**（6/15 行）與 **#45**（3/18 行）節制最精準。
   - **違規混用 `[[core]]`（7 題）**：非 `misc` 題卻仍大量使用 `[[core]]`，包括 [#20](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/stack/matching/20.json)（2 個 `core`）、[#23](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/k-way-merge/23.json)（4 個 `core`, 0 `mod/new`）、[#26](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/26.json)（4 `core`, 1 `mod`）、[#27](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/27.json)（5 `core`, 1 `mod`）、[#37](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/constraint/37.json)（8 `core`, 2 `new`）、[#41](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/41.json)（5 `core`, 3 `new`）、[#50](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/math/fast-pow/50.json)（6 `core`, 0 `mod/new`）。尤其 #23、#50 與模板完全一致卻標了 4–6 個 `core`，而 #37 則把本該標 `[[mod]]` 的 bitmask 實作錯標為 `[[core]]`。
   - **過度標註（Over-annotation）**：[#27](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/two-pointers/same-direction/27.json)（密度 `0.75`）、[#41](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/41.json)（`0.73`）、[#42-stack](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/42.json)（`0.71`，14 行標 10 處，紅綠滿版失去重點）、[#10](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/lcs/10.json)（`0.61`，初始化 3 行逐行拆標）、[#4](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/standard/4.json)（`0.59`）。
   - **全零標註（`0/0/0` 共 6 題）**：[#1](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/hashmap/lookup/1.json)、[#21](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/basic/21.json)、[#33](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/rotated-array/33.json)、[#35](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-search/bound/35.json)、[#46](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/permutation/46.json)、[#47](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/backtracking/permutation/47.json)。因 1-to-1 吻合模板而無任何標記，但這使得極高流量題（#1 Two Sum、#46 Permutations）在前端無任何互動提示（相較之下 #23、#50 同樣 1-to-1 卻標滿 `[[core]]`，兩極分化明顯）。
   - **特殊語法風險**：#10 與 #44 出現行內嵌套中括號 `dp = [[[[mod|False|...]] ...]]`，雖目前可通過 `validate_solution.py` 與 [shiki.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/shiki.ts) 正則，但閱讀性差，建議改為標記整個初始化表達式或整行 `[[mod|dp = [[False ...]]|...]]`。

---

## 4. 策略建議（LC #51–#100 與 Next.js 前端整合）

### P0 — 立即阻斷項（進入 LC #51 前與前端整合前必做）

1. **補齊 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 的 Binary Tree 測試引擎與嚴格 Schema 檢查**
   - **TreeNode 測試缺失**：目前 `validate_solution.py` 僅定義了空殼 `TreeNode` 類別（第 40 行），**尚未實作** `list_to_tree` / `tree_to_list` 與 `treeInputs` / `treeOutput`（僅有 Linked List 輔助函式）。LC #94–#100 將迎來首波大量二元樹題目，務必在執行該批前補上。
   - **升級 Schema 檢查**：在 `REQUIRED_FIELDS` 加入 `devPreview`、`entryPoint`、`titleZh`、`officialTags`；強制校驗 `variableMapping` 型別為 `dict`、強制 `summary` 為 `{en, zh}`（或明確訂定轉換規格）；當 `patternIds != ["misc"]` 時對出現 `[[core]]` 發出警告或錯誤（若要允許純 1-to-1 題標 `[[core]]`，亦應明文化寫進規則，避免 #1/#46 全空白而 #23/#50 標滿 `[[core]]`）。

2. **統一既有 51 份 JSON 的 Schema 漂移（批次清洗腳本）**
   - 將 **13 份** `list` 格式的 `variableMapping`（#1 與 12 份 `misc`）統一轉為 `dict` 格式。
   - 為 **42 份**純中文 `summary` 補齊 `{"en": ..., "zh": ...}` 雙語結構；清理孤立的 `contest` 與 `complexity.explanation`（或統一納入選填規範）。
   - 修正 [#3](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/3.json) 錯位的 `variableMapping`（對齊 `variable_2.py`）。

3. **重構 `auto_added` 中的「回呼風格」模板（對齊 Cheetsheet）**
   - 優先趁 **#51/#52 N-Queens** 之前重構 [constraint_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/backtracking/constraint_1.py)，移除 4 個回呼參數，改為具體棋盤約束回溯骨架。
   - 一併精煉 [variable_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/sliding-window/variable_2.py)、[lookup_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/hashmap/lookup_2.py)、[converging_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/two-pointers/converging_1.py)（補上 `ans` 更新邏輯）、[same-direction_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/two-pointers/same-direction_1.py)，並將其餘無爭議的 6 個模板由 `auto_added` 轉正為 `user`。

### P1 — LC #51–#100 模板覆蓋度提前布局

根據 LC #51–#100 題型分佈，建議先補齊或規範以下高頻空缺（避免沿途臨時爆增 `auto_added` 或塞爆 `misc`）：
- **Dynamic Programming 缺口**：目前 `patterns/dp/` 只有 `lis`、`number-of-lis`、`lcs`、`bitmask`，**缺少「1D Linear DP / Kadane」（對應 #53, #70, #91）與「2D Grid DP」（對應 #62, #63, #64）**；而 #72 (Edit Distance) 與 #97 (Interleaving String) 可直接複用 `dp/lcs_1.py`。
- **Backtracking 缺口**：#77 可直接用 `combination_1`，但 **#78/#90 Subsets** 與 **#79 Word Search (Grid DFS)** 目前在 `patterns/backtracking/` 尚無模板（而舊前端 `src/data/patterns/backtracking/` 已有 `subsets.ts` 與 `grid.ts` 規劃）。
- **Monotonic Stack 索引版**：#84 (Largest Rectangle in Histogram) 與 #85 (Maximal Rectangle) 需使用「存索引 + 哨兵」單調堆疊，建議與 #42 整合後補上 `monotonic-stack/standard_2.py`。
- **Matrix 模擬分類決策**：#54, #59, #73, #48 若不納入標準分類，`misc/` 數量將快速膨脹；建議明確定義是否開設 `matrix/traversal` 或維持 `misc` 並於前端設獨立「Ad-hoc / Matrix」篩選區。

### P2 — Next.js 前端整合對接清單

檢視現有前端原始碼（[page.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/app/patterns/%5Bid%5D/page.tsx)、[HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx)、[PatternPageClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/PatternPageClient.tsx)、[shiki.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/shiki.ts)）後，列出對接 `patterns/` + `solutions/` 的關鍵工程項目：

1. **修正路由層級**：`registry.json` 的 ID 含斜線（如 `dp/lcs`），而現行路由為單層 [patterns/[id]/page.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/app/patterns/%5Bid%5D/page.tsx)。需改為 Catch-all 路由 `src/app/patterns/[...id]/page.tsx`（或以 `--` 編碼 slug）。
2. **對齊 Category 名稱與缺失圖片**：
   - [HomeClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/HomeClient.tsx) 的 `catKeyMap` 鍵名（如 `"HashMap & Set Patterns"`、`"Priority Queue / Heap"`、`"Math & Strings"`）與 `registry.json` 的 `category`（`"HashMap"`、`"Priority Queue (Heap)"`、`"Math"`、`"Array"`、`"Two Pointers"`、`"Stack"`、`"Palindrome"`、`"Quick Select"`）**完全未對齊**，需統一對照表並補齊 [i18n.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/i18n.ts) 翻譯鍵。
   - `public/patterns/` 現有 23 張圖片，**缺少** `array.png`、`stack.png`、`palindrome.png`，新增分類前需補齊或設定預設 fallback 圖。
3. **建立 Build-time 資料管線取代手寫 `src/data/patterns/*.ts`**：
   - 撰寫轉換腳本／Loader，於編譯期讀取 `patterns/registry.json` + `patterns/**/*.py` + `solutions/**/*.json`，自動過濾 `devPreview` 與 `origin: "auto_added"` 開發欄位，並保留舊版 C++ (`coreTemplateCpp` / `fullCodeCpp`) 的平滑過渡或決定新題是否補齊 C++。
   - 在 [PatternPageClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/PatternPageClient.tsx) 與 [CodeDiffViewerClient.tsx](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/components/CodeDiffViewerClient.tsx) 中新增 **Variable Mapping 對照表元件**，將 `solutions/*.json` 積累的高價值欄位實際呈現給使用者；同時妥善處理 `templateVariant` 為陣列（如 #34）與 `[[core]]` 零標註題的純淨預覽體驗。
4. **收斂過度標註（紅／綠視覺減法）**：設定軟性標註密度上限（建議 `<= 0.40`，即平均每 3 行最多 1 處標記），把相鄰多行初始化合併為單一語義區塊標註，避免像 #27、#41、#42-stack 滿版紅綠影響閱讀。
