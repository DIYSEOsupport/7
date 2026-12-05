"""Build pdf/owner-guide.pdf from OWNER_GUIDE.md (links stay clickable).

Needs: pip install markdown   (and Playwright, which this machine already has)
Run from the repo root:  python3 tools/make_owner_guide.py
"""
import json
import pathlib
import subprocess

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
md = (ROOT / "OWNER_GUIDE.md").read_text(encoding="utf-8")
md = md.replace("- [ ] ", "- &#9744; ")          # checklist boxes
body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Seven Grill Sports Bar: Website Owner's Guide</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Barlow:wght@400;600&family=Barlow+Condensed:wght@600;700&display=swap">
<style>
@page {{ size: Letter; margin: 0.6in 0.65in; }}
body {{ font-family: Barlow, system-ui, sans-serif; color: #1E1A16; font-size: 11pt; line-height: 1.5; margin: 0; }}
.top {{ display: flex; align-items: center; gap: 12px; padding: 14px 18px; background: #1C1C1C; border-bottom: 4px solid #C8242F; border-radius: 6px; margin-bottom: 18px; }}
.top img:first-child {{ height: 64px; width: 64px; }}
.top img:last-child {{ height: 70px; width: auto; }}
h1 {{ font-family: "Big Shoulders Display", Impact, sans-serif; text-transform: uppercase; font-size: 26pt; line-height: 1; margin: 0 0 10px; }}
h2 {{ font-family: "Big Shoulders Display", Impact, sans-serif; text-transform: uppercase; color: #C8242F; font-size: 18pt; margin: 22px 0 6px; padding-bottom: 4px; border-bottom: 2px solid #8C5A2B; break-after: avoid; }}
h3 {{ font-family: "Barlow Condensed", sans-serif; text-transform: uppercase; letter-spacing: .06em; font-size: 12.5pt; margin: 16px 0 4px; break-after: avoid; }}
h2 + *, h3 + * {{ break-before: avoid; }}
a {{ color: #C8242F; }}
table {{ border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 10pt; break-inside: avoid; }}
th, td {{ border: 1px solid #CDBFA5; padding: 5px 8px; text-align: left; vertical-align: top; }}
th {{ background: #F3EBDD; font-family: "Barlow Condensed", sans-serif; text-transform: uppercase; letter-spacing: .05em; }}
code {{ background: #F3EBDD; padding: 1px 4px; border-radius: 3px; font-size: 9.5pt; }}
pre {{ background: #F3EBDD; padding: 8px 10px; border-radius: 4px; white-space: pre-wrap; word-break: break-all; font-size: 9pt; break-inside: avoid; }}
pre code {{ background: none; padding: 0; }}
blockquote {{ margin: 10px 0; padding: 8px 12px; background: #FFF5F5; border-left: 4px solid #C8242F; break-inside: avoid; }}
blockquote p {{ margin: 0; }}
hr {{ border: 0; border-top: 1px solid #CDBFA5; margin: 18px 0; }}
li {{ margin: 2px 0; }}
</style></head><body>
<div class="top"><img src="{(ROOT / 'assets/logo-mark.png').as_uri()}" alt=""><img src="{(ROOT / 'assets/wordmark.webp').as_uri()}" alt="Seven Grill Sports Bar"></div>
{body}
</body></html>"""

out_html = ROOT / "tools" / ".owner-guide.html"
out_html.write_text(html, encoding="utf-8")
out_pdf = ROOT / "pdf" / "owner-guide.pdf"
js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto({json.dumps(out_html.as_uri())}); await p.waitForTimeout(1200);
  await p.pdf({{ path: {json.dumps(str(out_pdf))}, printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888">Seven Grill Sports Bar · Website Owner\\'s Guide · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' }});
  await b.close();
}})();
"""
subprocess.run(["node", "-e", js], check=True)
out_html.unlink()
print("wrote", out_pdf.relative_to(ROOT))
