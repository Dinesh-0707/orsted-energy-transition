"""All evidence, judgements and scenario inputs for the Ørsted case. One source of truth:
the workbook, charts, report and deck all read from here.
Labels: F company fact, X independent evidence, A analysis, R recommendation, S illustrative scenario."""

P, SEC = "Verified – primary", "Secondary"
CUTOFF = "10 December 2026"

# id, title, publisher, type, date, url
SOURCES = [
 ("S01","Interim report, first nine months 2026","Ørsted","Company","2026-11-05","https://via.ritzau.dk/ir-files/13560592/15270849/33575/Interim%20financial%20report%20Q3%202026%20Final.pdf"),
 ("S02","Q3 2026 earnings call transcript","Ørsted","Company","2026-11-05","https://cdn.orsted.com/-/media/q32026/q3-2026---earnings-call-transcript.pdf?rev=5d2a4909a1bd41d2a87ea938bb950b1e&hash=64D487D1DB9EA86E4C4198465527648F"),
 ("S03","Q2 2026 investor presentation","Ørsted","Company","2026-08-13","https://via.ritzau.dk/ir-files/13560592/15087992/25461/Q2%202026%20-%20Orsted%20-%20IR%20presentation.pdf"),
 ("S04","Annual report 2025","Ørsted","Company","2026-02-06","https://cdn.orsted.com/-/media/annual-2025/annual-report-2025.pdf"),
 ("S05","Nine-month 2026 results presentation","RWE","Competitor","2026-11-11","https://www.rwe.com/-/media/RWE/documents/05-investor-relations/finanzkalendar-und-veroeffentlichungen/2026-Q3/rwe-presentation-q1-q3-2026.pdf"),
 ("S06","Interim statement, first three quarters 2026","RWE","Competitor","2026-11-11","https://www.rwe.com/-/media/RWE/documents/05-investor-relations/finanzkalendar-und-veroeffentlichungen/2026-Q3/rwe-interim-statement-q1-q3-2026.pdf"),
 ("S07","Full-year 2025 results and plan to 2031","RWE","Competitor","2026-03-12","https://www.rwe.com/en/press/rwe-ag/2026-03-12-rwe-delivers-strong-financial-performance/"),
 ("S08","Interim results, six months to 30 September 2026","SSE","Competitor","2026-11-18","https://www.sse.com/media/jufdibx4/hy26-27-interim-results-statement.pdf"),
 ("S09","Iberdrola 9M 2026 slides: networks drive growth (press summary)","Investing.com","Press","2026-10-21","https://uk.investing.com/news/stock-market-news/iberdrola-9m-2026-slides-networks-drive-growth-guidance-raised-93CH-4921797"),
 ("S10","Contracts for Difference Allocation Round 7 results","UK DESNZ","Government","2026-01-14","https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-7-results/contracts-for-difference-allocation-round-7-results-accessible-webpage"),
 ("S11","Electricity generation costs 2025, Annex A","UK DESNZ","Government","2026-01-14 (updated)","https://www.gov.uk/government/publications/electricity-generation-costs-2025"),
 ("S12","Vattenfall Vindkraft to build offshore wind farms","Danish climate ministry","Government","2026-08-04","https://www.en.kefm.dk/news/news-archive/2026/aug/vattenfall-vindkraft-as-to-build-off-shore-wind-farms-in-the-north-sea-and-kattegat"),
 ("S13","Danish tender shows CfDs deliver","WindEurope","Industry","2026-08-05","https://windeurope.org/news/successful-danish-offshore-wind-tender-proves-that-cfds-deliver-competitive-bids/"),
 ("S14","Denmark awards first contracts after failed round","Renewable Energy Industry","Press","2026-08","https://www.renewable-energy-industry.com/countries/article-7600-denmark-awards-first-offshore-wind-contracts-after-failed-tender-round-vattenfall-wins-both-projects"),
 ("S15","Shanks plans for AR9 'pause'","Energy Voice","Press","2026-11-04","https://www.energyvoice.com/renewables-energy-transition/606467/shanks-ar9-pause/"),
 ("S16","Germany's WindSeeG amendment explained","Baltic Wind","Press","2026-09-29","https://balticwind.eu/germanys-windseeg-amendment-explained-what-changes-for-offshore-auctions/"),
 ("S17","Wind energy in Europe: 2025 statistics and outlook","WindEurope","Industry","2026-02-26","https://windeurope.org/data/products/wind-energy-in-europe-2025-statistics-and-the-outlook-for-2026-2030/"),
 ("S18","Renewables 2026 (extracts seen in search results only)","IEA","Research","2026","https://www.iea.org/reports/renewables-2026/renewable-electricity"),
 ("S19","Ørsted cancels sales process for US onshore platform","New Project Media","Press","2026-10-14","https://newprojectmedia.com/ma-orsted-cancels-sales-process-for-us-onshore-platform/"),
 ("S20","Ørsted and CIP bid in Taiwan's latest auction","Riviera","Press","2026-10-02","https://www.rivieramm.com/news-content-hub/orsted-and-cip-confirmed-to-have-bid-in-taiwans-latest-offshore-wind-auction-90156"),
 ("S21","What UK's record offshore wind auction means","Carbon Brief","Research","2026-01-15","https://www.carbonbrief.org/qa-what-uks-record-auction-for-offshore-wind-means-for-bills-and-clean-power-by-2030"),
]

