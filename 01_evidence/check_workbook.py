"""Recalculate the workbook with an independent engine and compare with Python. Exit 1 on any failure."""
import sys
import formulas
import build_workbook as b, data as d
REQ = b.build(); m = d.metrics(); bad = 0; n = 0
def ck(ok, msg):
    global bad, n
    n += 1
    if not ok: bad += 1; print("FAIL", msg)
sol = formulas.ExcelModel().loads(str(b.OUT)).finish().calculate()
V = {k.upper(): v for k, v in sol.items()}
def cell(s, r):
    v = V[f"'[{b.OUT.name}]{s}'!{r}".upper()].value.item(0); return v if isinstance(v, str) else float(v)
def eq(s, r, x, t=1e-4): ck(abs(cell(s, r) - x) < t, f"{s}!{r} {cell(s,r)} != {x}")
src = {s[0] for s in d.SOURCES}
ck(len(src) == len(d.SOURCES) and len(d.F) == len(d.FACTS), "ids unique")
for f in d.FACTS: ck(f[7] in src, f"source {f}")
used = {f[7] for f in d.FACTS} | {x.strip() for p in d.PESTLE for x in p[4].split(",")} | {"S13","S14","S19","S20","S21"}
ck(src <= used, f"unused sources {src-used}")
for i, k in enumerate("ebitda_growth impair_total impair_vs_rights us_share off_ce on_ce off_ebitda adj_ebit roce_ex_auc roce_gross bp_share rwe_own_per_gw ebitda_ltm ffo_conv on_yield prog_remaining".split(), 2): eq("Derived_Metrics", f"C{i}", m[k])
for i, (nm, _) in enumerate(d.CASES, 4): eq("Model_Project", f"K{i}", m["irr"][nm], 1e-4)
for i, k in enumerate(("low", "mid", "high")): eq("Model_Project", f"B{REQ+i}", m["strike_"+k], .05)
for r, k in ((15, "gA"), (16, "gB"), (17, "gC")):
    for j, x in enumerate(m[k]): eq("Model_Growth", f"{'BCDEFGH'[j]}{r}", x)
for c, k in (("B", "fund"), ("C", "fund_low")):
    for r, q in ((10, "debt27"), (11, "ffo27"), (12, "ratio"), (13, "head"), (16, "ret"), (17, "total"), (19, "gw100"), (20, "gw50"), (21, "gw25")): eq("Model_Funding", f"{c}{r}", m[k][q])
sc = d.scores(d.WSETS["Base"])
for i, o in enumerate(d.OPTIONS, 2): eq("Options_Matrix", f"J{i}", sc[o[0]])
eq("Options_Criteria", "B9", 100)
for i, (nm, w) in enumerate(d.WSETS.items(), 2):
    s = d.scores(w); ck(cell("Options_Sensitivity", f"N{i}") == max(s, key=s.get), f"winner {nm}")
    for j, o in enumerate(d.OPTIONS): eq("Options_Sensitivity", f"{'IJKLM'[j]}{i}", s[o[0]])
for i, r in enumerate(d.RISKS, 2): eq("Risk_Register", f"E{i}", r[2]*r[3])
ck(abs(d.F["F09"]*100-7.4) < 1e-9 and round(d.F["F16"]/d.F["F17"], 3) == d.F["F14"], "FFO ratio equals Ørsted's reported 37.3%")
ck(round(m["ebitda_growth"], 2) == .19, "growth equals Ørsted's reported 19%")
ck(abs(m["desnz_check"]-.089) < .003, "model reproduces DESNZ hurdle at DESNZ LCOE")
ck(round(1076/4575, 3) == d.F["F76"] and round(332.1/1103.4, 3) == d.F["F80"], "peer shares")
import openpyxl
for ws in openpyxl.load_workbook(b.OUT):
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None: 
                if c.font.name != "Arial": ck(False, f"font {ws.title}!{c.coordinate}")
print(f"{n-bad}/{n} checks passed"); sys.exit(bool(bad))
