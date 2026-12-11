# DIC5 對話紀錄（Dialogue）

> 作業：DIC5-proposed scheme with advanced core techniques　｜　Final Project：LabSteward（https://github.com/dainosososo/AIOT_final）
> 本檔整合兩段對話：**Part 1** 課堂上與 Antigravity 的整理紀錄（2026-12-09）；**Part 2** 與 Claude Code 結合專題完成作業的對話逐字稿（2026-12-10～12-11，僅保留文字訊息，工具呼叫過程略）。

## 目錄
- [Part 1：課堂討論與決策紀錄](#part-1課堂討論與決策紀錄)
- [Part 2：Claude Code 對話逐字稿](#part-2claude-code-對話逐字稿)

---

# Part 1：課堂討論與決策紀錄

> 本檔案用來記錄在課堂電腦與 Antigravity 進行的思路釐清、技術方向搜尋與關鍵決策，作為：
> 1. 回到實驗室後給實驗室 Antigravity 接續上下文的脈絡
> 2. 作業項目「1. 對話」的整理底稿（視最終格式要求可搭配匯出完整對話）

---

## Session 1：課前工作區初始化（2026-12-09）
- **現況盤點**：
  - 本機工作區初始僅有 `DIC6-proposed scheme with advanced core techniques _ iLearning 3.0.pdf`（教授已於 11:50 更正為 `DIC5-proposed scheme with advanced core techniques _ iLearning 3.0.pdf`）。
  - Final Project 相關背景與先前作業（DIC 1～4）皆存放在實驗室電腦，本機目前無該資料。
- **協作模式共識**：
  - 課堂期間由本機 Antigravity 即時消化新增截圖、整理規格、釐清思路、搜尋潛在 AI 技術並撰寫可共用草稿。
  - 需要依賴 Final Project 主題之處先標記 `[LAB_TODO]`，避免在資訊不足下偏離專題。
  - 最終透過 `HANDOFF.md` 交接給實驗室電腦的 Antigravity，結合 DIC 1～4 完成正式作業。

---

## Session 2+：課堂即時討論紀錄（待新增）

### 2026-12-09 10:31｜截圖 01：課堂 Notion 講義（`01_notion_esp32sr_aiot_plant.jpg`）
- **使用者提供**：老師課堂展示但未開放下載的 Notion 講義截圖，標題為「ESP32-SR +AIoT NLP tinyNLP語音回應（產出報告提示詞太厲害了Fable5）智慧盆栽」，子標題為「產品概念說明 AIoT＋ NLP植物寵物」。
- **本機查證補充**：
  - 講義內含兩筆公開資源：MakerPRO 的樹莓派＋Hailo 執行 `tiny-whisper` 語音識別實證，以及 OmniXRI 第 15 講（OpenVINO 執行情緒辨識、LLM Chatbot 與 Suno-ai Bark TTS）。
  - 側邊欄同時出現 `AIoT-DA L18 Advanced Deep ...`、`2026.12.2 research 潛力研究...`、`2026.9.26 ppt 資訊圖表...` 等課程章節名稱。
- **待釐清**：老師今天展示這份「智慧盆栽／AIoT＋NLP」講義在課堂中的角色是什麼？（例如：是作為 Proposed Scheme / 技術選型示範案例、還是提示詞產生報告範例？）待後續截圖或老師口頭說明補齊。

### 2026-12-09 10:38｜截圖 02：教授在 ChatGPT 示範 Top 10 DL Success Paths（`02_chatgpt_dl_success_paths_p1_p5.jpg`）
- **關鍵突破**：釐清了作業說明 1「Identify which success path for AI techniques」的具體脈絡。
- **教授操作方式**：在 ChatGPT（`zhuan-an-aiot-da-ke-cheng` 專案）下 Prompt：`List top 10 DL success path and their important techniques up to date`。
- **已記錄分類（P1～P5）**：
  - P1 Data Engineering / P2 Model Architecture / P3 Representation Learning / P4 Training Optimization / P5 Automated Model Discovery，各自都分成「Important Techniques（經典）」與「Emerging Techniques (2023–2026)（進階核心技術）」。
- **對作業的意義**：
  - 呼應作業標題 *proposed scheme with **advanced core techniques***——選定的 Success Path 不只要用傳統方法，重點是要看到 2023–2026 的 **Emerging Techniques**。
  - 目前畫面僅顯示 P1～P5，若教授等一下往下滑或追問其他 Prompt，需繼續補截圖。

### 2026-12-09 10:41｜截圖 03：十大成功路徑與重要技術演進 1986–2027（`03_chatgpt_success_paths_evolution_1986_2027.jpg`）
- **關鍵觀察**：教授在同一對話繼續追問後，ChatGPT 產出「歷史技術演進（含年份）」＋「2026–2027 研究方向」的對照表（畫面仍只到 P5，未見 P6～P10）。
- **分類變動啟示**：
  - 第一次（英文版）P1～P5 包含 Data Engineering、Automated Model Discovery；第二次（中文演進版）則呈現為 Network Architecture、Sequential Modeling、Training Optimization、Representation Learning、Generative Learning。
  - 這代表我們回實驗室做作業時，**不需要死背固定 10 個編號**，而是應該先讓 AI 針對你的專題領域列出涵蓋完整視角（資料、架構、序列、表徵、訓練、生成、多模態、推論／邊緣部署等）的 Success Paths 演進表，再選出最貼合你專題的那 1～2 條路徑並對齊 2026–2027 前沿技術。

### 2026-12-09 10:42｜截圖 04：收斂到三大核心技術（`04_chatgpt_focus_top3_core_techniques.jpg`）
- **操作脈絡連貫起來了**：
  1. 從 DIC 5 的提案（左邊分頁可見 `DIC5-Project Proposal Refac...`）延伸，找出前沿 AI 技術候選。
  2. 教授用 `我要前三個 FOCUS ON THESE` 把研究範圍收斂成 **T1、T2、T3 三大核心技術**（以 DietSense 2.0 為例：Agentic RAG、UQ、AIA）。
  3. 關鍵要求：**每個核心技術必須明確對應「解決的研究問題」，而且三者要能組合成一個互補的系統架構（而非各自獨立的技術關鍵字堆疊）**。
- **對實驗室執行的指示**：回到實驗室讀取 DIC 1～4 後，也要仿照這個「先列候選 -> 收斂聚焦 Top 3 -> 對應研究問題 -> 串成系統閉環／整體方案」的邏輯來設計你自己的 Proposed Scheme。

### 2026-12-09 10:43｜截圖 05：核心技術的後續研究 6 大展開方向（`05_chatgpt_t1_t3_research_roadmap.jpg`）
- **補充重點**：收斂出 T1～T3 後，對每項技術進一步展開：Evolution Path、Top 10 代表性研究論文、最新最具潛力演算法、數學原理與 Python 實作、專題專屬改良演算法、Benchmark 與 Ablation Study。
- **寫作對應關係**：
  - 「Evolution Path ＋ Top 10 代表性論文」直接支撐 DIC 5 的 **Article Summary Table** 與 **Related Work**。
  - 「專屬改良演算法 ＋ T1/T2/T3 三者定位整合句」直接支撐 **Proposed Scheme** 與 **資訊圖表** 的核心敘事。

### 2026-12-09 10:44｜截圖 06～07：Article Summary Table ＋ 2000 字討論 Prompt（`06`, `07`）
- **教授 Prompt**：`give me an article summary table  and 2000 words of discussions`
- **結構亮點**：輸出先用一句整合型英文 **Research topic** 串起 T1～T3，接著提出 **Central research hypothesis**，再點出 **The original proposal already incorporates...** 來把舊提案（原專案提案）與新技術（DIC 5）接在一起。
- **重要提醒（給實驗室 Antigravity）**：ChatGPT 生成的論文若未經外部檢索核對容易有幻覺；回實驗室實作時，務必用真實可查證的論文（arXiv / IEEE / ACM / NeurIPS / ICLR 等）來填寫 Article Summary Table，再搭配 ~2000 words 的嚴謹英文或雙語討論。

### 2026-12-09 10:44｜截圖 08～09：教授套用 `A2Z outline example.pdf` 規範（`08`, `09`）
- **重大發現**：教授要求 ChatGPT 嚴格按照課程的 **A2Z Outline** 格式來組織 Intro / Related Work / Proposed Scheme：
  - **Related Work（M–O）**：必須把文獻解方按「from old to new, simple to complex」分類，加入新趨勢／novelty，並做 SWOT 優缺點評論＋**`4x5 table` 歸納**。
  - **Proposed Scheme（PA–PM）**：明確規範了 13 個寫作要素（Aim、Background/Benefit、Cure/Cause、Design 典範轉移、Elements、Formulation、Graph 架構圖、How、Implementation/Interaction/Flowchart/Pseudocode、Jump to an example、Key points contribution、Later simulation、Math proof）。
- **寫作策略**：這兩張截圖的文字已完整轉錄進 `CLASS_NOTES.md`，回實驗室直接照 `G–L`、`M–O`、`PA–PM` 結構撰寫即可大幅提升作業完整度。

### 2026-12-09 10:47｜截圖 10：核心定位式與 Overleaf LaTeX Prompt（`10_chatgpt_prompt_overleaf_latex.jpg`）
- **寫作品質重點**：
  - Related Work 與 Proposed Scheme 的分工界線（基礎原理 vs. 完整推導與實作）。
  - 文獻須兼顧 **AI 技術** 與 **Domain Knowledge**，且逐篇查證出版資訊。
  - 用一個三元加法定位式（`T1 + T2 + T3`）＋ 一句 `From ... to ...` 典範轉移宣言收束研究定位。
- **格式線索**：教授下 Prompt `give me a complete latex for overleaf for this section`，回實驗室需確認使用者自己的 DIC 1～4 模板是 Overleaf/LaTeX 還是其他格式，若也用 Overleaf 則可直接產出完整 `.tex` 檔與表格。

### 2026-12-09 10:49｜白板 11：DIC 5 三大核心步驟總結（白板標題誤寫為 DIC6）（`11_whiteboard_dic6_3_core_goals.jpg`）
- **白板核心（1～3 點為 DIC 5，第 4 點無關）**：
  1. **脈絡搞清楚 DL**：理解深度學習各分支路徑的演進全貌。
  2. **定位我自己的研究發展（→ 2026–2027）**：把自己的專題從現有基礎往 2026–2027 前沿推進，收斂出最核心的技術路線。
  3. **Article Summary Table（研究相關）**：以與自身專題研究直接相關的文獻建表並進行學術討論。
- **視覺化啟發（供資訊圖表參考）**：白板上的「DL 分支樹」＋「既有圓圈突破往 2026–2027 的箭頭」，非常適合作為 DIC 5 **資訊圖表** 的第一層概念視覺化結構，再往下接 T1～T3 的 Proposed Scheme 架構圖。

### 2026-12-09 10:51｜原截圖 12（已整併至 13）：反向詢問技術所屬 Success Path
- **教授示範 Prompt**：`flow matching belong to which success path`
- **做法重點**：若專題中已經有想導入的具體進階技術，可以直接用這類 Prompt 反查它屬於哪一條 Success Path（如 Flow Matching → Generative Learning 生成模型路徑），再展開該路徑的技術演進史。另外畫面右下角可見教授瀏覽器有裝對話 `SELECT / EXPORT` 工具。

### 2026-12-09 10:54｜截圖 13：Success Path 視覺化演進圖示範（`13_chatgpt_flow_matching_evolution_diagram.jpg`）
- **兩項新細節**：
  1. 回覆提及 `according to our latest December 7 Deep Learning Top 10 Success Paths classification`（代表教授在課堂前幾天的課程記憶／資料中就已建立過 Top 10 分類）。
  2. 輸出直接包含一張極清楚的**垂直時間軸演化圖**：年份（2013→2014→2015→2020→最新）＋ 方法名稱 ＋ 一句機制副標，**並用深色高亮方塊標出本專題要採用的技術（Flow Matching）**。
- **對實驗室產出的價值**：這就是資訊圖表極佳的參考範本之一（回實驗室可用 Python/SVG/HTML/Mermaid/Draw.io 甚至高解析圖片直接生成這類「演進時間軸高亮圖」＋「T1～T3 系統架構圖」）。

---

## Session 2 結尾：課堂收尾與打包（2026-12-09 10:56）
- **圖片清理**：已移除 2 張「生成中過渡畫面」的重複圖檔（原 `06` 與 `12`），`screenshots/` 保留 11 張核心無重複圖片並完成索引。
- **交接準備完成**：已將所有課堂規範（白板三步驟、Top 10 Success Paths 雙向定位、Top 3 收斂法、A2Z Outline `G–L` / `M–O` / `PA–PM`、Overleaf LaTeX、垂直演進高亮圖風格）完整沉澱至 `CLASS_NOTES.md`、`DRAFTS.md` 與 `HANDOFF.md`。
- **下一步**：使用者將整個 `DIC6` 資料夾同步帶回實驗室電腦，交由實驗室 Antigravity 結合 Final Project 資料（或先前的 DIC 1～4，若有關聯）執行最終作業產出。

### 2026-12-09 11:47｜補充勘誤：本次作業實際編號為 DIC 5
- **使用者確認**：教授在 iLearning 3.0 把作業標題誤植為 `DIC6`（本資料夾與 GitHub 倉庫沿用 `DIC6` 名稱不改動），但**實際上本次作業是 DIC 5**，因此實驗室電腦上既有的先前作業應為 **DIC 1～4**（且已同步補上防呆規則：若 DIC 1～4 與本次 Final Project 無關則直接跳過、不硬湊）。
- **2026-12-09 11:51｜更新作業 PDF**：教授已將 iLearning 3.0 作業標題更正為 `DIC5-proposed scheme with advanced core techniques`，工作區已替換為最新版 `DIC5-proposed scheme with advanced core techniques _ iLearning 3.0.pdf`（內容與先前相同，僅修正標題）。

---

## Session 3：結合 Final Project 產出作業（2026-12-10，Claude Code）
- **Final Project 確認**：專題為 **LabSteward — 實驗室財產管理 AI Agent**（`https://github.com/dainosososo/AIOT_final`）。已讀 `README.md`、`DESIGN.md`、`docs/paper/labsteward_ieee.tex`。v1 已有：ReAct Planner + 4 個唯讀確定性工具、`rules.yaml` 規則引擎、先共享再採購、雙軌殘值、RBAC、PI 人工核准、Audit Log。
- **輸出格式**：使用者指定 **Overleaf LaTeX**（沿用專題論文的 IEEEtran conference 格式）。
- **Success Path 判定**：補齊 Top 10（P6 Foundation Models & Alignment、P7 Retrieval- & Tool-Augmented Agents、P8 Trustworthy & Uncertainty-Aware DL、P9 Efficient & Edge AI、P10 Time-Series & Sensor Learning）。主路徑 **P7**，輔以 **P8**、**P10**。
- **Top 3 收斂依據**：直接對準 v1 論文自己承認的限制（使用率是手填欄位、沒有 RAG 檢索、殘值沒有校準區間、人工審核門檻 τ 未定義）。
  - **T1 Agentic Hybrid RAG**（Know the Rules／Evidence）：BM25 + dense + RRF，逐條 claim 驗證引用並與規則引擎數字比對。
  - **T2 Conformal UQ + 風險控制升級閘門**（Know What You Don't Know／Reliability）：殘值用 CQR 區間；以 Conformal Risk Control 取代未定義的 τ，PI 核准佇列的結果當校準標籤（閉環）；ACI 處理漂移。
  - **T3 IoT 使用率感測 + NILM（Seq2Point）**（Know What Is Really Used／Reality）：智慧插座量測使用率並給 conformal 區間，TRANSFER 只在區間上界 < 20% 時才建議。
- **定位公式**：`Agentic Hybrid RAG (T1: Evidence) + Conformal UQ (T2: Reliability) + Utilisation Sensing (T3: Reality)`；*From record-based, rule-only bookkeeping to sensing-grounded, evidence-cited and risk-controlled agentic stewardship.*
- **產出檔案**：`overleaf/main.tex`（及 `DIC5_LabSteward2_overleaf.zip`）：Part A（Top 10 路徑表、演進高亮資訊圖、候選→Top 3 表、Research Topic／Central Hypothesis／The original proposal already incorporates）、I. Introduction (G–L)、II. Related Work (M–O，含 18 篇 Article Summary Table、SWOT 4x5 table)、III. Proposed Scheme (PA–PM，含架構資訊圖、演算法、範例、CQR 覆蓋率與風險控制證明)、IV. Simulation 規劃 (Q–S)。所有圖皆為 TikZ。
- **誠實揭露**：專題尚未執行任何實驗；PJ 範例中的數字皆標註為 illustrative。

---

# Part 2：Claude Code 對話逐字稿

## 第 1 輪

### 🧑 使用者

請分析檔案裡的所有md檔，一步一步告訴我DIC5要做甚麼

### 🤖 Claude

我讀完了 6 個 md 檔：README、HANDOFF、CLASS_NOTES、DRAFTS、DIALOGUE_LOG、screenshots/INDEX。下面整理 DIC5 要做的事。

##### 先掌握重點

- **作業名稱**：DIC5-proposed scheme with advanced core techniques。iLearning 原本把標題誤植成 DIC6，所以資料夾還叫 DIC6。
- **截止日**：**2026-12-12，不能遲交**，佔成績 5%。今天是 12/10，**只剩大約 2 天**。
- **作業說明有兩點**：
  1. 判斷你的專題屬於哪一條 AI 技術的 Success Path。
  2. 找出可以用的潛在技術，整理成 Article Summary Table。
- **要繳交兩樣東西**：
  1. **對話**：你和 AI 討論的紀錄。
  2. **期末專題的部分 Intro / Related Work / Proposed Scheme**，裡面要有 Article Summary Table 和資訊圖表。

白板上的總綱只有三步：①先弄清楚 DL 技術演進的脈絡；②定位自己的研究，往 2026–2027 推進；③做出跟自己研究相關的 Article Summary Table。

---

##### 一步一步做

###### Step 0：先確定你的 Final Project 主題 ⚠️ 最關鍵
- 課堂電腦上沒有你的專題資料，所以 [DRAFTS.md](DRAFTS.md) 裡跟專題有關的地方全部標成 `[LAB_TODO]`，還是空的。
- 先找出你的 Final Project 題目，或之前的提案。如果 DIC 1～4 跟這次專題有關，就拿來當基礎；**無關的話直接跳過，不要硬湊**。
- 順便確認兩件事：
  - 以前的作業是用 **Overleaf LaTeX**（教授示範的格式），還是 Word／Markdown？
  - 「對話」要用什麼格式交（PDF、Markdown 或截圖）？

###### Step 1：列出完整的 Top 10 DL Success Paths，並定位你的專題
- 用教授的 Prompt：`List top 10 DL success path and their important techniques up to date`
- 每條路徑都要列「歷史演進（附年份）」和「2026–2027 前沿方向」。
- 課堂只拍到 P1～P5，**P6～P10 要自己補**。可以考慮的方向有多模態、推理、邊緣部署／推論效率、Adaptation 等。
- 從中選出跟你專題最相關的 **1～2 條路徑**，並說明為什麼選它。
- 也可以反過來查：用 `[技術名] belong to which success path` 確認某個技術屬於哪條路徑。

###### Step 2：先發散候選技術，再收斂成 Top 3（T1～T3）
- 從你的專題延伸出多個前沿 AI 技術候選，填進 DRAFTS 的 §2.1 候選表。
- 再用「Focus on top 3」的原則收斂成 **T1、T2、T3**。每一項都要：
  - 對應一個**明確的研究問題**；
  - 有一句話定位，例如 *Know What You Don't Know*；
  - 三者能**串成一個完整系統**，而不是一堆技術關鍵字。
- 課堂範例是 DietSense 2.0：T1 Agentic RAG、T2 UQ、T3 Active Information Acquisition，三者組成閉環推理系統。

###### Step 3：查真實論文，做 Article Summary Table
- Prompt：`give me an article summary table and 2000 words of discussions`
- **論文一定要真實、能查到**（arXiv、IEEE、ACM、NeurIPS 等），不能用 AI 編出來的。
- 文獻要兩邊都有：**AI 技術本身**的論文，和**你專題應用領域（Domain Knowledge）**的論文。
- 文章開頭依序寫：整合後的 **Research Topic** → T1～T3 → **Central Research Hypothesis** → 「The original proposal already incorporates...」，用來接上你原本的提案。

###### Step 4：照 A2Z Outline 寫三個章節
- **I. Introduction（G～L）**：現況 → 挑戰 → 文獻分類 → 優缺點評論 → Novelty 與貢獻 → 文章結構。
- **II. Related Work（M～O）**：
  - 方法分類要從舊到新、從簡到繁；
  - 寫出新趨勢和你的 novelty；
  - 做 **SWOT 評論，並整理成 4x5 table**；
  - 深度大約 2000 字。
  - **數學推導不要放在這一章。**
- **III. Proposed Scheme（PA～PM，共 13 項）**：特別注意 PG 架構圖、PI 流程圖或偽代碼、PJ 具體範例、PM 數學推導。
- 最後用一個定位公式收尾：`T1 + T2 + T3`，再加一句「From [舊典範] to [新典範]」。
- 如果用 Overleaf：`give me a complete latex for overleaf for this section`

###### Step 5：做資訊圖表
- **演進高亮圖**：仿照截圖 13，做垂直時間軸，每格寫年份、技術名和機制副標。舊方法用灰底，你選的新技術用深綠色高亮。
- **T1～T3 系統架構圖**：對應 PG，畫出輸入 → 三個模組怎麼互動 → 輸出。
- 也可以把白板上的「DL 分支樹 → 既有研究 → 2026–2027」做成一張概念圖。

###### Step 6：整理「對話」繳交檔
- 把課堂的 [DIALOGUE_LOG.md](DIALOGUE_LOG.md) 和你之後跟 AI 的對話整合成一份，匯出後繳交。

---

##### 完成度

課堂上已經整理好所有規範、Prompt 和寫作骨架。**真正的內容還都沒寫**：專題主題、P6～P10、T1～T3、論文表、三個章節和圖表都還是空的。

時間只剩 2 天，最卡的是 Step 0。如果你告訴我 Final Project 的題目，或專題檔案放在哪裡，我可以直接從 Step 1 開始幫你寫。也請告訴我你要用 LaTeX 還是 Markdown／Word 格式。

## 第 2 輪

### 🧑 使用者

專題檔案:https://github.com/dainosososo/AIOT_final
用Overleaf LaTeX

### 🤖 Claude

正在讀你的專題 LabSteward（實驗室財產管理 AI Agent）的設計文件與論文初稿，接著會規劃 T1～T3 並產出 LaTeX。

I can't compile LaTeX on this machine (no TeX install, Docker isn't running), so I'll stick to standard packages that Overleaf has built in and check the syntax carefully as I write.

Subsections M/N/O and PA–PM already carry their own letters, so IEEEtran's automatic "A., B." numbering would collide with them. I'll switch those headings to unnumbered:

Shell escaping is getting in the way, so I'll do the replacement and the checks in a Python script instead:

The Related Work prose is now about 1,600 words, not counting the text inside the two tables. Next I'll zip the folder for Overleaf upload and log this session in the dialogue file:

DIC5 的 LaTeX 已經寫好，**但我還沒編譯過**：這台電腦沒裝 LaTeX，Docker 也沒在跑。我只做了結構檢查：環境配對、`\cite` 和 `\ref` 都對得上、全檔只有 ASCII 字元。請上傳 Overleaf 跑一次（pdfLaTeX，按兩次 Recompile），有錯誤直接把訊息貼給我。

- 上傳用：[DIC5_LabSteward2_overleaf.zip](../DIC5_LabSteward2_overleaf.zip)（Overleaf → New Project → Upload Project）
- 原始檔：[overleaf/main.tex](main.tex)。所有圖都用 TikZ 畫在檔案裡，不需要另外附圖檔。

##### 內容規劃
你的專題是 **LabSteward**（實驗室財產管理 AI Agent）。我把 T1～T3 對準 v1 論文自己寫出來的限制來選：使用率是手填的、沒有 RAG 檢索、殘值沒有區間、人工審核門檻 τ 還沒定。

| | 核心技術 | 一句話定位 | 對應路徑 |
|---|---|---|---|
| T1 | Agentic Hybrid RAG（BM25 + dense，逐條驗證引用） | Know the Rules | P7（主路徑） |
| T2 | Conformal UQ：殘值區間 + 用 Conformal Risk Control 取代 τ | Know What You Don't Know | P8 |
| T3 | 智慧插座 + NILM（Seq2Point）量測使用率 | Know What Is Really Used | P10（呼應 AIoT 課程） |

三者串成一個閉環：PI 核准佇列的結果拿來當 T2 的校準資料。

##### 文件結構（對齊課堂規範）
- **Part A**：補齊的 Top 10 Success Paths 表（含 P6～P10）、演進高亮資訊圖（灰底是舊方法，綠底是本專題採用的技術）、候選技術收斂到 Top 3 的兩張表、Research Topic、Central Hypothesis、「The original proposal already incorporates…」
- **I. Introduction**：G～L
- **II. Related Work**：M～O，含 18 篇的 Article Summary Table（AI 技術和 Domain 文獻都有）、SWOT 4×5 table。正文討論約 1,600 字，不含表格內文字，比教授要的 2,000 字少一些。
- **III. Proposed Scheme**：PA～PM，含架構資訊圖、偽代碼、範例，以及 CQR 覆蓋率和風險控制的定理與證明
- **IV. Simulation**：Q～S 規劃

##### 需要你注意
1. **專題目前沒有任何實驗數據**，所以文中沒有放結果。PJ 範例裡的數字都標成 illustrative（示意值）。
2. **參考文獻是我憑記憶整理的**，都是知名論文，但我沒有逐篇上網核對。教授強調文獻要真實，交之前請抽查幾篇的年份和會議名稱。
3. 用英文寫，跟你們專題論文一致；作者沿用論文的 5 位組員。這是個人作業，如果只能放你自己的名字，請改 `\author`。
4. **繳交項「1. 對話」**：我把這次的決策紀錄補進 [DIALOGUE_LOG.md](../DIALOGUE_LOG.md) 的 Session 3，你也可以直接匯出這段對話一起交。

## 第 3 輪

### 🧑 使用者

所以我要交什麼檔案

### 🤖 Claude

要交兩樣東西，對應作業 PDF 的兩個繳交項目：

##### 1. 對話
你和 AI 討論的紀錄，有兩個來源：
- **[DIALOGUE_LOG.md](../DIALOGUE_LOG.md)**：課堂的整理紀錄，加上今天的 Session 3（專題確認、選 T1～T3 的理由）。
- **這次跟我的對話**：可以從 VS Code 的 Claude 對話視窗複製或匯出，或是截圖。

建議把這兩份合成一個 PDF 交。課堂上沒有規定格式，你以前 DIC 1～4 怎麼交，這次就照做。

##### 2. Intro / Related Work / Proposed Scheme（含 Article Summary Table 和資訊圖表）
- **Overleaf 編譯出來的 PDF**：把 [DIC5_LabSteward2_overleaf.zip](../DIC5_LabSteward2_overleaf.zip) 上傳到 Overleaf，Recompile 之後按 Download PDF。
- Article Summary Table、SWOT 4×5 表和資訊圖表都已經在這份 PDF 裡，**不用另外交圖檔**。
- 如果 iLearning 可以上傳多個檔案，可以把 `main.tex` 或 zip 一起附上當原始檔，但這是可選的。

##### 交之前
1. 先在 Overleaf 確認可以正常編譯。我這邊沒辦法編譯，有錯誤就把訊息貼給我。
2. 抽查幾篇參考文獻的年份和出處。
3. 這是個人作業，作者欄如果要只放你自己，記得改。

**截止日是 12/12，不收遲交**，最好明天就上傳。

## 第 4 輪

### 🧑 使用者

幫我建一個資料夾，裡面放要push到github的檔案，包含把對話統整成一個檔案、LaTeX的統整paper、資訊圖表、article summary table幫我從paper裡額外獨立截圖出來放進資料夾裡(截圖的圖片幫我在裡面見一個imges子資料夾)