# id, topic, fact, period, value, unit, label, source, status, note
FACTS = [
 ("F01","Ørsted earnings","EBITDA excl. new partnerships and cancellation fees","9M 2026",20.240,"DKKbn","F","S01",P,"p.8"),
 ("F02","Ørsted earnings","EBITDA excl. new partnerships and cancellation fees","9M 2025",16.970,"DKKbn","F","S01",P,"p.8"),
 ("F03","Ørsted earnings","Profit for the period","9M 2026",2.580,"DKKbn","F","S01",P,"p.8"),
 ("F04","Ørsted earnings","Profit for the period","9M 2025",6.536,"DKKbn","F","S01",P,"p.8"),
 ("F05","Ørsted earnings","EBITDA excl. new partnerships and cancellation fees","FY 2025",25.065,"DKKbn","F","S03",P,"p.19"),
 ("F06","Ørsted guidance","EBITDA guidance (floor)","FY 2026",28,"DKKbn","F","S01",P,"'above DKK 28 billion'"),
 ("F07","Ørsted guidance","EBITDA target (floor)","FY 2027",32,"DKKbn","F","S03",P,"p.18"),
 ("F08","Ørsted returns","ROCE, reported, last 12 months","Sep 2026",0.032,"%","F","S01",P,"p.10"),
 ("F09","Ørsted returns","ROCE excl. impairments and cancellation fees, last 12 months","Sep 2026",0.074,"%","F","S01",P,"p.10"),
 ("F10","Ørsted guidance","Average ROCE target","2026-27",0.11,"%","F","S03",P,"'~11%'"),
 ("F11","Ørsted guidance","Average ROCE target (floor)","2028-30",0.13,"%","F","S03",P,"'>13%'"),
 ("F12","Ørsted balance sheet","Net interest-bearing debt","Sep 2026",37.742,"DKKbn","F","S01",P,"p.9"),
 ("F13","Ørsted balance sheet","Net interest-bearing debt","Sep 2025",83.154,"DKKbn","F","S01",P,"p.9"),
 ("F14","Ørsted balance sheet","FFO / adjusted net debt","Sep 2026",0.373,"%","F","S01",P,"target above 30%"),
 ("F15","Ørsted balance sheet","FFO / adjusted net debt","Sep 2025",0.139,"%","F","S01",P,""),
 ("F16","Ørsted balance sheet","Funds from operations, last 12 months","Sep 2026",19.041,"DKKbn","F","S01",P,"p.10"),
 ("F17","Ørsted balance sheet","Adjusted interest-bearing net debt","Sep 2026",51.109,"DKKbn","F","S01",P,"p.10"),
 ("F18","Ørsted balance sheet","Capital employed","Sep 2026",186.763,"DKKbn","F","S01",P,"p.26"),
 ("F19","Ørsted balance sheet","Capital employed","Sep 2025",176.766,"DKKbn","F","S01",P,"p.27"),
 ("F20","Ørsted balance sheet","Capital employed, Offshore","Sep 2026",149.263,"DKKbn","F","S01",P,"p.26"),
 ("F21","Ørsted balance sheet","Capital employed, Onshore","Sep 2026",29.196,"DKKbn","F","S01",P,"p.26"),
 ("F22","Ørsted balance sheet","Capital employed, Bioenergy & Other","Sep 2026",8.778,"DKKbn","F","S01",P,"p.26"),
 ("F23","Ørsted earnings","EBITDA, Offshore","9M 2026",15.658,"DKKbn","F","S01",P,"p.13"),
 ("F24","Ørsted earnings","EBITDA, Onshore","9M 2026",3.373,"DKKbn","F","S01",P,"p.14"),
 ("F25","Ørsted earnings","EBITDA, Bioenergy & Other","9M 2026",0.802,"DKKbn","F","S01",P,"p.15"),
 ("F26","Impairments","Impairment losses","FY 2023",26.775,"DKKbn","F","S04",P,"p.32"),
 ("F27","Impairments","Impairment losses","FY 2024",15.563,"DKKbn","F","S04",P,"p.32"),
 ("F28","Impairments","Impairment losses","FY 2025",3.633,"DKKbn","F","S04",P,"p.32"),
 ("F29","Impairments","Impairment losses (all US)","9M 2026",5.979,"DKKbn","F","S01",P,"p.8, note 4"),
 ("F30","Impairments","Rise in US discount rate (WACC), year to date","Sep 2026",125,"bp","F","S01",P,"'approximately 125 basis points'"),
 ("F31","Impairments","US offshore recoverable amount","Sep 2026",39.600,"DKKbn","F","S01",P,"note 4"),
 ("F32","Impairments","Sunrise Wind impairment if no 10% tax-credit bonus","Sep 2026",5.2,"DKKbn","F","S01",P,"note 4"),
 ("F33","Capital","Rights issue, gross proceeds","Oct 2025",60,"DKKbn","F","S04",P,"p.20"),
 ("F34","Capital","Gross investments, programme total","2025-27",145,"DKKbn","F","S03",P,"p.18"),
 ("F35","Capital","Gross investments","FY 2025",54.976,"DKKbn","F","S04",P,""),
 ("F36","Capital","Gross investments","9M 2026",28.527,"DKKbn","F","S01",P,""),
 ("F37","Capital","Net debt reduction when Greater Changhua 2 sale closes","~year-end 2026",25,"DKKbn","F","S02",P,"'approximately'"),
 ("F38","Capital","Target spread to WACC at bid or FID, low end","Policy",150,"bp","F","S03",P,"a range, not a hurdle rate"),
 ("F39","Capital","Target spread to WACC at bid or FID, high end","Policy",300,"bp","F","S03",P,""),
 ("F40","Ørsted assets","Installed offshore wind (gross)","Oct 2026",11.8,"GW","F","S01",P,"p.4"),
 ("F41","Ørsted assets","Offshore installed plus decided","Sep 2026",18.3,"GW","F","S01",P,"p.13"),
 ("F42","Ørsted assets","Awarded, no final investment decision","Jun 2026",2.155,"GW","F","S03",P,"Baltica 3, Baltica 2+, Tonn Nua"),
 ("F43","Ørsted revenue","Inflation-indexed share of 2026-30 revenue","2026-30",0.50,"%","F","S03",P,"p.27, after hedges"),
 ("F44","Ørsted revenue","Fixed nominal share of 2026-30 revenue","2026-30",0.35,"%","F","S03",P,"p.27"),
 ("F45","Ørsted revenue","Merchant share of 2026-30 revenue","2026-30",0.15,"%","F","S03",P,"p.27"),
 ("F46","Ørsted returns","Assets under construction","Dec 2025",77.352,"DKKbn","F","S04",P,"p.139"),
 ("F47","Impairments","Accumulated impairment on property, plant, equipment and intangibles","Dec 2025",23.460,"DKKbn","F","S04",P,"p.139"),
 ("F48","Market","Capacity coming to auction in core markets, next 12 months (floor)","Nov 2026",15,"GW","F","S02",P,"includes Taiwan"),
 ("F49","Ørsted earnings","EBITDA, reported","FY 2025",22.448,"DKKbn","F","S03",P,""),
 ("F50","Ørsted earnings","EBITDA, reported","9M 2026",20.228,"DKKbn","F","S01",P,""),
 ("F51","Ørsted earnings","EBITDA, reported","9M 2025",18.579,"DKKbn","F","S01",P,""),
 ("F52","Ørsted market","GBP/DKK average","9M 2026",8.7,"DKK","F","S01",P,"p.13"),
 ("F53","Market","AR7 offshore wind clearing price, England and Wales","2024 prices",91.20,"£/MWh","X","S10",P,"20-year, indexed"),
 ("F54","Market","AR7 offshore wind awarded","Jan 2026",8.245,"GW","X","S10",P,"fixed-bottom"),
 ("F55","Market","AR7 share won by RWE","Jan 2026",6.9,"GW","X","S07",P,"gross; RWE share 3.5 GW"),
 ("F56","Market","Danish tender, North Sea Mid, winning price","Aug 2026",67.6,"€/MWh","X","S12",P,"Vattenfall. WindEurope reports 67.42"),
 ("F57","Market","Danish tender, Hesselø, winning price","Aug 2026",72.7,"€/MWh","X","S12",P,"Vattenfall. WindEurope reports 72.50"),
 ("F58","Market","Europe offshore wind connected","2025",2.0,"GW","X","S17",P,""),
 ("F59","Market","Europe offshore wind fleet","End 2025",39,"GW","X","S17",P,""),
 ("F60","Market","Global offshore wind additions forecast","2026-31",117,"GW","X","S18",SEC,"IEA; extract only, report could not be opened"),
 ("F61","Generic cost","Offshore wind levelised cost, commissioning 2030","2024 prices",103,"£/MWh","X","S11",P,"30-year life, 8.9% hurdle"),
 ("F62","Generic cost","Construction cost, low","2024 prices",2100,"£/kW","X","S11",P,""),
 ("F63","Generic cost","Construction cost, medium","2024 prices",2500,"£/kW","X","S11",P,""),
 ("F64","Generic cost","Construction cost, high","2024 prices",3100,"£/kW","X","S11",P,""),
 ("F65","Generic cost","Pre-development cost, medium","2024 prices",170,"£/kW","X","S11",P,""),
 ("F66","Generic cost","Net load factor","2030",0.48,"%","X","S11",P,""),
 ("F67","Generic cost","Fixed operating cost, insurance and grid charges","2024 prices",141.6,"£/kW/yr","X","S11",P,"46.0 + 8.9 + 86.7"),
 ("F68","Generic cost","Hurdle rate, low (real, pre-tax)","2030",0.073,"%","X","S11",P,""),
 ("F69","Generic cost","Hurdle rate, medium","2030",0.089,"%","X","S11",P,""),
 ("F70","Generic cost","Hurdle rate, high","2030",0.106,"%","X","S11",P,""),
 ("F71","RWE","Net investment plan","2026-31",35,"€bn","F","S07",P,"March 2026 plan, before the Amprion grid purchase"),
 ("F72","RWE","Net own investment in offshore wind","2026-31",2,"€bn","F","S07",P,"for +5 GW net"),
 ("F73","RWE","Offshore wind growth, net","to 2031",5,"GW","F","S07",P,""),
 ("F74","RWE","Average project IRR target (floor)","2026-31",0.085,"%","F","S07",P,""),
 ("F75","RWE","Project debt raised for Vanguard (2.8 GW)","Nov 2026",13,"£bn","F","S05",P,"50% sold to KKR"),
 ("F76","RWE","Offshore wind share of adjusted EBITDA","9M 2026",0.235,"%","F","S05",P,"1,076 / 4,575"),
 ("F77","SSE","Investment plan","to 2029/30",33,"£bn","F","S08",P,""),
 ("F78","SSE","Share of plan in networks","to 2029/30",0.80,"%","F","S08",P,"about 80%"),
 ("F79","SSE","Index-linked share of EBITDA","2029/30",0.80,"%","F","S08",P,"company expectation"),
 ("F80","SSE","Renewables share of adjusted operating profit","H1 2026/27",0.301,"%","F","S08",P,"332.1 / 1,103.4"),
 ("F81","Iberdrola","Networks share of adjusted EBITDA","9M 2026",0.54,"%","F","S09",SEC,""),
 ("F82","Iberdrola","Networks share of investment","9M 2026",0.62,"%","F","S09",SEC,""),
 ("F83","Iberdrola","Investment","9M 2026",10.087,"€bn","F","S09",SEC,""),
 ("F84","Ørsted people","Announced reduction in positions by end 2027","Oct 2025",2000,"positions","F","S04",P,"approximately"),
 ("F85","Ørsted assets","US equipment safe-harboured for tax credits (floor)","Nov 2026",6,"GW","F","S02",P,""),
 ("F86","Ørsted assets","Offshore turbines with one supplier, construction programme","Jun 2026",6,"of 6 projects","F","S03",P,"Siemens Gamesa, p.34"),
 ("F87","Ørsted earnings","Offshore availability","9M 2026",0.90,"%","F","S01",P,"93% in 9M 2025; part of the fall is new-site ramp-up"),
 ("F88","Ørsted guidance","Analyst's estimate of support expiring in the 2030s, low end","Nov 2026",10,"DKKbn","X","S02",SEC,"analyst question on call, not confirmed by Ørsted"),
 ("F89","Ørsted guidance","Analyst's estimate of 2028 EBITDA ('a couple of billion shy of' 40)","Nov 2026",38,"DKKbn","X","S02",SEC,"analyst question on call"),
 ("F90","Ørsted balance sheet","Liquidity reserve (floor)","Sep 2026",105,"DKKbn","F","S02",P,""),
 ("F91","Ørsted guidance","Gross investments, full year, low end","FY 2026",45,"DKKbn","F","S01",P,"45-50, cut by 5 for payment timing"),
 ("F93","Impairments","Sunrise Wind recoverable amount","Sep 2026",24.585,"DKKbn","F","S01",P,"note 4"),
 ("F94","RWE","Net debt (10.9 at end 2025)","Sep 2026",17.027,"€bn","F","S06",P,"p.2"),
 ("F92","Impairments","Goodwill impairment, European onshore (part of F28)","FY 2025",1.6,"DKKbn","F","S04",P,"p.139"),
]
F = {r[0]: r[4] for r in FACTS}

