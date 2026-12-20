"""Build Orsted_Strategy_Evidence.xlsx. Inputs blue, calculations live formulas. Run check_workbook.py after."""
import re, zipfile
from copy import copy
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
import data as d

OUT = Path(__file__).with_name("Orsted_Strategy_Evidence.xlsx")
HF, HT = PatternFill("solid", fgColor="1F2937"), Font(name="Arial", bold=True, color="FFFFFF", size=13)
BODY, BLUE, BOLD = Font(name="Arial", size=13), Font(name="Arial", size=13, color="0000FF"), Font(name="Arial", size=13, bold=True)
WRAP = Alignment(wrap_text=True, vertical="top")
THIN = Border(bottom=Side(style="thin", color="E5E7EB"))
PCT, N1, N2 = "0.0%", "#,##0.0", "0.00"


def head(ws, row, vals):
    for j, v in enumerate(vals, 1):
        c = ws.cell(row, j, v); c.fill, c.font, c.alignment = HF, HT, WRAP


def table(ws, hdr, rows, widths, start=1):
    head(ws, start, hdr)
    for i, r in enumerate(rows, start + 1):
        for j, v in enumerate(r, 1):
            c = ws.cell(i, j, v); c.font, c.alignment, c.border = BODY, WRAP, THIN
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[L(j)].width = w
    ws.freeze_panes = ws.cell(start + 1, 1)


def put(ws, ref, v, font=BODY, fmt=None):
    c = ws[ref]; c.value, c.font, c.alignment = v, font, WRAP
    if fmt: c.number_format = fmt


FROW = {r[0]: i for i, r in enumerate(d.FACTS, 2)}
def f(fid): return f"Fact_Register!$E${FROW[fid]}"


