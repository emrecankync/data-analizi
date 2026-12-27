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

# ---------------- ham oranlar (02, 03, 13)
def rates(g):
    ky = g.w.sum()
    row = dict(ucak=g.aircraft_id.nunique(), ucak_yil=ky, sifir_sdr_ucak=int((g.groupby("aircraft_id").n_all.sum() == 0).sum()),
               n_all=g.n_all.sum(), n_fail=g.n_fail.sum(), n_oper=g.n_oper.sum(), n_disr=g.n_disr.sum())
    for c in ["n_all", "n_fail", "n_oper", "n_disr"]: row[c + "_100ky"] = 100 * row[c] / ky if ky > 0 else np.nan
    return pd.Series(row)
def tab(by):
    t = P.groupby(by).apply(rates, include_groups=False).reset_index(); t.insert(0, "senaryo", SC); return t
tab(["body", "mfr"]).round(3).to_csv(f"{TAB}/y02_ham_govde_uretici_{SC}.csv", index=False)
tab(["role", "body", "mfr"]).round(3).to_csv(f"{TAB}/y03_ham_rol_govde_uretici_{SC}.csv", index=False)
tab(["body", "mfr", "year"]).round(3).to_csv(f"{TAB}/y13_yillik_exposure_{SC}.csv", index=False)
# UNKNOWN / yas-eksik disarida kalan pay
dis = []
for (b, m), g in P.groupby(["body", "mfr"]):
    unk = g[g.op == "UNKNOWN"]; noage = g[(g.op != "UNKNOWN") & g.age5.isna()]
    dis.append(dict(senaryo=SC, body=b, mfr=m, ucak_yil=g.w.sum(), sdr=g.n_all.sum(), unknown_ucak_yil=unk.w.sum(), unknown_ucak_yil_pay=100 * unk.w.sum() / g.w.sum(),
                    unknown_sdr=unk.n_all.sum(), unknown_sdr_pay=100 * unk.n_all.sum() / max(g.n_all.sum(), 1),
                    yas_eksik_ucak_yil=noage.w.sum(), yas_eksik_ucak_yil_pay=100 * noage.w.sum() / g.w.sum(),
                    yas_eksik_sdr_pay=100 * noage.n_all.sum() / max(g.n_all.sum(), 1)))
pd.DataFrame(dis).round(2).to_csv(f"{TAB}/y_unknown_yas_eksik_pay_{SC}.csv", index=False)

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
rows = []
def run(grup, body, oc, label, formula, d, extra=None):
    if d.airbus.nunique() < 2 or len(d) < 100:
        res = dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, durum="BASARISIZ", yontem="yetersiz veri")
    else:
        try: res = fit(f"{oc} ~ {formula}", d)
        except Exception as ex: res = dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, durum="BASARISIZ", yontem=str(ex)[:80])
    row = dict(senaryo=SC, grup=grup, govde=body, sonuc=oc, model=label, n_satir=len(d), n_ucak=d.aircraft_id.nunique(),
               airbus_ky=d[d.airbus == 1].w.sum(), boeing_ky=d[d.airbus == 0].w.sum(), **res)
    if extra: row.update(extra)
    rows.append(row)
    print(SC, grup, body, oc, label, round(res["IRR"], 3) if res["IRR"] == res["IRR"] else "NaN", res["durum"], flush=True)
# model ornekleri
P["op_ok"] = P.op != "UNKNOWN"
M3 = P[P.op_ok & P.age5.notna()].copy()
opky = M3.groupby("op").w.sum()
M3["op_grp"] = np.where(M3.op.map(opky) >= 30, M3.op, "DIGER")
F3 = "airbus + C(year) + C(op_grp) + C(age5)"
for body in BODYS:
    b0 = P[P.body == body]; b3 = M3[M3.body == body]
    for oc in OUTC:
        run("M0_M3", body, oc, "M0 ham (tum satirlar)", "airbus", b0)
        run("M0_M3", body, oc, "M0 ham (M3 ornegi)", "airbus", b3)
        run("M0_M3", body, oc, "M3 (yil+isletmeci+takvim yasi)", F3, b3)
        # ARA: yeni payda + eski saat-tabanli yas grubu (yalniz saati bilinenler)
        ara = b3.copy(); ara = ara[ara.age_bin_old.notna() & ara.ref_tt.notna()]
        ara["op_grp"] = np.where(ara.op.map(ara.groupby("op").w.sum()) >= 30, ara.op, "DIGER")
        run("ARA", body, oc, "ARA: yeni payda + eski saat yasi", "airbus + C(year) + C(op_grp) + C(age_bin_old)", ara)
        run("ARA", body, oc, "ARA ornegi, M3 takvim yasi (ornek etkisi)", F3, ara)
        # duyarlilik
        run("SENS", body, oc, "yalniz yolcu (M3)", F3, b3[b3.role == "Yolcu"])
        both = b3.groupby("op").mfr.nunique(); both = both[both == 2].index
        run("SENS", body, oc, "iki ureticiyi isleten (M3)", F3, b3[b3.op.isin(both)])
# tek isletmeci
for op, body in [("DALA", "Dar"), ("CALA", "Dar"), ("AALA", "Dar"), ("DALA", "Genis")]:
    d = P[(P.op == op) & (P.body == body)]
    for oc in OUTC:
        run("TEK", body, oc, f"{op} ham", "airbus", d, dict(isletmeci=op))
        run("TEK", body, oc, f"{op} yil+takvim yasi", "airbus + C(year) + C(age5)", d[d.age5.notna()], dict(isletmeci=op))
# 07b katı eşleştirme
PAIRS = [("B737 NG", "A320ceo ailesi", "NG/ceo"), ("B737 MAX", "A320neo ailesi", "MAX/neo")]
for bg, ag, lab in PAIRS:
    sub = P[P.gen.isin([bg, ag]) & P.op_ok]
    k = sub.groupby(["op", "gen"]).w.sum().unstack().fillna(0)
    ops = k[(k[bg] >= 30) & (k[ag] >= 30)].index.tolist()
    sub = sub[sub.op.isin(ops)]
    ov = set(sub[(sub.airbus == 1) & sub.age5.notna()].age5) & set(sub[(sub.airbus == 0) & sub.age5.notna()].age5)
    if ov: sub = sub[sub.age5.notna()]
    rhs = "airbus + C(year)" + (" + C(age5)" if ov else "") + (" + C(op)" if len(ops) > 1 else "")
    for oc in OUTC:
        run("07b", "Dar", oc, f"{lab} kati ({len(ops)} isletmeci{'' if ov else ', yas duzeltmesiz'})", rhs, sub, dict(isletmeciler=",".join(ops)))
pd.DataFrame(rows).to_csv(f"{TAB}/y_modeller_{SC}.csv", index=False)
# LOOO
lrows = []
for body in BODYS:
    b3 = M3[M3.body == body]
    ops = [o for o in b3.op_grp.unique() if o != "DIGER"]
    for oc in OUTC:
        for o in sorted(ops):
            d = b3[b3.op_grp != o]
            if d.airbus.nunique() < 2: continue
            try: res = fit(f"{oc} ~ {F3}", d)
            except Exception as ex: res = dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, durum="BASARISIZ", yontem=str(ex)[:80])
            lrows.append(dict(senaryo=SC, govde=body, sonuc=oc, disarida=o, op_ky=b3[b3.op_grp == o].w.sum(), n_satir=len(d), **res))
        print(SC, "LOOO", body, oc, "tamam", flush=True)
pd.DataFrame(lrows).to_csv(f"{TAB}/y_looo_{SC}.csv", index=False)
print("BITTI", SC)
