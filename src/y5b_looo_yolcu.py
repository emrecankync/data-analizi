"""YENI ADIM 5 - Ham oranlar ve negatif binom modelleri (tek senaryo): python -I src/y5_models.py <ALT|MERKEZ|UST>
M0 = airbus ; M3 = airbus + C(year) + C(op_grp) + C(age5). Kume = aircraft_id. Sonuclar n_disr, n_fail. M4/M5 ve motor modeli YOK."""
import sys, warnings
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
warnings.filterwarnings("ignore")
SC = sys.argv[1]; OUT, TAB = "data/processed", "results/tables"
P = pd.read_parquet(f"{OUT}/y_panel_{SC}.parquet")
P["n_fail"] = P.n_fail.astype(int)
OUTC = {"n_disr": "Aksatan olay", "n_fail": "Sistem+motor arizasi (yapi haric)"}
BODYS = {"Dar": "Dar govde", "Genis": "Genis govde"}

# ---------------- NB
def fit(formula, d, outcome=None):
    grp = pd.factorize(d.aircraft_id)[0]
    m = smf.negativebinomial(formula, data=d, offset=d["log_w"])
    last = None
    for meth in ("bfgs", "newton", "nm"):
        try:
            r = m.fit(disp=0, maxiter=500 if meth != "nm" else 3000, method=meth, cov_type="cluster", cov_kwds={"groups": grp})
        except Exception as ex:  # noqa
            last = str(ex)[:80]; continue
        conv = bool(r.mle_retvals.get("converged", False))
        b, se = r.params["airbus"], r.bse["airbus"]
        if conv and np.isfinite(se) and se > 0 and np.isfinite(b):
            return dict(IRR=np.exp(b), lo=np.exp(b - 1.96 * se), hi=np.exp(b + 1.96 * se), p=r.pvalues["airbus"], durum="TAMAM", yontem=meth)
        last = f"{meth}: yakinsama={conv}, se={se}"
    return dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, durum="BASARISIZ", yontem=str(last))
# model ornekleri
P["op_ok"] = P.op != "UNKNOWN"
M3 = P[P.op_ok & P.age5.notna()].copy()
opky = M3.groupby("op").w.sum()
M3["op_grp"] = np.where(M3.op.map(opky) >= 30, M3.op, "DIGER")
F3 = "airbus + C(year) + C(op_grp) + C(age5)"
# LOOO - yalniz yolcu alt orneginde
lrows = []
for body in BODYS:
    b3 = M3[(M3.body == body) & (M3.role == "Yolcu")].copy()
    ops = [o for o in b3.op_grp.unique() if o != "DIGER"]
    for oc in OUTC:
        for o in sorted(ops):
            d = b3[b3.op_grp != o]
            if d.airbus.nunique() < 2: continue
            try: res = fit(f"{oc} ~ {F3}", d)
            except Exception as ex: res = dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, durum="BASARISIZ", yontem=str(ex)[:80])
            lrows.append(dict(senaryo=SC, govde=body, sonuc=oc, disarida=o, op_ky=b3[b3.op_grp == o].w.sum(), n_satir=len(d), **res))
pd.DataFrame(lrows).to_csv(f"{TAB}/y_looo_yolcu_{SC}.csv", index=False)
print("BITTI", SC)