# ------------------------------------------------------------------ scenario inputs [S]
PROJ = dict(capex=F["F63"], predev=F["F65"], lf=F["F66"], opex=F["F67"], strike=F["F53"], tail=60, years=20, infl=0.0, delay=0)
CASES = [  # name, overrides
 ("Base: AR7 price, official medium costs", {}),
 ("Construction cost low (£2,100/kW)", dict(capex=F["F62"])),
 ("Construction cost high (£3,100/kW)", dict(capex=F["F64"])),
 ("Output +3 points (51% load factor)", dict(lf=0.51)),
 ("Output −3 points (45%)", dict(lf=0.45)),
 ("Operating cost −20%", dict(opex=F["F67"] * 0.8)),
 ("One-year delay after spending", dict(delay=1)),
 ("15-year contract instead of 20", dict(years=15)),
 ("Same price, not inflation-indexed (2% inflation)", dict(infl=0.02)),
 ("Later market price £45/MWh", dict(tail=45)),
 ("Later market price £75/MWh", dict(tail=75)),
 ("Strike price +£10/MWh", dict(strike=F["F53"] + 10)),
 ("Stress: +15% cost, one-year delay, −3 points", dict(capex=F["F63"] * 1.15, delay=1, lf=0.45)),
 ("Strong developer: low cost, +3 points output", dict(capex=F["F62"], lf=0.51)),
]
FUND = dict(ffo_share=None, payouts_to27=4.0, payout_py=4.0, other_capex_py=8.0)
GROWTH = dict(uplift28=4.0, rolloff=1.0, auction_gw=3.0, share=0.5, onshore_capex=4.0, eff_py=0.5)
YEARS = [2027, 2028, 2029, 2030, 2031, 2032, 2033]


