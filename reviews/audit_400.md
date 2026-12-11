# AlgorithmicDNA 400 題里程碑品質審查報告（LC #1–#506，聚焦 #448–#506）

- **審查基準**：[progress.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/progress.json)（已完成 `400` 題、共 `401` 份解題 JSON，僅 `#42` 雙解；`nextProblemId = 507`；`skipped` 共 `106` 題，其中 `#448–#506` 新增 `9` 題跳題且全數為 `paid_only`：`#465, #469, #471, #484, #487, #489, #490, #499, #505`；全庫累計 `89` 題 `paid_only`、`13` 題 `Database`、`4` 題 `Shell`；`failed = {}`）
- **本視窗統計（LC `#448–#506`）**：共 `50` 題新解（`22` 題非 `misc`、`28` 題 `misc`，含 `10` 題 Hard）；累計 `364` 筆測資（平均每題 `7.28` 筆，範圍 `4–11` 筆）。
- **模板庫規模**：[registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 共 `61` 個 Pattern（`37` 個 `user`、`24` 個 `auto_added`）、`105` 個 Variant（`66` 個 `user`、`39` 個 `auto_added`）；本階段新增 `1` 支變體 [cyclic-sort_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/array/cyclic-sort_2.py)（`auto_added`），並首度活化 `3` 支既有零引用模板（`binary-tree/preorder-bst_1.py`、`dp/bitmask_1.py`、`monotonic-stack/standard_2.py`）。依使用者偏好，所有 `origin: "auto_added"` 項目維持現狀，本報告不提出轉正建議。
- **自動驗證結果**：執行 `python3 scripts/validate_solution.py --all`，`401/401` 全數 `[PASS]`；`npx tsc --noEmit` 零錯誤通過；[PATTERN_INDEX.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/PATTERN_INDEX.md) 標題統計與實庫一致（`400` 題 / `401` 份解題 JSON / `106` 題跳題 / `61` Pattern）；全庫嚴格維持唯讀審查，僅寫入本報告 [audit_400.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/reviews/audit_400.md)。

> [!NOTE]
> **`audit_350.md` 追蹤落地總結**：
> - **已落地項目**：
>   1. **全庫 `#1–#387` 歷史衛生債清倉完成**：`24` 份 `misc` 誤用 `[[core|` 已全數改為 `[[new|`；`12` 份 `"contest": null` 欄位已全數移除；`7` 題歷史位元題（`#136, #191, #201, #231, #260, #268, #342`）已遷入 [solutions/bit/tricks/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/bit/tricks)；`#442` 已遷入 [solutions/array/cyclic-sort/](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort)；`#84` 與 `#85` 已改指 `monotonic-stack/standard_2.py`；`24` 筆非識別字 `variableMapping` 鍵名與 `41` 份純英文 `variableMapping` 已全數修復翻譯；`#154` 孤立 `]`、`#321` space 複雜度、`#363` `insort` 時間複雜度已全數修正。
>   2. **驗證器靜態規則與隨機測試模組上線**：[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 已實裝 `VAR_KEY_RE` / `CJK_RE`、`contest` 空值禁令、全庫 `[[core|` 禁令、標註雙語欄位檢驗，以及 `rand10Test`、`circlePointTest`、`rectPointTest` 三大非確定性驗證介面。
>   3. **前端分類與圖資同步**：[categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts)、[index.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/index.ts)、[tricks.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/data/patterns/bit/tricks.ts) 與 `public/patterns/*.svg`（`array.svg`、`bit.svg`、`monotonic-queue.svg`、`palindrome.svg`、`stack.svg`）已全面補齊且 `tsc --noEmit` 零錯誤通過。
> - **仍待處理之微瑕**：[76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 第 49、59 行第 4 欄註解仍殘留 `s[right` / `s[left` 截斷；[validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 尚未強制檢查 `devPreview` 同步、尚未在 `finally:` 清除動態注入函式，且三大隨機驗證器仍有強度可補強之處（詳見第 1.2 節）。

---

## 1. 全庫衛生與近期升級驗證（401/401）

### 1.1 全庫靜態品質稽核結果

以獨立唯讀腳本對 `401` 份解題 JSON 與前端資產執行全量掃描，結果如下：

| 稽核項目 | 檢查範圍 | 實測結果 | 備註與細節 |
| :--- | :---: | :---: | :--- |
| `validate_solution.py --all` | 401 份 | **401/401 `[PASS]`** | 無一例外通過編譯與測資執行 |
| `[[core|` 違規標記 | 401 份 | **`0` 筆** | 已由 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L477-L478) 全面禁絕 |
| `"contest"` 空值／殘留鍵 | 401 份 | **`0` 筆** | 全庫 `0` 檔含 `"contest"` 鍵 |
| 非識別字 `variableMapping` 鍵名 | 401 份 | **`0` 筆** | 全數符合 `VAR_KEY_RE` |
| 純英文 `variableMapping` 說明 | 401 份 | **`0` 筆** | 全數含有漢字（`CJK_RE`） |
| 標註第 3/4 欄中英分離 | 401 份 | **`0` 筆違規** | 第 3 欄 `0` 含漢字、第 4 欄 `0` 缺漢字 |
| `devPreview` 與 `annotatedCode` 同步 | 401 份 | **401/401 同步** | 依 `generate_index.py` `build_dev_preview` 比對完全一致 |
| `summary` / `officialTags` / `complexity` | 401 份 | **401/401 合規** | `summary` 100% 含漢字；`officialTags` 與 `complexity` 皆非空 |
| `titleZh` 含漢字檢查 | 401 份 | `398/401` | 僅 `#50` (`Pow(x, n)`)、`#412` (`Fizz Buzz`)、`#502` (`IPO`) 為無標準譯名之英文專有名詞，屬正常情形 |
| 註解括號截斷掃描 | 401 份 | **`1` 檔殘留（2 處）** | 僅 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 殘留 `s[right` / `s[left`（因 `]]` 提早閉合正則）；`#154` 等其餘全數正常 |
| 前端分類、圖資與 TypeScript | `src/` + `public/` | **100% 對齊** | [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 所有 `23` 個分類皆存在於 [categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L7-L85)，所有 `CATEGORY_IMAGE_MAP` 與 `imageUrl` 路徑皆對應實檔，`npx tsc --noEmit` 退出碼 `0` |

### 1.2 [validate_solution.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py) 新增檢查與三大隨機驗證器嚴謹度審查

1. **靜態門檻強化現況與殘餘缺口**：
   - **已強化**：[L441-L453](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L441-L453) 強制檢查 `variableMapping` 識別字鍵名、值含 CJK、禁止 null/空 `"contest"`；[L477-L486](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L477-L486) 全面禁絕 `[[core|` 與標註第 3/4 欄語系混用。
   - **仍缺項目**：
     * `REQUIRED_FIELDS`（[L22-L35](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L22-L35)）仍僅含 12 欄，未將 `titleZh`、`officialTags`、`devPreview`、`rating`、`templateVariant` 列為必檢鍵；
     * 尚未在 `validate_solution.py` 內檢查 `devPreview == build_dev_preview(annotatedCode)`；
     * [L663](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L663) 預設可執行函式排除清單仍漏列 `NestedInteger`、`to_nested_list`、`nested_to_raw`、`QuadNode`、`NaryNode`、`DoublyChildNode` 等輔助符號；
     * 測資動態注入的 `ns["isBadVersion"]`（[L781](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L781)）、`ns["guess"]`（[L784](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L784)）與 `ns["rand7"]`（[L790-L793](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L790-L793)）在每筆測資執行後未以 `try ... finally` 清除。

2. **三大隨機驗證器 Soundness（嚴密性）審查**：
   - **`rand10Test`（[L785-L808](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L785-L808)，用於 `#470`）**：
     * **優點**：兼具固定 `"sequence"` 拒絕採樣邊界測試（如 `#470` TC #3 `[7,7,3,1] -> 5`、TC #4 `[6,6,6,7,7,3,6,2] -> 7`）與固定種子統計測試（`seed=42, trials=5000`）。
     * **漏洞**：(a) 分佈檢驗容忍區間為 `[0.5 * mean, 1.5 * mean]`（即 `5000` 次中 `[250, 750]`），過於寬鬆——若實作誤寫成非均勻的 `(rand7() + rand7()) % 10 + 1`，其理論機率最小為 `4/49 ≈ 8.16%`（約 `408` 次）、最大為 `6/49 ≈ 12.24%`（約 `612` 次），**將完全通過現有檢查**；建議提高至 `trials=10000` 並收緊為 `±15%`（`[850, 1150]`，約 `±5σ`）或卡方檢定。(b) `isinstance(_val, int)` 在 Python 中會放行 `bool`（`True == 1`），應改為 `type(_val) is int`。
   - **`circlePointTest`（[L589-L617](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L589-L617)，用於 `#478`）**：
     * **優點**：精準檢查圓界 `d2 <= r2 + 1e-6`、半面積圓 `d2 <= r2 / 2` 之內點比例 `[0.42, 0.58]`（`4000` 次下為 `±10σ`，有效攔截漏寫 `math.sqrt(u)` 導致 `~0.707` 中心聚集及內接正方形 `pi/4 ≈ 0.785` 錯誤），以及四象限最小佔比 `>= 0.15`（`±14σ`）。
     * **微瑕**：(a) 呼叫 `target_cls` 本身的 `random` 未儲存/重設隨機種子（雖因 `>= 10σ` 門檻幾乎零誤殺，但重設/還原狀態可保證完全確定性）；(b) `d2 <= r2 + 1e-6` 為絕對誤差，當 `radius = 0.01`（`r2 = 1e-4`）時 `1e-6` 相對達 `1%`，改為 `1e-9 * max(1.0, r2)` 更精確。
   - **`rectPointTest`（[L618-L647](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L618-L647)，用於 `#497`）**：
     * **優點**：驗證點落於至少一個矩形內，並比對各矩形命中比例與整數格子點權重 `(x2 - x1 + 1) * (y2 - y1 + 1)`（有效攔截連續面積 `(x2 - x1) * (y2 - y1)` 導致點矩形／線段矩形歸零的經典錯誤）。
     * **兩項重大盲點**：(a) **未檢驗單一矩形內部的座標均勻性／多樣性**——若錯誤實作永遠回傳選中矩形的左下角 `[x1, y1]`（無隨機取點），**`rectPointTest` 仍會全數 `[PASS]`**（應至少驗證對 `width * height > 1` 的矩形有抽中多個不同內部座標或邊界涵蓋）；(b) `tol = max(0.05, ...)`（[L642](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L642)）設有 **`0.05` 下限地板**，若某組測資包含期望機率 `<= 0.05` 的小矩形，即使該矩形 `0` 次命中（完全遺漏）也會因 `|0 - exp_p| <= 0.05` 而靜默放行。

---

## 2. `#448–#506` 模板新增、活化與零引用盤點

### 2.1 新增與首度活化模板審查

本視窗新增 `1` 支模板變體，並一次活化 `3` 支長期零使用的既有模板（同時確認 `#84/#85` 已完成遷移補指）：

| 模板／變體 | 來源狀態 | 覆蓋題號（標註密度） | 設計品質與對齊審查 |
| :--- | :---: | :--- | :--- |
| `array/cyclic-sort` → [cyclic-sort_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/array/cyclic-sort_2.py) | `auto_added`（**新增**） | [#448](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/448.json)（`0.00`, 0/7）<br>[#442](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/array/cyclic-sort/442.json)（`1.00`, 7/7） | **模板精簡高效但有兩處微瑕**：`sign_marking` 僅 6 行，與 `#448` 達成完美 `0.00`（0/7）零改寫吻合。惟 (1) 遷移進來的 `#442`（原為 `misc`）將與模板完全相同的 `for num in nums:`、`idx = abs(num) - 1` 仍保留為 `[[new|` 而非改為核心未標記或 `[[mod|`，造成遷移痕跡（`7/7`）；(2) [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json#L853-L872) 中 `array/cyclic-sort` 的 `name` 與 `devNote` 仍僅寫 `Cyclic Sort (In-Place Index Placement)` 與 `LC #41`，尚未補充 `Sign-Marking` 與 `#442/#448`。 |
| `binary-tree/preorder-bst` → [preorder-bst_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/binary-tree/preorder-bst_1.py) | `user`（**首度活化**） | [#449](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/binary-tree/preorder-bst/449.json)（`0.41`, 11/27） | **成功活化且進階為 `O(n)`**：原模板採用 `bisect_right` 切分索引區間（最壞 `O(n log n)`/`O(n^2)`）；`#449` 新增無空標記 `serialize()`，並將反序列化升級為值域上下界 `(low, high)` 搭配遞增指標 `idx`，在單遍 `O(n)` 時間內完成無空標記 BST 還原（註：`variableMapping` 採 `root (...)` 前綴形式，雖合規但與其他題純中文風格微異）。 |
| `dp/bitmask` → [bitmask_1.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/bitmask_1.py) | `user`（**首度活化**） | [#464](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/bitmask/464.json)（`0.47`, 7/15） | **成功打破零引用**：沿用 `used_mask` 與 `@lru_cache(None)` 骨架並改寫為博弈必勝態判定 `dp(used_mask, remaining)`，加上 `desiredTotal <= 0` 與等差總和剪枝。微瑕：`used_mask + (1 << i)` 可寫作 `used_mask | (1 << i)` 以與模板 [L18](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/dp/bitmask_1.py#L18) 一致。 |
| `monotonic-stack/standard` → [standard_2.py](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/monotonic-stack/standard_2.py) | `auto_added`（**首度活化**） | [#84](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/84.json)（`0.73`, 8/11）<br>[#85](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/monotonic-stack/standard/85.json)（`0.69`, 11/16） | **已補指落地**：`#84` 與 `#85` 均已改指 `standard_2.py`。因兩題的 `[[mod|`/`[[new|` 標註沿用先前相對於 `standard_1.py` 的寫法，使 `#84`（與 `standard_2.py` 逐行同構）仍呈現 `0.73` 密度；日後可選擇重整 `#84` 標註以準確反映 1-to-1 吻合度。 |

### 2.2 `#448–#506` 非 `misc` 標註密度上升診斷與選板瑕疵

相較 `#388–#447`（平均密度 `0.378`、`> 0.40` 佔比 `34.8%`），`#448–#506`（`22` 題非 `misc`）平均密度上升至 **`0.455`**、`> 0.40` 達 **`15/22 = 68.2%`**，主要原因有四：
1. **選錯同 Pattern 變體（P1 應修正）**：[**#457 Circular Array Loop**](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/457.json) 誤指 `patterns/linked-list/slow-fast_1.py`（尋找中點／倒數第 k 節點），但題意為同方向環偵測，應指向具有 `while fast and fast.next: ... if slow == fast:` 的 **`patterns/linked-list/slow-fast_2.py`**（Cycle Detection）。
2. **解法範式與變體不一致**：[**#486 Predict the Winner**](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/486.json)（`0.58`, 7/12）掛於由上而下記憶化模板 `dp/interval_2.py`，實作卻改寫為由下而上 2D 表格 `dp[left][right]`；若維持與 `interval_2.py` 一致的 `@lru_cache(None)` 記憶化 `dfs(left, right)`，密度可降至 `~0.25–0.33`。
3. **單調遞減棧與計數背包缺少對應變體**：`#496`（`0.56`）與 `#503`（`0.75`）套用單調*遞增*棧 `monotonic-stack/standard_1.py` 改寫為*遞減*棧（Next Greater）；`#474`（`0.70`）與 `#494`（`0.58`）套用布林存在性 `knapsack_2.py` 改寫為 2D / 計數轉移 `dp[x] += dp[x - num]`。
4. **短碼分母放大效應**：`#454`（`0.69`, 9/13）、`#456`（`0.55`, 6/11）、`#475`（`0.47`, 8/17）、`#476`（`0.50`, 2/4）、`#497`（`0.60`, 12/20）皆因原模板僅 6–8 行，加上多陣列／極端值／前綴隨機抽樣邏輯後導致比例偏高。

### 2.3 跨里程碑量化趨勢與剩餘零引用模板（收斂至 5 Pattern / 16 Variant）

> [!NOTE]
> 以下歷史區間指標依最新全庫重新計算（因 `#136, #191, #201, #231, #260, #268, #342` 遷入 `bit/tricks` 及 `#442` 遷入 `array/cyclic-sort`，先前區間數據較 `audit_350.md` 同步微調；所有密度皆以「非空程式碼行數」為分母）。

| 區間 | 總條目數 | 非 `misc` 題數 | `misc` 數（佔比） | 非 `misc` 平均密度 | 平均 `[MOD/NEW]` 數 | `0` 標註題數 | 密度 `> 0.40` 題數 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC #1–#50** | `51` | `39` | `12` (`23.5%`) | `0.293` | `5.05` | `8` | `11` (`28.2%`) |
| **LC #51–#100** | `50` | `40` | `10` (`20.0%`) | `0.300` | `4.70` | `7` | `12` (`30.0%`) |
| **LC #101–#150** | `50` | `47` | `3` (`6.0%`) | `0.312` | `4.96` | `9` | `17` (`36.2%`) |
| **LC #151–#224** | `50` | `38` | `12` (`24.0%`) | `0.388` | `5.50` | `4` | `18` (`47.4%`) |
| **LC #225–#315** | `50` | `30` | `20` (`40.0%`) | `0.239` | `3.90` | `6` | `5` (`16.7%`) |
| **LC #316–#387** | `50` | `25` | `25` (`50.0%`) | `0.334` | `5.04` | `1` | `8` (`32.0%`) |
| **LC #388–#447** | `50` | `23` | `27` (`54.0%`) | `0.378` | `6.61` | `2` | `8` (`34.8%`) |
| **LC #448–#506** | `50` | `22` | `28` (`56.0%`) | **`0.455`** | **`7.86`** | `1` | **`15` (`68.2%`)** |
| **全庫合計** | **`401`** | **`264`** | **`137` (`34.2%`)** | **`0.330`** | **`5.28`** | **`38`** | **`94` (`35.6%`)** |

**剩餘零引用統計（全數為原始 `user` 預備模板，`auto_added` 已達 100% 實戰引用率）**：
- **零引用 Pattern（`5` 個，較上期 `7` 個再降 `2` 個）**：`dp/number-of-lis`、`graph/union-find`、`graph/mst`、`graph/bellman-ford`、`prefix-sum/subarray-sum`。
- **零引用 Variant（`16` 支，較上期 `19` 支再降 `3` 支）**：
  1. **來自上述 5 個零引用 Pattern（`8` 支）**：`number-of-lis_1`、`number-of-lis_2`、`union-find_1`、`union-find_2`、`mst_1`、`mst_2`、`bellman-ford_1`、`subarray-sum_1`。
  2. **來自既有已活化 Pattern（`8` 支）**：`dp/lcs_2`、`graph/topo-sort_2`、`graph/dijkstra_2`、`interval/max-overlap_2`、`sliding-window/variable_1`、`binary-tree/lca_2`、`quick-select/partition_1`、`palindrome/standard_3`。

---

## 3. `solutions/misc/` 審查（聚焦 #448–#506 共 28 題）

### 3.1 `#448–#506` 全體 `misc` 題目逐筆盤點

本階段 `misc` 佔比維持於 `56.0%`（`28/50`，略高於上期 `27/50 = 54.0%`），且全數 `28` 題嚴格遵守 `[[new|` 規則與雙語分離規範：

| 題號 | 題目（難度） | 解法核心（非空行數） | 歸類與家族升格評估結論 |
| :---: | :--- | :--- | :--- |
| [#450](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/450.json) | Delete Node in a BST（Medium） | BST 遞迴搜尋刪除＋右子樹最左中序後繼取代（20L） | 維持 `misc`（唯一 BST 節點刪除題；建議 TC #0/#4/#7 可補 `expectedAny` 兼容左子樹前驅寫法） |
| [#451](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/451.json) | Sort Characters By Frequency（Medium） | `Counter(s)`＋`buckets[freq]` 由高到低組字串（12L） | **建議與 `#347` 升格為 `sorting/bucket-sort`**（見 3.2 節） |
| [#453](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/453.json) | Minimum Moves to Equal Array Elements（Medium） | 逆向減 1 等價推導 `sum(nums) - min(nums) * n`（5L） | 維持 `misc`（純數論等價轉換） |
| [#455](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/455.json) | Assign Cookies（Easy） | `g.sort(); s.sort()` 雙指標貪心匹配（10L） | 維持 `misc`（基礎排序雙指標貪心） |
| [#458](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/458.json) | Poor Pigs（Hard） | `(T + 1)^p >= buckets` 資訊熵進位編碼（7L） | 維持 `misc`（資訊理論數學題） |
| [#459](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/459.json) | Repeated Substring Pattern（Easy） | `s in (s + s)[1:-1]` 雙倍字串旋轉判定（3L） | 維持 `misc`（字串旋轉性質特技） |
| [#460](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/460.json) | LFU Cache（Hard） | `key_to_freq`＋`defaultdict(OrderedDict)`＋`min_freq`（36L） | **維持 `misc`**（見 3.2 節與 `#432` 比較） |
| [#462](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/462.json) | Minimum Moves to Equal Array Elements II（Medium） | 排序取中位數求 L1 距離和（5L） | 維持 `misc`（中位數幾何性質） |
| [#463](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/463.json) | Island Perimeter（Easy） | 單趟矩陣掃描：每格 `+4`、左／上相鄰各 `-2`（13L） | **維持 `misc`**：優於 DFS/BFS 模板之 `O(1)` 空間最優解 |
| [#466](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/466.json) | Count The Repetitions（Hard） | 鴿籠原理 `recall[index]` 偵測 `s2` 匹配循環節（35L） | 維持 `misc`（週期循環節偵測） |
| [#467](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/467.json) | Unique Substrings in Wraparound String（Medium） | 26 字母結尾最長連續環繞長度 `dp[ch]`（12L） | 維持 `misc`（字元結尾狀態壓縮） |
| [#468](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/468.json) | Validate IP Address（Medium） | `is_ipv4` / `is_ipv6` 嚴格分段解析（32L） | 維持 `misc`（規則字串解析） |
| [#470](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/470.json) | Implement Rand10() Using Rand7()（Medium） | `(rand7()-1)*7 + rand7()` `<= 40` 拒絕採樣（6L） | 維持 `misc`（機率拒絕採樣） |
| [#477](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/477.json) | Total Hamming Distance（Medium） | 逐位元統計 `ones * (n - ones)` 貢獻（8L） | 維持 `misc`（按位貢獻計數，與 `bit/tricks` XOR/Kernighan 不同構） |
| [#478](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/478.json) | Generate Random Point in a Circle（Medium） | 逆 CDF `r = R * sqrt(u)` 極座標均勻採樣（11L） | 維持 `misc`（隨機幾何採樣） |
| [#479](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/479.json) | Largest Palindrome Product（Hard） | 由大到小枚舉左半部拼 2n 位迴文＋試除（13L） | 維持 `misc`（數論枚舉） |
| [#481](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/481.json) | Magical String（Medium） | 讀寫指標構造 Kolakoski 自描述數列（10L） | 維持 `misc`（特定序列構造） |
| [#482](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/482.json) | License Key Formatting（Easy） | 去除 `-` 轉大寫後依 `len % k` 分段拼接（8L） | 維持 `misc`（字串格式化） |
| [#483](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/483.json) | Smallest Good Base（Hard） | 次方 `m` 遞減＋`m` 次方根鄰域 `(k-1, k, k+1)` 精確驗證（10L） | 維持 `misc`（等比數論逼近） |
| [#485](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/485.json) | Max Consecutive Ones（Easy） | 單趟線性連續 `1` 計數（12L） | 維持 `misc`（單趟計數） |
| [#492](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/492.json) | Construct the Rectangle（Easy） | `math.isqrt(area)` 向下試除尋最大寬因數（7L） | 維持 `misc`（基礎因數分解） |
| [#493](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/493.json) | Reverse Pairs（Hard） | 歸併排序分治＋雙指標跨半區計數 `nums[i] > 2 * nums[j]`（33L） | **保留 `misc` 或選配升格 `divide-and-conquer/merge-sort`**（見 3.2 節） |
| [#495](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/495.json) | Teemo Attacking（Easy） | 單趟相鄰間隔 `min(diff, duration)` 累加（8L） | 維持 `misc`（區間邊界貢獻模擬） |
| [#498](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/498.json) | Diagonal Traverse（Medium） | `up` 方向旗標＋右／上／下／左邊界反射模擬（29L；註：`27/29` 行皆貼 `[[new|` 略顯冗餘） | 維持 `misc`（矩陣座標模擬） |
| [#500](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/500.json) | Keyboard Row（Easy） | 鍵盤三列字母集合子集判定 `chars <= row`（9L） | 維持 `misc`（集合過濾） |
| [#502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/502.json) | IPO（Hard） | 依資本升序排序＋單調指標解鎖＋最大堆貪心取利潤（15L） | **暫維持 `misc`**（見 3.2 節） |
| [#504](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/504.json) | Base 7（Easy） | 負號紀錄＋`divmod(n, 7)` 進位轉換（11L） | 維持 `misc`（進位轉換） |
| [#506](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/506.json) | Relative Ranks（Easy） | 索引依分數降序排列填入前三獎牌與名次（9L） | 維持 `misc`（索引間接排序） |

### 3.2 重點家族升格與合併評估結論

1. **`#451 Sort Characters By Frequency` ＋ `#347 Top K Frequent Elements` → 明確建議升格為 `sorting/bucket-sort`（P1）**：
   - 兩題目前皆滯留於 `solutions/misc/`，實際程式碼幾乎逐行同構：`Counter` 計數 → 建立 `buckets = [[] for _ in range(len + 1)]` → 依頻率入桶 → 由 `n` 遞減至 `1` 收集輸出。
   - 且前端 [categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L31-L73) 與 [sorting.png](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/public/patterns/sorting.png) 已預設 `"Sorting"` 分類，但 `registry.json` 目前尚無任何 Pattern 掛載於 `"Sorting"`。新增 `sorting/bucket-sort_1.py` 可立即接住 `#347`、`#451`（改寫密度可壓低至 `~0.15–0.25`）與後續 `#692 Top K Frequent Words`，並可選擇加開 `bucket-sort_2.py`（計數桶）收編 `#274 H-Index`。
2. **`#432 All O\`one` ＋ `#460 LFU Cache` → 不建議合併建立 `design/freq-list`**：
   - 實際比對兩檔實作：[432.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/432.json) 因 `inc`/`dec` 後最大頻率可任意下降，必須手寫含哨兵 `head`/`tail` 的自訂 `_Bucket` 雙向鏈結串列（`65` 行）；而 [460.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/460.json) 僅需追蹤單調微調的 `min_freq`，直接使用 `defaultdict(OrderedDict)` 即可在 `36` 行內達成 `O(1)`，無需自訂節點與鏈表操作。兩者結構不同構，強行合併反而製造高改寫率；維持於 `misc` 最為合理。
3. **`#493 Reverse Pairs`（對照 `#315, #327`）→ 建議「維持現狀」或「獨立啟用 `Divide and Conquer`」**：
   - 現況：[315.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/315.json)（`0.17` 密度）與 [327.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/segment-tree/standard/327.json)（`0.16` 密度）皆已穩定歸屬於 `segment-tree/standard_1.py`，不應破壞兩題的高品質對齊去硬遷出線段樹。
   - 至於 `#493` 本身採用的 Merge Sort 分治計數（`33` 行，避開離散化繁瑣邊界），若希望啟用前端已預留但目前 `0` Pattern 的 `"Divide and Conquer"` 分類（[categories.ts](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/src/lib/categories.ts#L39-L81)），可擇機建立 `divide-and-conquer/merge-sort-count`；否則在無第二題同採 Merge Sort 計數前，暫留 `misc` 避免單題模板碎片化。
4. **`#502 IPO` → 暫維持 `misc`**：
   - 在 `#1–#506` 中僅 `#502` 一題採用「依門檻排序＋單調指標解鎖＋最大堆貪心」，尚無第 2 題形成家族（`#253` 屬 `paid_only`），建議待 `#630 Course Schedule III` 或 `#857` 登場後再評估是否建立 `heap/greedy-schedule`。

---

## 4. `#448–#506` 全部 10 題 Hard 深度審查

本區間共有 `10` 題 Hard（[leetcode_ratings.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/data/leetcode_ratings.json) 未涵蓋 `#506` 以下題號，故全數 `rating` 為 `null`），以下逐一審核演算法最優性、複雜度精確度、邊界條件與隱含風險：

| 題號 | 題目 | 歸屬（密度） | 最優性／正確性／複雜度／邊界深度分析 | 發現與結論 |
| :---: | :--- | :--- | :--- | :--- |
| [#458](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/458.json) | Poor Pigs | `misc`（7L） | 資訊理論緊界 `(T + 1)^p >= buckets`，採純整數迴圈 `while states ** pigs < buckets` 避開 `math.log(125, 5)` 浮點誤差（TC #4/#5 實測 `125->3, 126->4` 與 `buckets=1->0`）。時間 `O(log buckets)`、空間 `O(1)` 精確。 | **高品質、無瑕疵** |
| [#460](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/460.json) | LFU Cache | `misc`（36L） | `key_to_freq`＋`defaultdict(OrderedDict)`＋`min_freq` 達成嚴格 `O(1)` 時間、`O(capacity)` 空間；已正確處理 `capacity=0`（TC #2）、`capacity=1`（TC #4）及滿容更新既有關鍵字不觸發淘汰（TC #1/#3）。 | **簡潔嚴謹、最優解** |
| [#466](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/466.json) | Count The Repetitions | `misc`（35L） | 鴿籠原理 `recall[index]` 至多掃描 `|s2| + 1` 次 `s1` 即捕獲循環節；涵蓋 `n1` 短於循環（TC #1）、字元不存在（TC #3 `-> 0`）、單次 `s1` 多次匹配 `s2`（TC #6 `aaaa/a`）與 `n1=10^6` 大測資（TC #5）。時間 `O(|s1| * |s2|)`、空間 `O(|s2|)` 精確。 | **無瑕且測資完整** |
| [#472](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/linear/472.json) | Concatenated Words | `dp/linear_2`（`0.33`, 7/21） | 依長度升序排序＋不將已可拆分之連接詞加入 `word_set`，保證不漏拆任何更長字且排除自我匹配；跳過空字串。微瑕：`complexity.time` 僅寫 `O(N * L^3)`，嚴格應為 `O(N log N + N * L^3)`（另 Trie+DFS 可省切片達 `O(N log N + N * L^2)`，但 Python `L <= 30` 下切片＋集合極快）。 | **正確高效；複雜度可補 `N log N`** |
| [#479](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/479.json) | Largest Palindrome Product | `misc`（13L） | `n=1` 特判 `9`，`n >= 2` 從 `upper = 10^n - 1` 遞減拼 2n 位迴文 `p` 並以 `while x * x >= p` 向下試除，數學上保證兩因數皆為 `n` 位整數。**效能實測警訊**：實測 `n=7` 耗時 `396.92 ms`、**`n=8` 耗時 `2114.10 ms`**（單題佔全庫 401 題測試逾 2 秒）；時間標註 `O(10^(2n))` 正確，若改用 `a = 2 * 10^n - left` 二次判別式優化可降至 `O(10^n)`（`< 1 ms`）。 | **正確；`n=8` 偏慢（2.11 秒）** |
| [#480](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/two-heaps/480.json) | Sliding Window Median | `heap/two-heaps_1`（`0.20`, 13/64） | 雙堆＋延遲刪除 `O(n log k)` 最優解，維持 `small_size in {large_size, large_size+1}`；先 `insert` 再 `erase` 確保 `small` 恆非空；涵蓋 `k=1`、極端 `±2^31` 整數不溢位（TC #6）。**微瑕**：`prune` 使用 `if delayed[val] > 0:`（[L52](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/heap/two-heaps/480.json#L52)），因 `delayed` 為 `defaultdict(int)` 會在查詢時寫入大量 `0` 計數鍵（不影響正確性與 `O(n)` 上界，改用 `if val in delayed:` 更潔淨）。 | **模板對齊極佳；有微處可潔淨化** |
| [#483](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/483.json) | Smallest Good Base | `misc`（10L） | `max_m = val.bit_length() - 1` 由大到小枚舉次方 `m >= 2`，利用 `k^m < val < (k+1)^m` 取 `int(val ** (1/m))` 並對 `(k-1, k, k+1)` 以精確大整數等式 `cand ** (m + 1) - 1 == val * (cand - 1)` 消除 `10^18` float64 捨入誤差。7 組測資含 `10^18` 與 Mersenne 數 `2^51 - 1`。時間 `O((log N)^2)`、空間 `O(1)` 精確。 | **數學嚴密、10 行精品** |
| [#488](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/graph/bfs/488.json) | Zuma Game | `graph/bfs_1`（`0.58`, 22/38） | `clean()` 以單層堆疊不變量（棧底元素計數必 `< 3`）正確達成 `O(L)` 連鎖消球；`pick` 剪枝涵蓋同色相鄰與 `RRWWRRBBRR + WB` 拆對關鍵特例（TC #4）。`O(S * M * L^2)` 時間與 `O(S * (L + M))` 空間準確。 | **無瑕且涵蓋經典 Hack 測資** |
| [#493](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/493.json) | Reverse Pairs | `misc`（33L） | 預配置輔助陣列 `buf` 執行 Merge Sort 分治，排序前單調雙指標線性統計 `nums[i] > 2 * nums[j]`；涵蓋負數 `[-5, -5] -> 1`（TC #4）與 `INT_MAX`（TC #5）。時間 `O(n log n)`、空間 `O(n)` 最優。 | **最優且無溢位缺陷** |
| [#502](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/misc/502.json) | IPO | `misc`（15L） | `sorted(zip(capital, profits))`＋單調指標 `idx`＋最大堆負數利潤，包含 `not max_heap` 早停與 `k=0`、`k > n` 測資。微瑕：時間標註 `O(n log n + k log n)`（若 `k >> n` 時因每輪必出堆或跳出，嚴格上界為 `O(n log n + min(k, n) log n) = O(n log n)`）。 | **標準最優解；複雜度註記可更緊** |

---

## 5. 下一階段視窗預測（LC `#507–#576`）與分級行動建議

若下一里程碑（`401 → 450`）再推進 `50` 題演算法實作：在 **`#507–#570`**（`64` 題）中預計將跳過 `6` 題 `Database`（`#511, #512*, #534*, #550, #569*, #570`）與 `12` 題純演算法 `paid_only`（`#510, #527, #531, #533, #536, #544, #545, #548, #549, #555, #562, #568`），共可解 `46` 題；加上 `#571`（`Database` / `paid_only`）與 **`#572, #573, #575, #576`**（跳過 `#574 Database`），第 450 題預期落於 **`#576`** 左右（實際跳題仍以抓題腳本為準）。

### 5.1 P0 — 進入 `#507–#576` 前必補之驗證器介面與測試補強

1. **為 `#558, #528, #519, #535` 補齊 `validate_solution.py` 專用介面（阻斷項）**：
   - **`#558 Logical OR of Two Binary Grids Represented as Quad-Trees`**：目前驗證器僅有 `quadTreeOutput` / `quad_tree_to_list`（用於 `#427`），**缺少 `quadTreeInputs` 與 `list_to_quad_tree()`**，且 `ns["Node"] = QuadNode` 僅偵測 `quadTreeOutput`；須補上 `list_to_quad_tree` 並將偵測條件擴為 `quadTreeInputs or quadTreeOutput`。
   - **`#528 Random Pick with Weight`**：需新增 **`weightedPickTest`**（呼叫 `pickIndex()` 如 `4000–10000` 次，驗證回傳 `type(idx) is int and 0 <= idx < len(w)` 且各索引比例符合 `w[i] / sum(w)`）。
   - **`#519 Random Flip Matrix`**：單純 `expectedStepSets` 無法攔截 `reset()` 前回傳重複座標與 `O(m*n)` 記憶體溢位；需新增 **`randomFlipTest`**，同時驗證：(a) 單輪 `reset()` 前多次 `flip()` 回傳座標嚴格不重複；(b) `10000 x 10000` 稀疏盤面不爆記憶體；(c) 小型網格（如 `2x2`）多輪重抽分佈均勻。
   - **`#535 Encode and Decode TinyURL`**：`codecTreeRoundTrip` 僅支援二元樹，需新增 **`codecUrlRoundTrip`**（對多筆 URL 執行 `codec.decode(codec.encode(url)) == url`，並檢驗編碼後回傳非空字串與多 URL 不碰撞）。
   - *(確認：`#559 Maximum Depth of N-ary Tree` 已可由現有 `naryTreeInputs` + `NaryNode` + `list_to_nary_tree` 原生支援，無需改動。)*
2. **修補現有隨機與環境隔離瑕疵**：
   - 收緊 `rand10Test` 統計容忍度（`trials=10000`、區間 `[0.85 * mean, 1.15 * mean]` 或卡方檢定）並用 `type(_val) is int` 排除 `bool`；
   - 為 `rectPointTest` 移除 `tol` 的 `0.05` 下限地板（改用純二項/卡方比例檢定）並加入「多點矩形內部座標不可退化為常數點」之多樣性檢查；
   - 於 `validate_solution.py` 測資迴圈補上 `try ... finally` 清除動態注入的 `isBadVersion`、`guess`、`rand7`，並將 `NestedInteger` / `QuadNode` / `NaryNode` / `DoublyChildNode` 等輔助名稱補入 [L663](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/scripts/validate_solution.py#L663) 排除清單，同步納入 `devPreview` 同步檢查與完整 `REQUIRED_FIELDS`。

### 5.2 P1 — 模板對齊修復、新增建議與下一區間零使用活化預告

1. **即將自然活化的 3 支剩餘零引用模板（無需新造輪子）**：
   - **`prefix-sum/subarray-sum_1.py`**：將一次接住 **`#523 Continuous Subarray Sum`**、**`#525 Contiguous Array`** 與 1-to-1 原型題 **`#560 Subarray Sum Equals K`**，從 `0` 題躍升至 `3` 題核心模板；
   - **`graph/union-find`（`_1` / `_2`）**：由 **`#547 Number of Provinces`** 正式破蛋活化；
   - **`palindrome/standard_3.py`**：由 **`#516 Longest Palindromic Subsequence`** 達成 1-to-1 原型活化（`longest_subsequence_palindrome_len`）。
2. **針對高改寫率與錯選變體之模板修正／擴充**：
   - **修正既有錯選與錯範式**：將 [**457.json**](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/linked-list/slow-fast/457.json) 由 `slow-fast_1.py` 改指 **`slow-fast_2.py`**（環偵測）；並評估將 [**486.json**](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/dp/interval/486.json) 改寫為 `@lru_cache(None)` 以真正對齊 `dp/interval_2.py`（另 **`#546 Remove Boxes`** 亦適用 `dp/interval_2.py`）。
   - **新增高價值變體與新模板**：
     * **`dp/knapsack_3.py`（計數背包變體）**：專責 `dp[x] += dp[x - item]` 組合／排列計數，除直接降低 `#377`（`0.78`）與 `#494`（`0.58`）改寫密度外，可立即接住 **`#518 Coin Change II`**；
     * **`sorting/bucket-sort_1.py`（頻率桶排序）**：將 `#347` 與 `#451` 共同升格遷出 `misc`，並啟用前端既有的 `"Sorting"` 分類；
     * 視需求評估補齊 `monotonic-stack/standard_3.py`（單調遞減棧：服務 `#496, #503, #739`）或 `dp/tree`（為 `#337` 與後續樹型 DP 預作準備，Cheetsheet `### On Tree` 仍為 `*(TODO)*`）。

### 5.3 P2 — 殘留文字微瑕與文件資產同步

1. **修復 `#76` 截斷與 `#442`/`#84` 標註潔淨化**：修正 [76.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/solutions/sliding-window/variable/76.json#L49) 第 49、59 行 `s[right` / `s[left` 截斷（改寫為 `s[right]` 不置於註解最尾端，或調整用詞避免撞上 `]]`）；視需要清理 `#442` 遷移殘留之 `[[new|` 與 `#480` 的 `if val in delayed:`、`#472`/`#502` 複雜度描述微調。
2. **補齊 [registry.json](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/patterns/registry.json) 與 [Code Interview Cheetsheet.md](file:///Users/jim-lsj/Desktop/side_project/AlgorithmicDNA/Code%20Interview%20Cheetsheet.md) 說明缺口**：更新 `array/cyclic-sort` 的 `name`/`devNote` 納入 `cyclic-sort_2`（`Sign-Marking`）、更新 `graph/dfs` 的 `devNote` 納入 `dfs_3`，並陸續回填 Cheetsheet 剩餘的 `*(TODO)*` 區段（`On Tree`、`Knapsack`、`Digit DP`、`DFS`、`Solution Spaces`、`Heap`、`Backtracking` 等）。
