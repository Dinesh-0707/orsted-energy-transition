"""Report charts (SVG) from data.py. Run: python make_charts.py"""
import sys, textwrap, json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "01_evidence"))
import data as d
m = d.metrics(); OUT = HERE / "charts"; OUT.mkdir(exist_ok=True)
INK, MUTED, GRID, AMB, GREY = "#191919", "#666666", "#e6e6e6", "#b45309", "#a8a29e"
plt.rcParams.update({"svg.fonttype":"none","font.family":["Arial"],"font.size":13,"text.color":INK,"axes.labelcolor":MUTED,"axes.labelpad":10,"xtick.color":MUTED,"ytick.color":INK,
  "axes.edgecolor":GRID,"axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,"savefig.bbox":"tight","savefig.pad_inches":.08})

def save(fig, name, width=7.0):
    for _ in range(10):
        fig.canvas.draw(); got = fig.get_tightbbox().width + .16
        fig.set_figwidth(max(1.5, fig.get_figwidth() + width - got))
    fig.savefig(OUT / f"{name}.svg", transparent=True); plt.close(fig)

# 1 growth
fig, ax = plt.subplots(figsize=(6.4, 2.9))
for key, col, lw, lab in (("gA", GREY, 2.2, "A. No new investment"), ("gB", "#57534e", 2.2, "B. Auction wins only"), ("gC", AMB, 3, "C. Operate, bridge, build")):
    ax.plot(d.YEARS, m[key], color=col, lw=lw, solid_capstyle="round")
    ax.text(2033.12, m[key][-1], f"{lab}: {m[key][-1]:.0f}", color=col if col != GREY else MUTED, va="center", fontweight="bold" if key == "gC" else "normal")
ax.text(2027, 30.4, "Company floor: 32", color=MUTED, ha="left")
ax.set_ylim(28, 41); ax.set_xticks(d.YEARS); ax.set_yticks([28,32,36,40]); ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig, "01_growth")

# 2 IRR
pick = [13,1,3,0,6,2,12,8]
SHORT = {13:'Low cost and more wind',1:'Low construction cost',3:'More wind (51% output)',0:'Base: AR7 price',6:'One-year delay',2:'High construction cost',12:'Cost +15%, delay, less wind',8:'Price not indexed'}
names = [d.CASES[i][0] for i in pick]; vals = [m["irr"][n]*100 for n in names]
fig, ax = plt.subplots(figsize=(6.4, 4.0)); y = list(range(len(pick)))[::-1]
ax.barh(y, vals, .58, color=[AMB if i == 0 else GREY for i in pick])
for yi, v in zip(y, vals): ax.text(v+.12, yi, f"{v:.1f}%", va="center")
lo, hi = d.F["F68"]*100, d.F["F70"]*100
ax.axvspan(lo, hi, color="#ffc900", alpha=.22, lw=0, zorder=0)
ax.text((lo+hi)/2, len(pick)-.3, f"Official hurdle\n{lo:.1f}–{hi:.1f}%", ha="center", va="bottom", color=MUTED)
ax.set_yticks(y, [SHORT[i] for i in pick]); ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0); ax.set_xlim(0, 11); ax.set_ylim(-.6, len(pick)+.5)
save(fig, "02_irr")

# 3 market grid
fig, ax = plt.subplots(figsize=(6.4, 3.3))
off = {"UK":(10,-3),"Poland":(8,8),"Germany":(0,-20),"Denmark":(0,10),"Netherlands":(-8,8),"Taiwan":(8,-4),"US onshore":(8,-16),"US offshore":(8,-4)}
for x in d.MARKETS:
    a, w = sum(x[1:4])/3, sum(x[4:6])/2; go = x[6].startswith(("Bid","Build","Grow"))
    ax.scatter(w, a, s=110, color=AMB if go else GREY, zorder=3)
    dx, dy = off[x[0]]; ax.annotate(x[0], (w, a), (dx, dy), textcoords="offset points", color=INK, ha="right" if dx<0 else "left")
ax.set_xlim(1.5, 5.9); ax.set_ylim(1, 4.5); ax.set_xlabel("Ørsted's ability to win (1–5)"); ax.set_ylabel("Market attractiveness (1–5)")
ax.set_xticks([2,3,4,5]); ax.set_yticks([1,2,3,4]); ax.grid(color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig, "03_markets")

# 4 funding
labs = ["Own 100%", "Own 50%", "Own 25%"]; fig, ax = plt.subplots(figsize=(6.4, 2.6)); y=[2,1,0]
v1=[m["fund"][k] for k in ("gw100","gw50","gw25")]; v2=[m["fund_low"][k] for k in ("gw100","gw50","gw25")]
ax.barh([i+.19 for i in y], v1, .34, color=AMB, label="Base"); ax.barh([i-.19 for i in y], v2, .34, color=GREY, label="Cash flow 15% lower")
for yi,a,b in zip(y,v1,v2): ax.text(a+.15,yi+.19,f"{a:.1f} GW",va="center"); ax.text(b+.15,yi-.19,f"{b:.1f} GW",va="center")
ax.set_yticks(y, labs); ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0); ax.set_xlim(0,13); ax.legend(frameon=False, loc="upper right")
save(fig, "04_funding")

# 5 options
sc, mc = d.scores(d.WSETS["Base"]), d.montecarlo(); os = sorted(d.OPTIONS, key=lambda o: -sc[o[0]])
fig, ax = plt.subplots(figsize=(6.4, 2.6)); y = list(range(5))[::-1]
ax.barh(y, [sc[o[0]] for o in os], .58, color=[AMB if i < 2 else GREY for i in range(5)])
for yi, o in zip(y, os): ax.text(sc[o[0]]+.05, yi, f"{sc[o[0]]:.2f}   first in {mc[o[0]]:.0%}", va="center")
ax.set_yticks(y, [o[1] for o in os]); ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0); ax.set_xlim(0, 5.6)
save(fig, "05_options")

# 6 roadmap
col = {"Finish":"#1f2937","Operate":AMB,"Bridge":"#f59e0b","Select":GREY,"Build":"#ffc900","Return":"#78716c"}
fig, ax = plt.subplots(figsize=(6.4, 5.6)); n = len(d.ROADMAP)
for i, r in enumerate(d.ROADMAP):
    ax.barh(n-1-i, r[4]-r[3]+1, .56, left=r[3], color=col[r[1]])
ax.set_yticks(range(n)[::-1], [f"{textwrap.fill(r[2], 30)}" for r in d.ROADMAP]); ax.set_xlim(0, 10)
ax.set_xticks([1,3,5,7,9], ["2027","2028","2029","2030","2031"]); ax.xaxis.tick_top()
for x in (0,2,4,6,8,10): ax.axvline(x, color=GRID, zorder=0)
ax.spines["bottom"].set_visible(False); ax.tick_params(length=0)
save(fig, "06_roadmap")

json.dump(dict(F=d.F, m=m, sc=sc, mc=mc, options=[[o[0],o[1],o[2]] for o in d.OPTIONS], criteria=[c[0] for c in d.CRITERIA], weights=[c[1] for c in d.CRITERIA], years=d.YEARS,
  cases=[[n, m["irr"][n]] for n in names], markets=[list(x) for x in d.MARKETS], gates=d.GATES, roadmap=d.ROADMAP, periods=d.PERIODS, risks=d.RISKS, kpis=d.KPIS, peers=d.PEER_SCORES, dims=d.PEER_DIM, wins={k: max(d.scores(w), key=d.scores(w).get) for k, w in d.WSETS.items()}), open(OUT/"deck_data.json","w"), ensure_ascii=False, indent=1)
print("charts done")