def project_cf(**k):
    p = {**PROJ, **k}
    cf = [-p["predev"] / 3] * 3 + [-p["capex"] * s for s in (0.35, 0.30, 0.35)] + [0] * p["delay"]
    for y in range(1, 31):
        price = p["strike"] / (1 + p["infl"]) ** (y + 5 + p["delay"]) if y <= p["years"] else p["tail"]
        cf.append(p["lf"] * 8.766 * price - p["opex"])
    return cf


def irr(cf):
    lo, hi = -0.5, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum(c / (1 + m) ** i for i, c in enumerate(cf)) > 0 else (lo, m)
    return m


def required_strike(h):
    lo, hi = 40, 250
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if irr(project_cf(strike=m)) < h else (lo, m)
    return m


def metrics():
    M = {}
    M["ebitda_growth"] = F["F01"] / F["F02"] - 1
    M["impair_total"] = F["F26"] + F["F27"] + F["F28"] + F["F29"]
    M["impair_vs_rights"] = M["impair_total"] / F["F33"]
    M["us_share"] = F["F31"] / F["F18"]
    M["off_ce"] = F["F20"] / (F["F20"] + F["F21"] + F["F22"])
    M["on_ce"] = F["F21"] / (F["F20"] + F["F21"] + F["F22"])
    M["off_ebitda"] = F["F23"] / (F["F23"] + F["F24"] + F["F25"])
    avg = (F["F18"] + F["F19"]) / 2
    M["adj_ebit"] = F["F09"] * avg
    M["roce_ex_auc"] = M["adj_ebit"] / (avg - F["F46"])
    M["roce_gross"] = M["adj_ebit"] / (avg + F["F47"] + F["F29"])
    M["bp_share"] = F["F30"] / F["F38"]
    M["rwe_own_per_gw"] = F["F72"] / F["F73"]
    M["ebitda_ltm"] = F["F49"] + F["F50"] - F["F51"]
    M["ffo_conv"] = F["F16"] / M["ebitda_ltm"]
    M["on_yield"] = F["F24"] / F["F21"] * 4 / 3
    M["prog_remaining"] = F["F34"] - F["F35"] - F["F36"]
    M["irr"] = {n: irr(project_cf(**k)) for n, k in CASES}
    M["irr_base"] = M["irr"][CASES[0][0]]
    for k, h in (("low", "F68"), ("mid", "F69"), ("high", "F70")):
        M["strike_" + k] = required_strike(F[h])
    M["desnz_check"] = irr(project_cf(strike=103, tail=103))
    ebitda_kw = PROJ["lf"] * 8.766 * PROJ["strike"] - PROJ["opex"]          # £/kW/yr
    M["ebitda_gw"] = ebitda_kw / 1000 * F["F52"]                             # DKKbn per GW
    M["capex_gw"] = (PROJ["capex"] + PROJ["predev"]) / 1000 * F["F52"]       # DKKbn per GW
    # growth
    g, n = GROWTH, len(YEARS)
    A = [F["F07"]] + [F["F07"] + g["uplift28"] - g["rolloff"] * i for i in range(n - 1)]
    new = [0, 0, 0, 0, 0, 0.5, 1.0]
    B = [a + g["auction_gw"] * g["share"] * M["ebitda_gw"] * w for a, w in zip(A, new)]
    ons = [g["onshore_capex"] * M["on_yield"] * min(i, 5) for i in range(n)]
    eff = [g["eff_py"] * min(i, 3) for i in range(n)]
    C = [b + o + e for b, o, e in zip(B, ons, eff)]
    M["gA"], M["gB"], M["gC"] = A, B, C
    # funding
    def fund(mult):
        ffo_ltm = F["F16"] * mult
        debt27 = F["F17"] - F["F37"] + M["prog_remaining"] - ffo_ltm * 1.25 + FUND["payouts_to27"]
        ffo27 = F["F07"] * M["ffo_conv"] * mult
        head = ffo27 / 0.30 - debt27
        ret = sum(a * M["ffo_conv"] * mult - FUND["payout_py"] - FUND["other_capex_py"] for a in A[1:4])
        return dict(debt27=debt27, ffo27=ffo27, ratio=ffo27 / debt27, head=head, ret=ret, total=head + ret,
                    gw100=(head + ret) / M["capex_gw"], gw50=(head + ret) / M["capex_gw"] / 0.5, gw25=(head + ret) / M["capex_gw"] / 0.25)
    M["fund"], M["fund_low"] = fund(1.0), fund(0.85)
    return M


