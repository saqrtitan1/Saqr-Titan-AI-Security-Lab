from pathlib import Path
import markdown
from weasyprint import HTML, CSS

DIR = Path.home() / "saqr_titan_reports" / "reports"

CSS_TXT = """
@page { size: A4; margin: 2cm 1.5cm;
  @bottom-center { content: "Saqr Titan Cyber Lab — " counter(page) " / " counter(pages); font-size: 8pt; color: #777; }
  @top-right { content: "Public — Sanitized"; font-size: 8pt; color: #aaa; } }
body { font-family: "DejaVu Sans", sans-serif; font-size: 10pt; line-height: 1.5; }
h1 { font-size: 20pt; color: #16213e; border-bottom: 3px solid #16213e; padding-bottom: 6px; }
h2 { font-size: 14pt; color: #16213e; border-bottom: 1px solid #ccc; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; page-break-inside: avoid; }
th, td { border: 1px solid #bbb; padding: 5px 8px; text-align: left; }
th { background: #16213e; color: #fff; }
tr:nth-child(even) { background: #f5f5fa; }
code { background: #eef0f6; color: #c7254e; padding: 1px 4px; border-radius: 3px; font-family: "DejaVu Sans Mono", monospace; font-size: 8.5pt; }
pre { background: #16213e; color: #e6e6e6; padding: 8px; border-radius: 4px; font-size: 8pt; page-break-inside: avoid; }
pre code { background: transparent; color: #e6e6e6; }
"""

md_files = sorted(DIR.glob("*.md"))
print(f"Converting {len(md_files)} files...")
for md in md_files:
    body = markdown.markdown(md.read_text(encoding="utf-8"),
                             extensions=["tables", "fenced_code", "sane_lists"])
    html = f'<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>{body}</body></html>'
    pdf = md.with_suffix(".pdf")
    try:
        HTML(string=html, base_url=str(DIR)).write_pdf(str(pdf), stylesheets=[CSS(string=CSS_TXT)])
        print(f"  OK  {pdf.name}  ({pdf.stat().st_size/1024:.1f} KB)")
    except Exception as e:
        print(f"  FAIL {pdf.name}: {e}")
