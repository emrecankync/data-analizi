"""Ek analizler (A-E) icin ortak yardimcilar. Calistirma kokü: yeni/ (goreli yollar). python -I ile kullanilir."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("MKL_NUM_THREADS", "1")
import warnings
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
warnings.filterwarnings("ignore")
OUT, TAB = "data/processed", "results/tables"
F3 = "airbus + C(year) + C(op_grp) + C(age5)"
OUTC = ["n_disr", "n_fail"]
BODYS = ["Dar", "Genis"]
FAIL = dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, durum="BASARISIZ")

def load(sc):
    P = pd.read_parquet(f"{OUT}/y_panel_{sc}.parquet"); P["n_fail"] = P.n_fail.astype(int); P["op_ok"] = P.op != "UNKNOWN"
    return P

def with_opgrp(d, thr=30):
    """d: op_ok & yas dolu satirlar. op_grp = o orneklemde thr'den kucuk ucak-yilli isletmeciler DIGER."""
    d = d.copy(); k = d.groupby("op").w.sum(); d["op_grp"] = np.where(d.op.map(k) >= thr, d.op, "DIGER"); return d

def m3_base(P):
    return P[P.op_ok & P.age5.notna()].copy()

def fit_nb(formula, d, oc, start=None, keys=("airbus",), cluster=True):
    """NB2, offset log_w. Donus: (sonuc dict, res ya da None). Yakinsamayan / sonsuz / NaN => BASARISIZ."""
    grp = pd.factorize(d.aircraft_id)[0]
    m = smf.negativebinomial(f"{oc} ~ {formula}", data=d, offset=d["log_w"])
    names = list(m.exog_names); 
    if "alpha" not in names: names = names + ["alpha"]
    chain = []
    if start is not None:
        sp = np.array([start.get(n, 0.0) if n != "alpha" else start.get("alpha", 1.0) for n in names], float)
        chain.append(("bfgs_start", dict(method="bfgs", maxiter=500, start_params=sp)))
    chain += [("bfgs", dict(method="bfgs", maxiter=500)), ("newton", dict(method="newton", maxiter=500)), ("nm", dict(method="nm", maxiter=3000))]
    last = None
    for nm_, kw in chain:
        try:
            kws = dict(disp=0, **kw)
            if cluster: kws.update(cov_type="cluster", cov_kwds={"groups": grp})
            r = m.fit(**kws)
        except Exception as ex:  # noqa
            last = f"{nm_}: {str(ex)[:60]}"; continue
        conv = bool(r.mle_retvals.get("converged", False))
        pv = np.asarray(r.params, float); se = np.asarray(r.bse, float) if cluster else None
        ok = conv and np.all(np.isfinite(pv))
        if cluster: ok = ok and all(np.isfinite(r.bse[k]) and r.bse[k] > 0 for k in keys)
        if ok:
            b = r.params["airbus"] if "airbus" in r.params.index else np.nan
            res = dict(durum="TAMAM", yontem=nm_)
            if cluster and "airbus" in r.params.index:
                s = r.bse["airbus"]; res.update(IRR=np.exp(b), lo=np.exp(b - 1.96 * s), hi=np.exp(b + 1.96 * s), p=r.pvalues["airbus"])
            else: res.update(IRR=np.exp(b), lo=np.nan, hi=np.nan, p=np.nan)
            return res, r
        last = f"{nm_}: yakinsama={conv}"
    return dict(FAIL, yontem=str(last)), None

def run_nb(formula, d, oc):
    if d.airbus.nunique() < 2 or len(d) < 100: return dict(FAIL, yontem="yetersiz veri"), None
    try: return fit_nb(formula, d, oc)
    except Exception as ex: return dict(FAIL, yontem=str(ex)[:80]), None

def fmt(res):
    return "NaN" if not np.isfinite(res["IRR"]) else f"{res['IRR']:.3f}"

def raw_ratio(d):
    """Ham oran (100 ucak-yili basina) Airbus / Boeing, n_disr ve n_fail."""
    o = {}
    for oc in OUTC:
        r = {}
        for a in (0, 1):
            g = d[d.airbus == a]; r[a] = 100 * g[oc].sum() / g.w.sum() if g.w.sum() > 0 else np.nan
        o[oc + "_100ky_Boeing"] = r[0]; o[oc + "_100ky_Airbus"] = r[1]; o[oc + "_oran"] = r[1] / r[0] if r[0] else np.nan
    return o

def strict_pair(P, bg, ag, ops_min=30):
    """07b katı eslestirme ornegi (y5_models ile ayni mantik). Donus: (sub, ops, rhs)"""
    sub = P[P.gen.isin([bg, ag]) & P.op_ok]
    k = sub.groupby(["op", "gen"]).w.sum().unstack().fillna(0)
    ops = k[(k[bg] >= ops_min) & (k[ag] >= ops_min)].index.tolist()
    sub = sub[sub.op.isin(ops)]
    ov = set(sub[(sub.airbus == 1) & sub.age5.notna()].age5) & set(sub[(sub.airbus == 0) & sub.age5.notna()].age5)
    if ov: sub = sub[sub.age5.notna()]
    rhs = "airbus + C(year)" + (" + C(age5)" if ov else "") + (" + C(op)" if len(ops) > 1 else "")
    return sub.copy(), ops, rhs