# ------------------------------------------------------------------ diagnosis
PESTLE = [
 ("Political","UK minister wants a 'pause before AR9' to consider significant change (Nov 2026); US stop-work orders in 2025","Auction dates and even live projects are politically exposed","High","S15, S04"),
 ("Political","Europe is moving to two-sided contracts for difference (CfDs): Denmark, Netherlands, Belgium, and Germany in draft","Revenue risk shifts back to the state: positive","High","S02, S16"),
 ("Economic","US discount rates rose about 125 basis points in nine months; DKK 6.0bn written down","Interest rates, not wind, now drive value","High","S01"),
 ("Social","Cost-of-living focus: UK ministers frame wind as 'affordability'","Pressure on strike prices","Medium","S02"),
 ("Technological","Larger turbines, batteries alongside wind (300 MW at Hornsea 3)","Better output and timing of sales","Medium","S03"),
 ("Legal","US tax-credit rules and tariffs still open; wind turbine tariff talks run to April 2027","Up to DKK 5.2bn on Sunrise Wind alone","High","S01"),
 ("Environmental","Seabed, bird and noise consents; low-noise foundations are an Ørsted skill","Consent speed is a competitive factor","Medium","S04"),
]
FORCES = [
 ("Rivalry","High",5,"Five bids for Hesselø; RWE won 6.9 GW of 8.2 GW in the UK's AR7"),
 ("Buyer power","High",5,"Governments set price caps, dates and volumes; few alternatives"),
 ("Supplier power","High",4,"All six projects in Ørsted's programme use one turbine maker"),
 ("New entrants","Low to medium",2,"Seabed, capital and construction skill are hard barriers, but state-backed and oil-funded bidders can clear them"),
 ("Substitutes","Medium",3,"Onshore wind, solar and gas are cheaper per unit or faster to build; wind at scale near cities is hard to replace"),
]
CHAIN = [
 ("Develop","Seabed, permits, grid, bids","Strong but shrinking pipeline","Highest risk, lowest certainty; write-offs start here"),
 ("Build","Design, buy, install","Distinctive: 1.6 GW commissioned since August","Cost and delay risk; one turbine supplier"),
 ("Operate","Run and maintain","Distinctive: large fleet, own service teams","Availability 90%, down from 93% (part ramp-up)"),
 ("Sell power","Contracts, hedging, trading","Good: 85% of 2026-30 revenue contracted","35% is fixed without inflation cover"),
 ("Fund","Debt, partners, stake sales","Rebuilt since 2025","Selling stakes late left it exposed in 2025"),
]
SWOT = {
 "Strengths": ["Leading offshore fleet: 11.8 GW installed","On-time, on-budget building over 20 months","Liquidity above DKK 105bn"],
 "Weaknesses": ["80% of capital in one technology","ROCE 7.4% against an 11% target","Only 2.2 GW awarded beyond the programme"],
 "Opportunities": ["15 GW of auctions in 12 months","CfDs spreading across Europe","6 GW of US onshore equipment with tax credits secured"],
 "Threats": ["Interest rates and tax-credit rulings","Subsidy expiry in the 2030s","Better-diversified rivals bidding lower"],
}

