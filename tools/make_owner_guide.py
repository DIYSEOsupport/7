"""Build pdf/owner-guide.pdf from OWNER_GUIDE.md, styled like the website (links stay clickable).

Needs: pip install markdown pypdf   (and Playwright, which this machine already has)
Run from the repo root:  python3 tools/make_owner_guide.py
"""
import json
import pathlib
import re
import subprocess

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
md = (ROOT / "OWNER_GUIDE.md").read_text(encoding="utf-8")
md = md.replace("- [ ] ", "- &#9744; ")          # checklist boxes
title, _, md = md.partition("\n")                  # "# Website Owner's Guide" goes on the cover
body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])

# "## 5. Making everyday updates" -> big number + heading, like the site's section heads
body = re.sub(r"<h2>(\d+)\. (.*?)</h2>",
              lambda m: f'<h2><span class="sec-num">{int(m.group(1)):02d}</span><span>{m.group(2)}</span></h2>', body)
# Each section gets an id so the table of contents can link to it
body = re.sub(r'<h2><span class="sec-num">(\d+)</span>', lambda m: f'<h2 id="s{int(m.group(1))}"><span class="sec-num">{m.group(1)}</span>', body)
sections = re.findall(r'<h2 id="s(\d+)"><span class="sec-num">\d+</span><span>(.*?)</span></h2>', body)
# The intro (everything before the first section) shares page 1 with the table of contents
intro, _, rest = body.partition('<hr />')
# Swap the plain "What's inside" list for a linked table of contents with page numbers (filled in below)
intro = re.sub(r"<p><strong>What's inside:</strong></p>\s*<ol>.*?</ol>", "TOC_HERE", intro, flags=re.S)
toc = ('<nav class="toc"><div class="eyebrow">Contents</div><ol>' + "".join(
    f'<li><a href="#s{n}"><span class="toc-n">{int(n):02d}</span><span class="toc-t">{t}</span>'
    f'<span class="toc-dots"></span><span class="toc-p">{{PAGE_{n}}}</span></a></li>' for n, t in sections) + '</ol></nav>')
intro = intro.replace("TOC_HERE", toc)

asset = lambda f: (ROOT / "assets" / f).as_uri()
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Seven Grill Sports Bar: Website Owner's Guide</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Barlow:ital,wght@0,400;0,600;0,700;1,400&family=Barlow+Condensed:wght@600;700&display=swap">
<style>
/* Website colors: charcoal, red, bronze, cream (light theme of the site) */
:root {{ --char:#3B3839; --char2:#454142; --red:#D62F3C; --red-hi:#E63946; --bronze:#8C5A2B; --bronze-hi:#C9915E;
        --cream:#F7F1E3; --card:#FFFBF2; --line:#DDD2BC; --ink:#1C1C1C; --muted:#5F5557;
        --display:"Big Shoulders Display","Arial Narrow",Impact,sans-serif; --body:"Barlow",system-ui,sans-serif;
        --util:"Barlow Condensed","Arial Narrow",sans-serif; }}
@page {{ size: Letter; margin: 0.65in 0.7in 1in; }}
@page cover {{ margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ font-family: var(--body); color: var(--ink); font-size: 10.8pt; line-height: 1.55; margin: 0; }}

/* Cover: dark like the website, with the owner's full logo */
.cover {{ page: cover; height: 10.99in; width: 8.5in; background: var(--char); color: #fff; display: flex; flex-direction: column;
          align-items: center; justify-content: center; text-align: center; padding: 0.8in; break-after: page; position: relative; }}