def build():
    wb = Workbook()
    ws = wb.active; ws.title = "README"
    lines = ["Ørsted: Energy Transition and Corporate Strategy", "Evidence and model workbook. Prepared by Dinesh Navaneethan.",
      "Independent portfolio work from public information to " + d.CUTOFF + ". Not commissioned by or affiliated with Ørsted. Nothing here implies Ørsted has adopted any recommendation. Not investment advice.",
      "Labels: F company fact, X independent evidence, A analysis, R recommendation, S illustrative scenario.",
      "Blue cells are inputs you can change. Black calculations are live formulas.",
      "Model_* sheets are illustrative [S]. Model_Project is a generic wind farm using UK government cost assumptions; it does not represent any Ørsted project.",
      "Scores in Peer_Scores, Market_Grid and Options_Matrix are the author's judgements [A], with reasons shown."]
    for i, t in enumerate(lines, 1):
        put(ws, f"A{i}", t)
    ws["A1"].font = Font(name="Arial", size=28, bold=True); ws.column_dimensions["A"].width = 120

    table(wb.create_sheet("Source_Log"), ["ID","Source","Publisher","Type","Date","Link"], d.SOURCES, [8,55,26,16,22,90])
    ws = wb.create_sheet("Fact_Register")
    table(ws, ["ID","Topic","Fact","Period","Value","Unit","Label","Source","Status","Note"], d.FACTS, [8,24,62,22,14,14,9,10,24,50])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 5).font = BLUE
        if ws.cell(r, 6).value == "%": ws.cell(r, 5).number_format = PCT

    ws = wb.create_sheet("Derived_Metrics")
    D = [
     ("ebitda_growth","EBITDA growth, 9M 2026",f"={f('F01')}/{f('F02')}-1",PCT),
     ("impair_total","Impairments 2023 to 9M 2026, DKKbn",f"={f('F26')}+{f('F27')}+{f('F28')}+{f('F29')}",N1),
     ("impair_vs_rights","Impairments as share of 2025 rights issue",f"=C3/{f('F33')}",PCT),
     ("us_share","US offshore recoverable amount as share of capital employed (measures not identical)",f"={f('F31')}/{f('F18')}",PCT),
     ("off_ce","Offshore share of segment capital employed",f"={f('F20')}/({f('F20')}+{f('F21')}+{f('F22')})",PCT),
     ("on_ce","Onshore share of segment capital employed",f"={f('F21')}/({f('F20')}+{f('F21')}+{f('F22')})",PCT),
     ("off_ebitda","Offshore share of segment EBITDA, 9M 2026",f"={f('F23')}/({f('F23')}+{f('F24')}+{f('F25')})",PCT),
     ("adj_ebit","Adjusted EBIT implied by adjusted ROCE, DKKbn",f"={f('F09')}*({f('F18')}+{f('F19')})/2",N1),
     ("roce_ex_auc","Adjusted ROCE leaving out assets under construction (upper bound)",f"=C9/(({f('F18')}+{f('F19')})/2-{f('F46')})",PCT),
     ("roce_gross","Adjusted ROCE adding back written-off capital",f"=C9/(({f('F18')}+{f('F19')})/2+{f('F47')}+{f('F29')})",PCT),
     ("bp_share","US rate rise as share of the minimum target spread",f"={f('F30')}/{f('F38')}",PCT),
     ("rwe_own_per_gw","RWE own net money per new offshore GW, €bn",f"={f('F72')}/{f('F73')}",N2),
     ("ebitda_ltm","EBITDA reported, last 12 months, DKKbn",f"={f('F49')}+{f('F50')}-{f('F51')}",N1),
     ("ffo_conv","FFO as share of EBITDA, last 12 months",f"={f('F16')}/C14",PCT),
     ("on_yield","Onshore EBITDA (annualised 9M) / capital employed, incl. tax credits",f"={f('F24')}/{f('F21')}*4/3",PCT),
     ("prog_remaining","Investment left in 2025-27 programme, DKKbn",f"={f('F34')}-{f('F35')}-{f('F36')}",N1),
    ]
    table(ws, ["Key","Metric","Value"], [x[:3] for x in D], [20,80,16])
    for i, x in enumerate(D, 2): ws.cell(i, 3).number_format = x[3]
    DR = {x[0]: f"Derived_Metrics!$C${i}" for i, x in enumerate(D, 2)}

    table(wb.create_sheet("PESTLE"), ["Factor","What is happening","What it means for Ørsted","Importance","Sources"], d.PESTLE, [18,60,50,14,14])
    table(wb.create_sheet("Five_Forces"), ["Force","Strength","Score 1-5 [A]","Evidence"], d.FORCES, [20,18,14,80])
    table(wb.create_sheet("Value_Chain"), ["Stage","Activity","Ørsted's position [A]","Where value is won or lost"], d.CHAIN, [14,34,46,56])
    ws = wb.create_sheet("SWOT"); table(ws, list(d.SWOT), list(zip(*d.SWOT.values())), [44]*4)
    table(wb.create_sheet("Peer_Facts"), ["Topic"]+d.PEERS, d.PEER_FACTS, [24]+[44]*4)
    ws = wb.create_sheet("Peer_Scores")
    table(ws, ["Company"]+d.PEER_DIM+["Average","Reason"], [[p]+d.PEER_SCORES[p]+[f"=AVERAGE(B{i}:F{i})", d.PEER_WHY[p]] for i, p in enumerate(d.PEERS, 2)], [18]+[16]*6+[80])
    for r in range(2, 6):
        for c in range(2, 7): ws.cell(r, c).font = BLUE
        ws.cell(r, 7).number_format = N2
    ws = wb.create_sheet("Market_Grid")
    table(ws, ["Market","Revenue protection","Volume visibility","Low policy and cost risk","Attractiveness","Our position","Pipeline now","Ability to win","Stance [R]","Why","Confidence"],
      [[m[0],m[1],m[2],m[3],f"=AVERAGE(B{i}:D{i})",m[4],m[5],f"=AVERAGE(F{i}:G{i})",m[6],m[7],m[8]] for i, m in enumerate(d.MARKETS, 2)], [16]+[15]*7+[22,64,14])
    for r in range(2, 2+len(d.MARKETS)):
        for c in (2,3,4,6,7): ws.cell(r, c).font = BLUE
        ws.cell(r,5).number_format = ws.cell(r,8).number_format = N1

    # ---- project model
    ws = wb.create_sheet("Model_Project")
    put(ws,"A1","[S] Illustrative return on a generic offshore wind farm, real 2024 prices, before tax and debt. Not an Ørsted project.",BOLD)
    keys = ["capex","predev","lf","opex","strike","tail","years","infl","delay"]
    head(ws, 3, ["Case","Construction £/kW","Pre-development £/kW","Load factor","Operating £/kW/yr","Contract price £/MWh","Later market price £/MWh","Contract years","Inflation not covered","Delay (years)","Return (IRR)","Change from base","Gap to low hurdle","Gap to medium hurdle"])
    for i, (n, o) in enumerate(d.CASES, 4):
        p = {**d.PROJ, **o}; put(ws, f"A{i}", n)
        for j, k in enumerate(keys, 2):
            c = ws.cell(i, j, p[k]); c.font = BLUE
            if k in ("lf","infl"): c.number_format = "0%"
        put(ws, f"K{i}", f"=IRR(Model_Cashflows!B{i}:AL{i},0.06)", BOLD, PCT)
        put(ws, f"L{i}", f"=K{i}-$K$4", BODY, "+0.0%;-0.0%;0.0%")
        put(ws, f"M{i}", f"=K{i}-{f('F68')}", BODY, "+0.0%;-0.0%"); put(ws, f"N{i}", f"=K{i}-{f('F69')}", BODY, "+0.0%;-0.0%")
    e = 4 + len(d.CASES) + 1
    notes = ["Costs, load factor, 30-year life and hurdle rates: UK government, Electricity Generation Costs 2025 (F62-F70).",
             "Contract price: UK AR7 clearing price (F53), 20 years, inflation-indexed. Later market price £60/MWh is the author's assumption.",
             "Cross-check: with a flat £103/MWh (the government's own levelised cost) the model returns about 9.1%, against the government's 8.9%.",
             "Real bids use private cost, wind and financing data. A winning bidder may have lower costs than these averages."]
    for i, t in enumerate(notes): put(ws, f"A{e+i}", t)
    put(ws, f"A{e+5}", "Contract price needed to meet each hurdle (£/MWh)", BOLD)
    # NPV is linear in strike: needed = base + (-NPV)/(PV of contract MWh)
    for k, (nm, fid) in enumerate((("Low hurdle","F68"),("Medium hurdle","F69"),("High hurdle","F70"))):
        r = e + 6 + k
        npv = f"(Model_Cashflows!$B$4+NPV({f(fid)},Model_Cashflows!$C$4:$AK$4))"
        pv = f"($D$4*8.766*(1-(1+{f(fid)})^-$H$4)/{f(fid)}/(1+{f(fid)})^5)"
        put(ws, f"A{r}", nm); put(ws, f"B{r}", f"=$F$4-{npv}/{pv}", BOLD, N1)
    for j, w in enumerate([58]+[18]*13, 1): ws.column_dimensions[L(j)].width = w
    ws.freeze_panes = "B4"
    REQ = e + 6

    wc = wb.create_sheet("Model_Cashflows")
    put(wc,"A1","[S] Cash flow per kW by year, £ real 2024. Years 1-3 pre-development, 4-6 construction, then 30 operating years (shifted by any delay).",BOLD)
    head(wc, 3, ["Case"]+[f"Y{t}" for t in range(1,38)])
    for i, (n, _) in enumerate(d.CASES, 4):
        M = f"Model_Project!"
        put(wc, f"A{i}", n)
        for t in range(1, 38):
            col = L(t+1)
            if t <= 3: v = f"=-{M}$C{i}/3"
            elif t <= 6: v = f"=-{M}$B{i}*{(0.35,0.30,0.35)[t-4]}"
            else:
                y = f"({t-6}-{M}$J{i})"
                v = (f"=IF(OR({y}<1,{y}>30),0,{M}$D{i}*8.766*IF({y}<={M}$H{i},{M}$F{i}/(1+{M}$I{i})^({y}+5+{M}$J{i}),{M}$G{i})-{M}$E{i})")
            put(wc, f"{col}{i}", v, BODY, "#,##0")
    wc.column_dimensions["A"].width = 52

    # ---- growth
    ws = wb.create_sheet("Model_Growth")
    g = d.GROWTH
    put(ws,"A1","[S] Illustrative EBITDA, DKKbn. Not a forecast and not company guidance, except the 2027 starting floor.",BOLD)
    inp = [("2027 starting point (company floor) [F]",f"={f('F07')}"),("Extra in 2028 as last projects run a full year [S]",g["uplift28"]),("Yearly loss as support expires [S]; analyst view DKK 10-15bn over the 2030s",g["rolloff"]),
      ("New offshore won in 2027, GW [S]",g["auction_gw"]),("Ørsted's share [S]",g["share"]),("EBITDA per GW, from Model_Project base",f"=(Model_Project!D4*8.766*Model_Project!F4-Model_Project!E4)/1000*{f('F52')}"),
      ("US onshore investment per year [S]",g["onshore_capex"]),("EBITDA per DKK invested onshore [A]",f"={DR['on_yield']}"),("Efficiency gain added per year, 2028-30 [S]",g["eff_py"])]
    for i,(a,b) in enumerate(inp,3):
        put(ws,f"A{i}",a); put(ws,f"B{i}",b,BLUE if not isinstance(b,str) else BODY,"0.00")
    head(ws,14,["Scenario"]+[str(y) for y in d.YEARS])
    for j,y in enumerate(d.YEARS):
        c=L(j+2); i=j
        put(ws,f"{c}15", "=$B$3" if j==0 else f"=$B$3+$B$4-$B$5*{j-1}",BODY,N1)
        w=[0,0,0,0,0,0.5,1][j]
        put(ws,f"{c}16",f"={c}15+$B$6*$B$7*$B$8*{w}",BODY,N1)
        put(ws,f"{c}17",f"={c}16+$B$9*$B$10*{min(j,5)}+$B$11*{min(j,3)}",BODY,N1)
    for r,t in ((15,"A. No new investment"),(16,"B. Auction wins only"),(17,"C. Operate, bridge and build")): put(ws,f"A{r}",t,BOLD)
    put(ws,"A19","Auction wins in 2027 are assumed to earn from mid-2032. US onshore yields include tax credits that will fall away, so C is the upper end.")
    ws.column_dimensions["A"].width=70
    for j in range(2,9): ws.column_dimensions[L(j)].width=14

    # ---- funding
    ws = wb.create_sheet("Model_Funding")
    put(ws,"A1","[S] How much offshore wind Ørsted could fund in 2028-30 and keep FFO / adjusted net debt at 30%. Ørsted says it does not plan this way.",BOLD)
    head(ws,3,["DKKbn","Base","FFO 15% lower"])
    rows=[("FFO multiplier [S]",1.0,0.85),
     ("Adjusted net debt, Sep 2026 [F]",f"={f('F17')}",f"={f('F17')}"),
     ("Less: Greater Changhua 2 sale closing [F]",f"=-{f('F37')}",f"=-{f('F37')}"),
     ("Plus: investment left to end 2027 [A]",f"={DR['prog_remaining']}",f"={DR['prog_remaining']}"),
     ("Less: FFO over five quarters [A]",f"=-{f('F16')}*B4*1.25",f"=-{f('F16')}*C4*1.25"),
     ("Plus: dividends and hybrid coupons to end 2027 [S]",d.FUND["payouts_to27"],d.FUND["payouts_to27"]),
     ("Adjusted net debt, end 2027","=SUM(B5:B9)","=SUM(C5:C9)"),
     ("FFO 2027 (EBITDA floor x FFO share) [S]",f"={f('F07')}*{DR['ffo_conv']}*B4",f"={f('F07')}*{DR['ffo_conv']}*C4"),
     ("Ratio, end 2027","=B11/B10","=C11/C10"),
     ("Headroom to 30%","=B11/0.3-B10","=C11/0.3-C10"),
     ("Dividends and coupons per year, 2028-30 [S]",d.FUND["payout_py"],d.FUND["payout_py"]),
     ("Onshore and upkeep spending per year [S]",d.FUND["other_capex_py"],d.FUND["other_capex_py"]),
     ("Cash left over, 2028-30 (from growth scenario A)",f"=SUM(Model_Growth!C15:E15)*{DR['ffo_conv']}*B4-3*(B14+B15)",f"=SUM(Model_Growth!C15:E15)*{DR['ffo_conv']}*C4-3*(C14+C15)"),
     ("Money for new offshore wind","=B13+B16","=C13+C16"),
     ("Cost per GW, from Model_Project base",f"=(Model_Project!B4+Model_Project!C4)/1000*{f('F52')}",f"=(Model_Project!B4+Model_Project!C4)/1000*{f('F52')}"),
     ("GW it can build at 100% ownership","=B17/B18","=C17/C18"),("GW at 50%","=B19/0.5","=C19/0.5"),("GW at 25%","=B19/0.25","=C19/0.25")]
    for i,r in enumerate(rows,4):
        for j,v in enumerate(r):
            put(ws,f"{L(j+1)}{i}",v,BLUE if j and not isinstance(v,str) else BODY, PCT if i==12 else N1 if j and i>4 else None)
    put(ws,"A27","Left out: repayment of construction costs by Hornsea 3 partners and US tax-credit cash (both would raise capacity); cost overruns, higher rates and new Baltica 3 spending (would lower it). FFO from new projects does not arrive until they run.")
    ws.column_dimensions["A"].width=70; ws.column_dimensions["B"].width=ws.column_dimensions["C"].width=18

    # ---- options
    ws = wb.create_sheet("Options_Criteria")
    table(ws,["Criterion","Weight [A]","Question it answers"],list(d.CRITERIA),[36,14,70])
    for r in range(2,9): ws.cell(r,2).font=BLUE
    put(ws,"A9","Total",BOLD); put(ws,"B9","=SUM(B2:B8)",BOLD)
    ws = wb.create_sheet("Options_Matrix")
    table(ws,["ID","Option"]+[c[0] for c in d.CRITERIA]+["Weighted score","Rank"],
      [[o[0],o[1]]+o[2]+[f"=SUMPRODUCT(C{i}:I{i},TRANSPOSE(Options_Criteria!$B$2:$B$8))/Options_Criteria!$B$9",f"=RANK(J{i},$J$2:$J$6)"] for i,o in enumerate(d.OPTIONS,2)],[8,36]+[18]*9)
    for i in range(2,8):   # plain arithmetic, works in every spreadsheet program
        ws.cell(i,10,"=("+"+".join(f"{L(3+k)}{i}*Options_Criteria!$B${2+k}" for k in range(7))+")/Options_Criteria!$B$9").number_format=N2
        for c in range(3,10): ws.cell(i,c).font=BLUE
        ws.cell(i,10).font=BOLD
    put(ws,"A7","—"); put(ws,"B7","Cross-check: O4 with O2 as its growth arm (not ranked)")
    for k,v in enumerate(d.COMBO): put(ws,f"{L(3+k)}7",v,BLUE)
    put(ws,"A9","Why each score was given",BOLD)
    head(ws,10,["ID","Option"]+[c[0] for c in d.CRITERIA])
    for i,o in enumerate(d.OPTIONS,11):
        for j,v in enumerate([o[0],o[1]]+o[3],1): put(ws,f"{L(j)}{i}",v)
    ws = wb.create_sheet("Options_Sensitivity")
    mc=d.montecarlo()
    head(ws,1,["Weight set"]+[c[0] for c in d.CRITERIA]+[o[0] for o in d.OPTIONS]+["Winner"])
    for i,(n,w) in enumerate(d.WSETS.items(),2):
        put(ws,f"A{i}",n)
        for k,v in enumerate(w): put(ws,f"{L(2+k)}{i}",v,BLUE)
        for j in range(5):
            put(ws,f"{L(9+j)}{i}","=("+"+".join(f"Options_Matrix!{L(3+k)}${2+j}*{L(2+k)}{i}" for k in range(7))+f")/SUM(B{i}:H{i})",BODY,N2)
        put(ws,f"N{i}",f"=INDEX($I$1:$M$1,MATCH(MAX(I{i}:M{i}),I{i}:M{i},0))",BOLD)
    put(ws,"A10","10,000 random weight sets: share ranked first (computed in Python, seed 7)",BOLD)
    for j,o in enumerate(d.OPTIONS): put(ws,f"{L(9+j)}10",mc[o[0]],BOLD,"0%")
    ws.column_dimensions["A"].width=40
    for j in range(2,15): ws.column_dimensions[L(j)].width=15

    table(wb.create_sheet("Bid_Gates"),["Gate","Rule [R]"],d.GATES,[18,100])
    ws = wb.create_sheet("Roadmap")
    table(ws,["ID","Stage","Initiative","Option"]+d.PERIODS,[[r[0],r[1],r[2],r[5]]+[None]*10 for r in d.ROADMAP],[8,12,56,10]+[9]*10)
    col={"Finish":"1F2937","Operate":"B45309","Bridge":"F59E0B","Select":"A8A29E","Build":"FFC900","Return":"78716C"}
    for i,r in enumerate(d.ROADMAP,2):
        for p in range(r[3],r[4]+1): ws.cell(i,5+p).fill=PatternFill("solid",fgColor=col[r[1]])
    for i,m in enumerate(d.MILESTONES,13): put(ws,f"B{i}",m[0],BOLD); put(ws,f"C{i}",m[1])
    put(ws,"B12","Milestones",BOLD)
    table(wb.create_sheet("KPI_Framework"),["ID","KPI","Definition","Baseline","Target [S] unless stated","Owner","How often"],d.KPIS,[8,32,52,36,46,24,16])
    ws=wb.create_sheet("Risk_Register")
    table(ws,["ID","Risk","Likelihood 1-5 [A]","Impact 1-5 [A]","Score","Warning sign","Response","Owner"],[[r[0],r[1],r[2],r[3],f"=C{i}*D{i}",r[4],r[5],r[6]] for i,r in enumerate(d.RISKS,2)],[8,50,16,16,12,42,48,22])

    wb.calculation.fullCalcOnLoad=True
    normal=wb._named_styles["Normal"].font; normal.name,normal.scheme,normal.family="Arial",None,None
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None and c.font.name!="Arial":
                    ft=copy(c.font); ft.name="Arial"; c.font=ft
        ws.sheet_view.showGridLines=False
        ws.page_setup.orientation="landscape"; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
    wb.save(OUT)
    with zipfile.ZipFile(OUT) as z: parts={n:z.read(n) for n in z.namelist()}
    for n in ("xl/styles.xml","xl/theme/theme1.xml"):
        if n in parts: parts[n]=re.sub(r'(?<=")(Calibri|Cambria|Times New Roman)(?: Light)?(?=")',"Arial",parts[n].decode()).encode()
    with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED) as z:
        for n,b in parts.items(): z.writestr(n,b)
    return REQ


if __name__ == "__main__":
    print(OUT.name, build())