# peers: name -> row facts
PEERS = ["Ørsted","RWE","SSE","Iberdrola"]
PEER_FACTS = [
 ("Main business","Offshore wind (80% of capital)","Wind, solar, gas, batteries, German grid","UK networks, wind, hydro, gas","Networks worldwide, renewables, retail"),
 ("What wind must earn","Almost all growth","24% of EBITDA from offshore wind","30% of operating profit from renewables","Networks earn 54% of EBITDA"),
 ("Investment plan","About DKK 145bn, 2025-27; nothing announced beyond","€35bn net, 2026-31","£33bn to 2029/30, 80% networks","62% of 9M 2026 spend in networks"),
 ("How wind is funded","Now: partners before FID","Partners and project debt; €2bn own money for +5 GW","Partners; Dogger Bank 40% owned","Own balance sheet and partners"),
 ("Returns stated","150-300bp over WACC","Above 8.5% IRR","Not stated in sources read","Not stated in sources read"),
 ("Main risk","One technology, post-2027 gap","Gas exposure, rising debt","Delivery of grid build-out","Regulation in UK, US, Brazil"),
]
PEER_DIM = ["Diversified earnings","Protected revenue","Offshore wind skill","Funding flexibility","Visible growth"]
PEER_SCORES = {"Ørsted":[2,4,5,4,2],"RWE":[4,3,4,5,4],"SSE":[5,5,3,3,4],"Iberdrola":[5,4,3,4,4]}
PEER_WHY = {
 "Ørsted":"Deepest offshore skill and contracted revenue, but one technology and no announced plan after 2027",
 "RWE":"Wide mix; funds wind with partners and project debt; more market-price exposure",
 "SSE":"Networks give indexed earnings; 40% of Dogger Bank; stakes sold as needed",
 "Iberdrola":"Networks in four countries; smaller offshore fleet. Lower confidence: press sources",
}
# market grid: name, revenue protection, visibility of volume, cost and policy risk (5 = low risk), position, current pipeline, stance, rationale, confidence
MARKETS = [
 ("UK",5,3,3,5,4,"Bid selectively","Indexed 20-year CfD; Hornsea 4 ready for AR9, which may slip","High"),
 ("Poland",5,4,3,4,4,"Build next","Baltica 3 (1,045 MW) awarded and next to Baltica 2; indexed CfD model","Medium"),
 ("Germany",3,4,3,4,3,"Wait for CfD","Draft law tries an unsubsidised round first, then CfD","Medium"),
 ("Denmark",4,2,4,4,2,"Wait","Lost 2026 round; next site due 2028","High"),
 ("Netherlands",4,3,3,3,2,"Partner only","2 GW tender with CfDs planned; small local fleet","Low"),
 ("Taiwan",2,3,2,4,4,"Partner only","Bid in Round 3.3, result pending; fixed-price contracts","Medium"),
 ("US onshore",3,4,3,4,4,"Grow with a cap","6 GW safe-harboured; data-centre demand; sale reportedly dropped","Medium"),
 ("US offshore",2,1,1,3,1,"Finish, start nothing","Complete Sunrise Wind only","High"),
]