.cover::before, .cover::after {{ content: ""; position: absolute; left: 0; right: 0; height: 10px; background: var(--red-hi); }}
.cover::before {{ top: 0; }} .cover::after {{ bottom: 0; }}
.cover .mark {{ width: 2.6in; height: 2.6in; filter: drop-shadow(0 8px 16px rgba(0,0,0,.45)); }}
.cover .word {{ width: 4.6in; height: auto; margin-top: .15in; filter: drop-shadow(0 6px 12px rgba(0,0,0,.45)); }}
.cover .eyebrow {{ color: var(--red-hi); margin-top: .55in; }}
.cover h1 {{ font-family: var(--display); font-weight: 900; text-transform: uppercase; font-size: 54pt; line-height: .92; margin: 8px 0 14px; letter-spacing: .01em; }}
.cover .tag {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .14em; font-weight: 600; color: var(--bronze-hi); font-size: 12pt; }}
.cover .addr {{ margin-top: .5in; color: #bdb1b3; font-size: 10pt; letter-spacing: .04em; }}
/* DIYSEO logo and slogan on a cream card so its navy line shows on the dark cover */
.cover .by {{ position: absolute; bottom: .55in; left: 50%; transform: translateX(-50%); background: #f6efd9; border-radius: 12px;
             padding: 10px 18px; display: flex; align-items: center; gap: 14px; }}
.cover .by img:first-child {{ height: 64px; width: 64px; }}
.cover .by .slogan {{ font-family: Inter, Helvetica, Arial, sans-serif; font-weight: 800; font-size: 19px; line-height: 1.12; letter-spacing: -.01em;
                     text-align: left; white-space: nowrap; }}
.cover .by .slogan span {{ display: block; }}

.eyebrow {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .16em; font-weight: 700; font-size: 10pt; color: var(--red); }}

/* Intro page */
.intro h1 {{ display: none; }}
.intro > p:first-of-type {{ font-size: 12pt; line-height: 1.45; margin-top: 0; }}
.intro-unused ol {{ columns: 2; column-gap: 28px; padding-left: 1.4em; font-family: var(--util); font-weight: 600; font-size: 11.5pt; text-transform: uppercase; letter-spacing: .04em; }}
.intro ol li {{ margin: 3px 0; break-inside: avoid; }}
.intro ol li::marker {{ color: var(--red); }}

/* Table of contents */
.toc {{ margin: 14px 0 4px; }}
.toc ol {{ list-style: none; margin: 8px 0 0; padding: 0; border-top: 2px solid var(--bronze); }}
.toc li {{ border-bottom: 1px solid var(--line); margin: 0; }}
.toc a {{ display: flex; align-items: baseline; gap: 10px; padding: 3px 2px; border: 0; color: var(--ink); font-weight: 600; }}
.toc-n {{ font-family: var(--display); font-weight: 900; color: var(--red); font-size: 13pt; width: 30px; }}
.toc-t {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .05em; font-size: 11.5pt; }}
.toc-dots {{ flex: 1; border-bottom: 2px dotted var(--line); transform: translateY(-4px); }}
.toc-p {{ font-family: var(--util); font-weight: 700; color: var(--bronze); font-size: 11.5pt; min-width: 22px; text-align: right; }}

/* Section heads, like the site's: big number, uppercase display type, bronze rule */
h2 {{ font-family: var(--display); font-weight: 900; text-transform: uppercase; font-size: 25pt; line-height: .95; letter-spacing: .01em;
      margin: 0 0 10px; padding-bottom: 8px; border-bottom: 3px solid var(--bronze); display: flex; align-items: baseline; gap: 12px; break-after: avoid; break-before: page; }}
h2 .sec-num {{ color: var(--red); font-size: 30pt; }}
h3 {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .1em; font-weight: 700; font-size: 12.5pt; color: var(--red);
      margin: 18px 0 4px; break-after: avoid; }}
h2 + *, h3 + * {{ break-before: avoid; }}
p {{ margin: 6px 0; }}
a {{ color: var(--red); font-weight: 600; text-decoration: none; border-bottom: 1px solid rgba(214,47,60,.35); }}
strong {{ font-weight: 700; }}
li {{ margin: 3px 0; }}
ul li::marker {{ color: var(--red); }}
ol li::marker {{ color: var(--red); font-weight: 700; }}
hr {{ border: 0; height: 0; margin: 10px 0; }}

