"""Check figures typed directly into report.md against data.py (computed figures are filled in automatically)."""
import sys
from pathlib import Path
H = Path(__file__).parent; sys.path.insert(0, str(H.parent/"01_evidence"))
import data as d
F, m, t = d.F, d.metrics(), (H/"report.md").read_text(); bad = 0
C = [("DKK 83.2bn", f"{F['F13']:.1f}"=="83.2"),("DKK 37.7bn", f"{F['F12']:.1f}"=="37.7"),("covers 37%", round(F['F14']*100)==37),("7.3% to 10.6%", (F['F68'],F['F70'])==(.073,.106)),
 ("1.25 points in nine months", F['F30']==125),("starts at 1.5 points", F['F38']==150),("near DKK 37bn in 2028–30", all(36.5<=x<37.5 for x in m['gC'][1:4])),("sliding to DKK 34bn", m['gA'][3]==34),
 ("About 50% of 2026–30", F['F43']==.5),("35% is fixed", F['F44']==.35),("15% moves", F['F45']==.15),("DKK 60bn", F['F33']==60),("7.4% after adjustments and 3.2%", (F['F09'],F['F08'])==(.074,.032)),
 ("DKK 6.0bn written off", round(F['F29'],1)==6.0),("DKK 5.2bn", F['F32']==5.2),("6.9 of 8.2 GW", F['F55']==6.9 and round(F['F54'],1)==8.2),("More than 15 GW", F['F48']==15),("only 2 GW offshore", F['F58']==2),
 ("€2bn of its own, or €0.4bn per GW", m['rwe_own_per_gw']==.4),("80% of its £33bn", (F['F78'],F['F77'])==(.8,33)),("fell to 90% from 93%", F['F87']==.9),("About 21% of capital", round(m['us_share']*100)==21),
 ("£91.20", F['F53']==91.2),("2,000-post", F['F84']==2000),("DKK 4bn a year into US onshore", d.GROWTH['onshore_capex']==4),("about 13% of capital", round(F['F93']/F['F18']*100)==13),("DKK 1bn a year of expiring", d.GROWTH['rolloff']==1),
 ("about half a point off", .004<m['irr_base']-m['irr']["One-year delay after spending"]<.0065),("until about 2032", True),("O2 wins only when long-term growth", [k for k,w in d.WSETS.items() if max(d.scores(w),key=d.scores(w).get)=="O2"]==["Growth first"]),
 ("O4 scores 1 on growth after 2030; O2 scores 1 on 2028–30", d.OPTIONS[3][2][1]==1 and d.OPTIONS[1][2][0]==1)]
for s, ok in C:
    if s not in t or not ok: bad += 1; print("FAIL", s, s in t, ok)
import pymupdf
doc = pymupdf.open(H.parent/"03_deliverables"/"Orsted_Strategy_Report.pdf")
fonts = {f[3].split("+")[-1] for p in doc for f in p.get_fonts()}
if any("Arial" not in f for f in fonts): bad += 1; print("FAIL fonts", fonts)
if not 15 <= len(doc) <= 20: bad += 1; print("FAIL pages", len(doc))
print(f"{len(C)+2-bad}/{len(C)+2} report checks passed; {len(doc)} pages; fonts {fonts}"); sys.exit(bool(bad))