# ------------------------------------------------------------------ options
CRITERIA = [  # name, base weight, why
 ("Earnings in 2028-30",15,"Does it fill the near-term gap?"),
 ("Growth after 2030",15,"Does it replace expiring support?"),
 ("Return above cost of capital",20,"Is spread likely after stress?"),
 ("Risk containment",20,"Country, rate and construction risk"),
 ("Fits the credit floor",10,"FFO / net debt above 30%"),
 ("Uses Ørsted's advantage",10,"Builds on distinctive skills"),
 ("Practical to deliver",10,"Within management's control"),
]
OPTIONS = [
 ("O1","Auction-led regrowth",[1,5,2,2,1,5,3],["Nothing before about 2032","Largest volume","AR7 price below official hurdle","Wide exposure, full ownership","Quickly uses headroom","Core skill","Dates set by governments"]),
 ("O2","Selective build and partner",[1,4,4,4,4,5,3],["Nothing before about 2032","Good volume at half share","Walks away below hurdle","Partners share cost and rate risk","Half the capital per GW","Core skill","Needs willing partners"]),
 ("O3","US onshore and storage",[4,3,3,2,3,3,4],["Built in one to two years","Pipeline of 6 GW","Good demand, credits expire","Adds to US policy exposure","Moderate capital","Separate team, less distinctive","Ready now"]),
 ("O4","Operate and return",[3,1,4,5,5,4,5],["Efficiency and availability gains","Shrinks as support expires","Little new capital","Least new risk","Strengthens ratio","Uses operating fleet","Within own control"]),
 ("O5","Integrated-utility diversification",[3,4,2,3,1,1,1],["Bought earnings","Regulated growth","Grid assets priced fully","Stable, but integration risk","Large purchase","No track record","Contradicts stated strategy"]),
]
COMBO = [3,4,4,4,4,5,3]  # O4 base plus O2 growth, shown as a cross-check only
WSETS = {"Base":[15,15,20,20,10,10,10],"Growth first":[10,30,20,10,10,15,5],"Near-term earnings":[30,10,20,15,10,5,10],"Return first":[10,10,40,15,10,10,5],"Risk first":[10,10,15,40,15,5,5],"Equal":[1]*7}


def scores(w):
    t = sum(w)
    return {o[0]: sum(a * b for a, b in zip(o[2], w)) / t for o in OPTIONS}