/* Tables like the site's hours table */
table {{ border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 9.8pt; break-inside: avoid; background: var(--card); border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px 9px; text-align: left; vertical-align: top; }}
th {{ background: var(--char); color: #fff; font-family: var(--util); text-transform: uppercase; letter-spacing: .08em; font-weight: 700; font-size: 9.5pt; }}
tr:last-child td {{ border-bottom: 0; }}

code {{ background: #F3EBDD; color: #6b3f19; padding: 1px 5px; border-radius: 4px; font-size: 9.3pt; font-family: ui-monospace, Menlo, Consolas, monospace; }}
pre {{ background: var(--char); color: #f3ebdd; padding: 10px 12px; border-radius: 8px; white-space: pre-wrap; word-break: break-all; font-size: 9pt; break-inside: avoid; }}
pre code {{ background: none; color: inherit; padding: 0; }}

/* Callouts like the site's Game Day box: cream card, red left edge */
blockquote {{ margin: 12px 0; padding: 10px 14px; background: var(--card); border: 1px solid var(--line); border-left: 5px solid var(--red-hi);
              border-radius: 8px; break-inside: avoid; }}
blockquote p {{ margin: 0; }}
blockquote strong:first-child {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .08em; color: var(--red); }}

/* Running header on every page after the cover */
.runhead {{ display: flex; align-items: center; gap: 10px; padding: 6px 14px; background: var(--char); border-bottom: 4px solid var(--red-hi);
            border-radius: 8px; margin-bottom: 12px; }}
.runhead img:first-child {{ height: 52px; width: 52px; }}
.runhead img:nth-child(2) {{ height: 56px; width: auto; }}
.runhead span {{ margin-left: auto; color: var(--bronze-hi); font-family: var(--util); text-transform: uppercase; letter-spacing: .14em; font-weight: 700; font-size: 10pt; }}
</style></head><body>

<section class="cover">
  <img class="mark" src="{asset('logo-mark.png')}" alt="">
  <img class="word" src="{asset('wordmark.webp')}" alt="Seven Grill Sports Bar">
  <div class="eyebrow">Your neighborhood bar, online</div>
  <h1>{title.lstrip('# ').strip()}</h1>
  <div class="tag">Run it · Update it · Grow it</div>
  <div class="addr">Seven Grill Sports Bar · Port Charlotte, FL · Seven.com</div>
  <div class="by"><img src="{asset('diyseo-logo.png')}" alt="DIYSEO"><div class="slogan"><span style="color:#dc763a">No budget.</span><span style="color:#446386">No tech skills.</span><span style="color:#1c2d3d">No problem.</span></div></div>
</section>

<div class="runhead"><img src="{asset('logo-mark.png')}" alt=""><img src="{asset('wordmark.webp')}" alt="Seven Grill Sports Bar"><span>Owner's Guide</span></div>
<div class="intro">{intro}</div>
{rest}
</body></html>"""

# The cover is printed on its own (no page footer), then joined to the rest
start, _, after = html.partition('<section class="cover">')
cover, _, main = after.partition('</section>')
end = "</body></html>"
out_cover = ROOT / "tools" / ".owner-guide-cover.html"
out_html = ROOT / "tools" / ".owner-guide.html"
out_cover.write_text(start + '<section class="cover">' + cover + '</section>' + end, encoding="utf-8")
main_tpl = start + main
out_pdf = ROOT / "pdf" / "owner-guide.pdf"
tmp_cover, tmp_main = ROOT / "tools" / ".cover.pdf", ROOT / "tools" / ".main.pdf"
# Page footer: page number centered above the red line; DIYSEO logo and slogan left, contact right-aligned (DIYSEO brand colors, Inter)
import base64
wide64 = base64.b64encode((ROOT / "assets" / "diyseo-logo-wide.png").read_bytes()).decode()
# DIYSEO slogan, recreated as text so the three lines sit perfectly level
def slogan(px):
    st = f'display:block;font-family:Inter,Helvetica,Arial,sans-serif;font-weight:800;font-size:{px}px;line-height:1.12;letter-spacing:-.01em;white-space:nowrap;text-align:left'
    return (f'<span style="{st}"><span style="display:block;color:#dc763a">No budget.</span>'
            '<span style="display:block;color:#446386">No tech skills.</span>'
            '<span style="display:block;color:#1c2d3d">No problem.</span></span>')
footer = (
    '<div style="-webkit-print-color-adjust:exact;print-color-adjust:exact;width:100%;margin:0 0.7in;font-family:Inter,Helvetica,Arial,sans-serif;font-size:9.5px;color:#1c2d3d">'
    '<div style="text-align:center;color:#446386;font-weight:600;padding-bottom:4px"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'
    '<div style="padding-top:6px;border-top:2px solid #E63946;display:flex;align-items:center;gap:10px">'
    f'<span style="flex:1;display:flex;align-items:center;gap:10px"><img src="data:image/png;base64,{wide64}" alt="DIYSEO" style="height:40px;width:auto">'
    + slogan(12) + '</span>'
    '<span style="flex:1;text-align:right;line-height:1.4">'
    '<span style="font-weight:700;color:#1c2d3d">Website by <span style="color:#446386">DIY</span><span style="color:#dc763a">SEO</span></span><br>'
    '<span style="font-weight:600;color:#446386">941-500-3707</span> <span style="color:#dc763a">·</span> '
    '<span style="font-weight:600;color:#446386">DIYSEO.support@gmail.com</span></span></div></div>'
)
js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto({json.dumps(out_cover.as_uri())}); await p.waitForTimeout(1500);
  await p.pdf({{ path: {json.dumps(str(tmp_cover))}, printBackground: true, preferCSSPageSize: true }});
  await p.goto({json.dumps(out_html.as_uri())}); await p.waitForTimeout(1500);
  await p.pdf({{ path: {json.dumps(str(tmp_main))}, printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: FOOTER }});
  await b.close();
}})();
"""
js = js.replace("FOOTER", json.dumps(footer))
import pypdf                                       # pip install pypdf

def render(pages):
    html = main_tpl
    for n, _ in sections:
        html = html.replace("{PAGE_%s}" % n, str(pages.get(n, "00")))
    out_html.write_text(html, encoding="utf-8")
    subprocess.run(["node", "-e", js], check=True)
    r = pypdf.PdfReader(str(tmp_main))
    found = {}
    for name, dest in r.named_destinations.items():
        m = re.fullmatch(r"/?s(\d+)", str(name))
        if m:
            found[m.group(1)] = r.get_destination_page_number(dest) + 1   # same numbering as the footer
    return found

pages = render({})
check = render(pages)
assert check == pages, ("page numbers moved", pages, check)
w = pypdf.PdfWriter()
w.append(str(tmp_cover), pages=(0, 1))
w.append(str(tmp_main))
w.add_metadata({"/Title": "Seven Grill Sports Bar: Website Owner's Guide"})
with open(out_pdf, "wb") as f:
    w.write(f)
for t in (out_html, out_cover, tmp_cover, tmp_main):
    t.unlink()
print("wrote", out_pdf.relative_to(ROOT))
