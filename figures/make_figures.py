"""English versions of the four paper figures (vector PDF and 600 dpi PNG).

Usage: python -I make_figures.py [--data-root DIR] [--out DIR]
--data-root is the folder that contains yeni/ (default: three levels above this file's folder).
--out defaults to the folder of this file.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--data-root", type=Path, default=HERE.parents[2])
ap.add_argument("--out", type=Path, default=HERE)
args = ap.parse_args()
T = args.data_root / "yeni" / "results" / "tables"
OUT = args.out
OUT.mkdir(parents=True, exist_ok=True)

WIDTH = 160 / 25.4  # figures are drawn at final size, so font sizes are true sizes
BLUE, PURPLE, INK, GREY, NOTE = "#2a78d6", "#7b3294", "#222222", "#8a8a8a", "#5f5f5f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.labelsize": 8.5,
                     "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#555555", "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "pdf.fonttype": 42})

OPN = {"AALA": "American", "DALA": "Delta", "CALA": "United", "SWAA": "Southwest", "ASAA": "Alaska",
       "YENA": "JetBlue", "GTIA": "Spirit", "HALA": "Hawaiian", "WX0A": "Allegiant",
       "SCNA": "Sun Country", "F3LA": "Frontier", "FDEA": "FedEx"}
OC = [("n_disr", "disruptive reports"), ("n_fail", "system and engine failure reports")]
IRR_LABEL = "IRR (Airbus / Boeing), 95% CI"

M = pd.read_csv(T / "y_modeller_MERKEZ.csv")


def mod(group, body, outcome, model):
    d = M[(M.grup == group) & (M.govde == body) & (M.sonuc == outcome) & (M.model == model)]
    assert len(d) == 1 and d.iloc[0].durum == "TAMAM", (group, body, outcome, model)
    return d.iloc[0]


def est(r):
    return f"{r.IRR:.2f} ({r.lo:.2f}\u2013{r.hi:.2f})"


def logaxis(ax, ticks):
    ax.set_xscale("log")
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.xaxis.set_minor_locator(FixedLocator([]))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.axvline(1, color=INK, lw=1.6, zorder=1)


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None})
    fig.savefig(OUT / f"{name}.png", dpi=600)
    plt.close(fig)


# ---------------- Figure 1: 737 NG operator rates
P = pd.read_parquet(args.data_root / "yeni" / "data" / "processed" / "y_panel_MERKEZ.parquet")
ng = P[P.gen == "B737 NG"].groupby("op").agg(uy=("w", "sum"), sdr=("n_all", "sum"), disr=("n_disr", "sum")).reset_index()
ng = ng[(ng.uy >= 100) & (ng.op != "UNKNOWN")].copy()
ng["sdr100"] = 100 * ng.sdr / ng.uy
ng["disr100"] = 100 * ng.disr / ng.uy
ng = ng.sort_values("sdr100").reset_index(drop=True)
fig, axs = plt.subplots(1, 2, figsize=(WIDTH, 3.5), sharey=True, layout="constrained")
lab = [f"{OPN.get(o, o)}\n{u:,.0f} aircraft-years" for o, u in zip(ng.op, ng.uy)]
for ax, col, xl, room in [(axs[0], "sdr100", "All SDRs\nper 100 aircraft-years", 1.25),
                          (axs[1], "disr100", "Disruptive reports\nper 100 aircraft-years", 1.18)]:
    ax.barh(range(len(ng)), ng[col], color=BLUE, height=0.62)
    mx = ng[col].max()
    for i, v in enumerate(ng[col]):
        ax.text(v + mx * 0.015, i, f"{v:,.1f}", va="center", fontsize=8, color=INK)
    ax.set_xlim(0, mx * room)
    ax.set_xlabel(xl)
    ax.set_yticks(range(len(ng)), lab)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.xaxis.grid(True, color="#e3e3e3", lw=0.6)
    ax.set_axisbelow(True)
axs[0].xaxis.set_major_locator(FixedLocator([0, 500, 1000, 1500, 2000]))
save(fig, "fig1_operator_rates")

# ---------------- Figure 2: narrow-body forest plot
rows = [("Pooled", "M0_M3", "M3 (yil+isletmeci+takvim yasi)")] + \
       [(OPN[o], "TEK", f"{o} yil+takvim yasi") for o in ["DALA", "CALA", "AALA"]]
fig, axs = plt.subplots(2, 1, figsize=(WIDTH, 4.6), sharex=True, layout="constrained")
for ax, (oc, ocn), tag in zip(axs, OC, "ab"):
    for i, (nm, g, mm) in enumerate(rows):
        r = mod(g, "Dar", oc, mm)
        y = len(rows) - 1 - i
        pool = i == 0
        ax.plot([r.lo, r.hi], [y, y], color=INK, lw=1.8 if pool else 1.4, solid_capstyle="butt", zorder=3)
        ax.plot(r.IRR, y, "D" if pool else "o", color=INK, ms=6 if pool else 5, zorder=4)
        ax.text(1.02, y, est(r), transform=ax.get_yaxis_transform(), va="center", fontsize=8, color=INK)
    logaxis(ax, [0.5, 0.8, 1, 1.25, 1.6, 2])
    ax.set_xlim(0.5, 2.1)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows][::-1])
    ax.set_title(f"({tag}) Narrow-body, {ocn}", loc="left", fontsize=8.5, pad=16)
    ax.axhline(len(rows) - 1.5, color="#cccccc", lw=0.8, zorder=0)
    ax.text(0.0, 1.02, "\u2190 fewer on Airbus", transform=ax.transAxes, fontsize=8, color=NOTE, ha="left")
    ax.text(1.0, 1.02, "more on Airbus \u2192", transform=ax.transAxes, fontsize=8, color=NOTE, ha="right")
axs[1].set_xlabel(IRR_LABEL)
save(fig, "fig2_narrowbody_forest")

# ---------------- Figure 3: wide-body, hours-based age vs calendar age (same sample)
fig, ax = plt.subplots(figsize=(WIDTH, 2.9), layout="constrained")
spec = [("Hours-based age", "ARA: yeni payda + eski saat yasi", "s", INK),
        ("Calendar age", "ARA ornegi, M3 takvim yasi (ornek etkisi)", "o", PURPLE)]
for k, (oc, ocn) in enumerate(OC):
    base = len(OC) - 1 - k
    for j, (nm, mm, mk, col) in enumerate(spec):
        r = mod("ARA", "Genis", oc, mm)
        y = base + (0.17 if j == 0 else -0.17)
        ax.plot([r.lo, r.hi], [y, y], color=col, lw=1.6, solid_capstyle="butt", zorder=3)
        ax.plot(r.IRR, y, mk, color=col, ms=6, zorder=4, label=nm if k == 0 else None)
        ax.text(r.hi * 1.04, y, est(r), va="center", fontsize=8, color=col)
logaxis(ax, [1, 1.25, 1.6, 2, 2.5])
ax.set_xlim(0.9, 3.0)
ax.set_ylim(-0.6, 1.6)
ax.set_yticks([1, 0], ["Disruptive\nreports", "System and engine\nfailure reports"])
ax.set_xlabel(f"{IRR_LABEL}\nwide-body, same sample (8,958 rows, 1,413 aircraft)")
ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, fontsize=8)
save(fig, "fig3_widebody_age")

# ---------------- Figure 4: leave-one-operator-out
L = pd.read_csv(T / "y_looo_MERKEZ.csv")
L = L[L.durum == "TAMAM"]
fig, axs = plt.subplots(2, 2, figsize=(WIDTH, 7.6), layout="constrained")
fig.get_layout_engine().set(hspace=0.06, wspace=0.05)
tags = iter("abcd")
GAP = 1.45  # minimum label spacing in row units
for ri, (b, bn) in enumerate([("Dar", "Narrow-body"), ("Genis", "Wide-body")]):
    for ci, (oc, ocn) in enumerate(OC):
        ax = axs[ri, ci]
        d = L[(L.govde == b) & (L.sonuc == oc)].sort_values("IRR").reset_index(drop=True)
        full = mod("M0_M3", b, oc, "M3 (yil+isletmeci+takvim yasi)")
        n = len(d)
        ys = np.arange(n)
        ax.hlines(ys, d.lo, d.hi, color="#c4c4c4", lw=1.0, zorder=2)
        dev = np.abs(np.log(d.IRR / full.IRR))
        thr = 0.04 if b == "Dar" else 0.06
        ext = (dev > thr) | (d.index == 0) | (d.index == n - 1)
        ax.plot(d.IRR[~ext], ys[~ext], "o", color=GREY, ms=3, zorder=3)
        ax.plot(d.IRR[ext], ys[ext], "o", color=INK, ms=4.5, zorder=4)
        ax.axvline(full.IRR, color=INK, lw=0.9, ls=(0, (4, 3)), zorder=1)
        # rows are closer than one text line: spread neighbouring labels apart (top cluster up, bottom cluster down)
        idx = np.where(ext)[0]
        ly = {i: float(i) for i in idx}
        low, high = [i for i in idx if i < n / 2], [i for i in idx if i >= n / 2]
        for prev, i in zip(high, high[1:]):
            ly[i] = max(ly[i], ly[prev] + GAP)
        for prev, i in zip(low[::-1], low[::-1][1:]):
            ly[i] = min(ly[i], ly[prev] - GAP)
        for i in idx:
            r = d.iloc[i]
            nm = OPN.get(r.disarida, r.disarida)
            right = r.IRR >= full.IRR
            ax.text(r.hi * 1.025 if right else r.lo / 1.025, ly[i], f"{nm}: {r.IRR:.2f}", va="center",
                    ha="left" if right else "right", fontsize=8, color=INK)
        logaxis(ax, [0.6, 0.8, 1, 1.25, 1.6] if b == "Dar" else [0.8, 1, 1.25, 1.6, 2, 2.5])
        ax.set_xlim(*((0.5, 1.7) if b == "Dar" else (0.55, 3.0)))
        ax.set_ylim(-2.2, n + 1.8)  # room for the spread labels
        ax.set_yticks([])
        ax.set_xlabel(IRR_LABEL)
        ax.set_ylabel(f"Excluded operator ({n} cases, sorted by IRR)", fontsize=8)
        ocl = "disruptive reports" if oc == "n_disr" else "system and engine\nfailure reports"
        ax.set_title(f"({next(tags)}) {bn}, {ocl}" + ("\n" if oc == "n_disr" else ""), loc="left", fontsize=8.5)
        ax.text(0.99, 0.09, f"All operators:\n{full.IRR:.2f}\n(dashed line)", transform=ax.transAxes,
                fontsize=8, va="bottom", ha="right", color=INK)
save(fig, "fig4_leave_one_out")
print("done")