def montecarlo(n=10000, seed=7):
    import numpy as np
    rng = np.random.default_rng(seed)
    W = rng.dirichlet(np.ones(7), n)
    S = np.array([o[2] for o in OPTIONS])
    first = (W @ S.T).argmax(1)
    return {o[0]: float((first == i).mean()) for i, o in enumerate(OPTIONS)}


# ------------------------------------------------------------------ recommendation
GATES = [
 ("Revenue","Two-sided CfD of 15+ years, inflation-indexed. If nominal: rates and costs locked at FID"),
 ("Return","At least 150bp over cost of capital after a stress of +100bp rates, +15% cost and a one-year delay"),
 ("Partner","Partner for 50% signed before FID, at a price that does not depend on later sale"),
 ("Exposure","No project above 10% of capital employed; no country above 15% in unfinished assets [S]"),
 ("Supply","A second turbine bid, or a fixed price with delay damages"),
]
PERIODS = ["H1 27","H2 27","H1 28","H2 28","H1 29","H2 29","H1 30","H2 30","H1 31","H2 31"]
ROADMAP = [
 ("R1","Finish","Complete Sunrise, Baltica 2, Hornsea 3",0,2,"O4"),
 ("R2","Finish","Close Taiwan stake sale; publish plan to 2032",0,1,"O4"),
 ("R3","Operate","Availability and cost programme",0,5,"O4"),
 ("R4","Operate","Life-extension cases for older UK and Danish sites",1,6,"O4"),
 ("R5","Bridge","US onshore and storage, capped and part-partnered",0,7,"O3"),
 ("R6","Select","Bid gates live; AR9, Germany, Netherlands bids",0,4,"O2"),
 ("R7","Select","Baltica 3 decision with partner",1,3,"O2"),
 ("R8","Build","First new offshore build under the gates",4,9,"O2"),
 ("R9","Return","Progressive dividend; surplus test each February",0,9,"O4"),
]
MILESTONES = [("H1 2027","Bid gates approved; AR8 and annual report read across"),("H1 2028","Hornsea 3 complete: programme ends; leverage re-tested"),("H2 2028","At most one new offshore FID, partner signed"),("H1 2030","US onshore: keep, grow or sell review"),("H2 2031","First post-gate project nearing power")]
KPIS = [  # id, kpi, definition, baseline, target logic [S], owner, cadence
 ("K1","Adjusted ROCE","EBIT excl. impairments / average capital employed","7.4% (Sep 2026)","≥11% in 2027; >13% 2028-30 (company targets)","CFO","Quarterly"),
 ("K2","Credit ratio","FFO / adjusted net debt","37.3% (Sep 2026)","Never below 30%; plan at 35%","CFO","Quarterly"),
 ("K3","Stressed spread at FID","Spread over WACC after gate stress","Not published","≥150bp on every FID","Investment committee","Each FID"),
 ("K4","Partnered before FID","Share of new offshore GW with signed partner","Hornsea 3: half sold after FID","100%","Strategy","Each FID"),
 ("K5","Unfinished assets, largest country","Assets under construction in one country / capital employed","13% (Sunrise Wind, proxy)","≤15% by end 2028","CRO","Quarterly"),
 ("K6","Inflation-indexed revenue","Share of next five years' revenue","50%","≥55%","Revenue","Annual"),
 ("K7","Offshore availability","Time turbines are able to run","90% (9M 2026)","≥94% on mature sites","Generation","Monthly"),
 ("K8","On-time, on-budget","Projects within approved time and cost","All (company statement)","100%","EPC","Monthly"),
 ("K9","EBITDA bridge","2028-30 EBITDA from onshore and efficiency","None reported","DKK 3bn a year by 2030","CFO","Quarterly"),
 ("K10","Safety","Recordable injuries per million hours","3.1 (H1 2026)","≤2.3","COO","Monthly"),
]
RISKS = [  # id, risk, L, I, warning sign, mitigation, owner
 ("X1","Auctions slip or are redesigned",4,4,"AR9 date; German law","Bridge earnings; no hiring ahead of awards","Strategy"),
 ("X2","Rates rise again",3,5,"US and UK 10-year yields","Indexed contracts; swaps before FID","CFO"),
 ("X3","Sunrise Wind cost, delay or tax-credit loss",3,4,"Bonus-credit ruling; tariffs by April 2027","Finish; monetise credits early","EPC"),
 ("X4","Partners do not come at a fair price",3,4,"Few bidders; discounts","Do not take FID; smaller share","CFO"),
 ("X5","Discipline slips after one win or loss",3,4,"Gate waivers","Board-only waivers, published","Board"),
 ("X6","One-supplier turbine fault",2,5,"Repeat of Taiwan incidents","Warranty cover; second source","EPC"),
 ("X7","US onshore policy change",3,3,"Tax and permit rules","Annual cap; partner half","Onshore head"),
 ("X8","Too little growth: value shrinks",3,4,"No FID by 2029","Surplus test: return cash","Board"),
]
