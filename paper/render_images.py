"""Render each page of assets.pdf to a PNG in ../images/.

Usage (from this folder, after downloading assets.pdf from Overleaf):
    pip install pypdfium2 pillow
    python render_images.py            # 300 dpi
    python render_images.py --dpi 200
"""
import argparse
import pathlib

import pypdfium2 as pdfium

NAMES = [
    "fig1_success_path_evolution",
    "fig2_research_positioning",
    "fig3_architecture",
    "table_article_summary",
    "table_swot_4x5",
    "table_top10_success_paths",
    "table_candidates",
    "table_top3_core_techniques",
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default="assets.pdf")
    ap.add_argument("--out", default="../images")
    ap.add_argument("--dpi", type=int, default=300)
    args = ap.parse_args()

    here = pathlib.Path(__file__).resolve().parent
    pdf_path = (here / args.pdf).resolve()
    out_dir = (here / args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    pdf = pdfium.PdfDocument(str(pdf_path))
    if len(pdf) != len(NAMES):
        print(f"warning: assets.pdf has {len(pdf)} pages, expected {len(NAMES)}")
    for i, page in enumerate(pdf):
        name = NAMES[i] if i < len(NAMES) else f"asset_{i + 1}"
        img = page.render(scale=args.dpi / 72, fill_color=(255, 255, 255, 255)).to_pil()
        target = out_dir / f"{name}.png"
        img.save(target)
        print(f"{target.name}: {img.width}x{img.height}")


if __name__ == "__main__":
    main()
