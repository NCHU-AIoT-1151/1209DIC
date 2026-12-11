# DIC5 — Proposed Scheme with Advanced Core Techniques

**Final Project：** LabSteward（實驗室財產管理 AI Agent）→ <https://github.com/dainosososo/AIOT_final>
**本次作業主題：** *LabSteward 2.0: Sensing-Grounded, Uncertainty-Aware Agentic RAG for Regulation-Compliant Laboratory Asset Stewardship*

| 繳交項目 | 檔案 |
|---|---|
| 1. 對話 | [`DIC5_dialogue.md`](DIC5_dialogue.md)：課堂整理紀錄 ＋ 與 AI 完成作業的對話逐字稿 |
| 2. Intro / Related Work / Proposed Scheme（LaTeX paper） | [`paper/main.tex`](paper/main.tex)、`paper/main.pdf` |
| 資訊圖表 | [`fig1_success_path_evolution.png`](images/fig1_success_path_evolution.png)、[`fig2_research_positioning.png`](images/fig2_research_positioning.png)、[`fig3_architecture.png`](images/fig3_architecture.png)（見下方[資訊圖表](#資訊圖表)） |
| Article Summary Table | [`table_article_summary.png`](images/table_article_summary.png)（另附 SWOT 4x5、Top-10 Success Paths、候選技術、Top-3 表，見下方[表格](#表格)） |

## 研究定位

```
Agentic Hybrid RAG (T1: Evidence) + Conformal UQ (T2: Reliability) + Utilisation Sensing (T3: Reality)
From record-based, rule-only bookkeeping to sensing-grounded, evidence-cited and risk-controlled agentic stewardship.
```

| ID | 核心技術 | 定位 | Success Path |
|---|---|---|---|
| T1 | Agentic Hybrid RAG（BM25 + dense + RRF，逐條驗證引用） | Know the Rules | P7 Retrieval- & Tool-Augmented Agents（主路徑） |
| T2 | Conformal UQ（CQR 殘值區間 ＋ Conformal Risk Control 升級閘門） | Know What You Don't Know | P8 Trustworthy & Uncertainty-Aware DL |
| T3 | 智慧插座 ＋ NILM（Seq2Point）量測使用率 | Know What Is Really Used | P10 Time-Series & Sensor Learning (AIoT) |

## 資訊圖表

**Fig. 1 — DL Success Path Evolution**

![DL Success Path Evolution](images/fig1_success_path_evolution.png)

**Fig. 2 — Research Positioning**

![Research Positioning](images/fig2_research_positioning.png)

**Fig. 3 — LabSteward 2.0 Architecture**

![LabSteward 2.0 Architecture](images/fig3_architecture.png)

## 表格

**Article Summary Table（AI Techniques T1–T3 and Domain Knowledge）**

![Article Summary Table](images/table_article_summary.png)

**SWOT 4×5 Table of Method Families**

![SWOT 4x5 Table](images/table_swot_4x5.png)

**Top-10 DL Success Paths**

![Top-10 DL Success Paths](images/table_top10_success_paths.png)

**Candidate Techniques and Top-3 Decision**

![Candidate Techniques](images/table_candidates.png)

**Three Core Techniques (T1–T3)**

![Three Core Techniques](images/table_top3_core_techniques.png)

## 資料夾結構

```
DIC5_submission/
├── README.md
├── DIC5_dialogue.md                # 繳交項 1：對話
├── images/                         # 由 paper/assets.pdf 轉出的 PNG
└── paper/
    ├── main.tex                    # 論文主檔（IEEEtran conference）
    ├── main.pdf                    # Overleaf 編譯結果
    ├── assets.tex                  # 每張圖／表各自一頁（與論文同一份原始碼）
    ├── assets.pdf
    ├── figures/*.tex               # 3 張 TikZ 資訊圖表
    ├── tables/*.tex                # 5 張表格
    ├── references.tex              # 參考文獻
    ├── shared_defs.tex             # 共用顏色與欄位定義
    └── render_images.py            # assets.pdf → images/*.png
```

## 重新產生 PDF 與圖片

1. 把 `paper/` 壓成 zip → [Overleaf](https://www.overleaf.com) → New Project → Upload Project。
2. 用 `main.tex`（pdfLaTeX）編譯 → 下載 PDF，存成 `paper/main.pdf`。
3. Menu → Main document 改成 `assets.tex` → Recompile → 下載 PDF，存成 `paper/assets.pdf`。
4. `cd paper && python render_images.py`，PNG 會輸出到 `images/`。

> 專題尚未進行實驗；論文中的範例數字皆標示為 illustrative（示意值）。
