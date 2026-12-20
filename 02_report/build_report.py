"""Fill report.md from data.py, then write 03_deliverables HTML and PDF. Run: python build_report.py"""
import html, re, subprocess, sys
from pathlib import Path
import markdown
HERE = Path(__file__).parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "01_evidence"))
import data as d
OUT = ROOT / "03_deliverables"; CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NAME = "Orsted_Strategy_Report"
m = d.metrics(); sc = d.scores(d.WSETS["Base"]); mc = d.montecarlo()
p1, p0 = (lambda x: f"{x:.1%}"), (lambda x: f"{x:.0%}")
row = lambda *c: "| " + " | ".join(str(x) for x in c) + " |"
wins = [max(d.scores(w), key=d.scores(w).get) for w in d.WSETS.values()]
words = {4:"four",5:"five",3:"three"}
irrs = m["irr"]
def scale(col): return row("**" + col + "**", *[f"**{x}**" for x in (f"{sum(d.PEER_SCORES[p])/5:.1f}" for p in d.PEERS)])
opt_rows = [row(f"{c[0]} ({c[1]}%)", *[o[2][k] for o in d.OPTIONS]) for k, c in enumerate(d.CRITERIA)] + [row("**Weighted score**", *[f"**{sc[o[0]]:.2f}**" for o in d.OPTIONS])]
KP = ["K1","K2","K3","K4","K6","K7","K9"]
V = dict(irr_base=p1(m["irr_base"]), sc_O4=f"{sc['O4']:.2f}", sc_O2=f"{sc['O2']:.2f}", off_ce=p0(m["off_ce"]), on_ce=p0(m["on_ce"]), off_ebitda=p0(m["off_ebitda"]),
  impair_total=f"{m['impair_total']:.0f}", impair_vs_rights=p0(m["impair_vs_rights"]), roce_ex_auc=p1(m["roce_ex_auc"]), roce_gross=p1(m["roce_gross"]),
  strike_low=f"{m['strike_low']:.0f}", strike_high=f"{m['strike_high']:.0f}", irr_nominal=p1(irrs["Same price, not inflation-indexed (2% inflation)"]), irr_stress=p1(irrs[[c[0] for c in d.CASES if c[0].startswith("Stress")][0]]),
  gw100=f"{m['fund']['gw100']:.1f}", gw50=f"{m['fund']['gw50']:.1f}", gw100_low=f"{m['fund_low']['gw100']:.1f}", wins_O4=words[wins.count("O4")], mc_O4=p0(mc["O4"]),
  table_chain="\n".join(row(f"**{c[0]}**", c[2], c[3]) for c in d.CHAIN),
  table_swot="\n".join(row(*r) for r in zip(*d.SWOT.values())),
  table_peers="\n".join(row(f"**{r[0]}**", *r[1:]) for r in d.PEER_FACTS),
  table_scores="\n".join([row(t, *[d.PEER_SCORES[p][k] for p in d.PEERS]) for k, t in enumerate(d.PEER_DIM)] + [scale("Average")]),
  table_markets="\n".join(row(x[0], x[6], x[7]) for x in d.MARKETS), table_options="\n".join(opt_rows),
  table_gates="\n".join(row(f"**{g[0]}**", g[1]) for g in d.GATES), table_miles="\n".join(row(a, b) for a, b in d.MILESTONES),
  table_kpis="\n".join(row(k[1], k[3], k[4]) for k in d.KPIS if k[0] in KP),
  table_risks="\n".join(row(r[1], r[2]*r[3], r[5]) for r in sorted(d.RISKS, key=lambda r: -r[2]*r[3])[:6]),
  sources="\n".join(f"{i}. [{s[1]}]({s[5]}), {s[2]}, {s[4]}" for i, s in enumerate(d.SOURCES, 1)))
md = re.sub(r"\{\{(\w+)\}\}", lambda x: V[x.group(1)], (HERE / "report.md").read_text())
n = 0
def fig(x):
    global n; n += 1
    svg = re.sub(r"^.*?(<svg)", r"\1", (HERE / "charts" / f"{x.group(1)}.svg").read_text(), flags=re.S)
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    for i in set(re.findall(r'id="([^"]+)"', svg)): svg = svg.replace(f'id="{i}"', f'id="c{n}{i}"').replace(f'#{i}"', f'#c{n}{i}"').replace(f"#{i})", f"#c{n}{i})")
    cap = re.sub(r"\[([FXARS])\]", r"@\1@", x.group(2))
    svg = svg.replace("<svg ", f'<svg role="img" aria-label="{html.escape(re.sub(r" ?\[[FXARS]\]", "", x.group(2)))}" ', 1)
    FIGS[f"FIGURE{n}X"] = f'<figure class="chart">{svg}<figcaption><b>Figure {n}.</b> {html.escape(cap)}</figcaption></figure>'
    return f"\n\nFIGURE{n}X\n\n"
FIGS = {}
md = re.sub(r"@@FIG(\w+)\|(.*?)@@", fig, md)
body = markdown.markdown(md, extensions=["tables", "sane_lists", "md_in_html"])
for k, v in FIGS.items(): body = body.replace(f"<p>{k}</p>", v)
body = re.sub(r"@([FXARS])@", r"[\1]", body)
body = re.sub(r"\[([FXARS])\]", r'<span class="tag">\1</span>', body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>").replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
for h in ("Executive summary", "1. Situation", "Limitations and sources"): body = body.replace(f"<h2>{h}", f'<h2 class="newpage">{h}')
assert "{{" not in body and "FIGURE" not in body
toc = "".join(f"<li>{t}</li>" for t in re.findall(r"<h2[^>]*>(.*?)</h2>", body))
T = "Ørsted: Energy Transition and Corporate Strategy"
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{T}</title><style>{(HERE/'report.css').read_text()}</style></head><body>
<section class="cover"><h1>{T}</h1><p class="sub">Strengthening Competitive Position in the Global Renewable Energy Market</p><div class="meta"><div><span>Prepared by</span>Dinesh Navaneethan</div></div></section>
<section class="toc"><h2 class="nonum">Contents</h2><ol>{toc}</ol></section>
<main><h2 class="nonum">About this report</h2>
<p>This is an independent portfolio project built from public information. It was not commissioned by Ørsted and has no connection to the company. <strong>Nothing here implies that Ørsted has adopted any of these recommendations.</strong> It is not investment advice.</p>
<p>Every claim carries a label: <span class="tag">F</span> company fact, <span class="tag">X</span> independent evidence, <span class="tag">A</span> my analysis, <span class="tag">R</span> my recommendation, <span class="tag">S</span> an illustrative scenario, which is not a forecast. DKK 7.5 is about €1. The evidence workbook lists every source and calculation.</p>
{body}</main></body></html>"""
(OUT / f"{NAME}.html").write_text(page)
pdf = OUT / f"{NAME}.pdf"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", (OUT / f"{NAME}.html").as_uri()], check=True, capture_output=True, timeout=180)
import pymupdf
print(pdf.name, len(pymupdf.open(pdf)), "pages")
