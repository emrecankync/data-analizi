"""A. NG/A320ceo, isletmeci bazinda. python -I src/z_A.py  (cwd = yeni/). Cikti: results/tables/z_A_*_{MERKEZ,UST}.csv"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z_ortak import *
OPS = {"DALA": "Delta", "CALA": "United", "AALA": "American", "ASAA": "Alaska"}
NG, CEO = "B737 NG", "A320ceo ailesi"

def int_model(d, oc):
    """airbus x isletmeci modeli. Donus: (durum, yontem, chi2, df, wald_p, [isletmeci dict])"""
    ops = sorted(d.op.unique())
    rhs = "airbus*C(op) + C(year)" + (" + C(age5)" if d.age5.nunique() > 1 else "")
    res, r = run_nb(rhs, d, oc)
    if r is None: return "BASARISIZ", res["yontem"], np.nan, np.nan, np.nan, []
    idx = [i for i, n in enumerate(r.params.index) if n.startswith("airbus:")]
    b = np.asarray(r.params)[idx]; V = np.asarray(r.cov_params())[np.ix_(idx, idx)]
    try: chi2 = float(b @ np.linalg.solve(V, b))
    except Exception: return "BASARISIZ", "Wald: kovaryans tersi yok", np.nan, np.nan, np.nan, []
    df = len(idx); p = float(stats.chi2.sf(chi2, df)); ok = np.isfinite(p)
    V_full = np.asarray(r.cov_params()); names = list(r.params.index); out = []
    for o in ops:
        L = np.zeros(len(names)); L[names.index("airbus")] = 1
        nm = f"airbus:C(op)[T.{o}]"
        if nm in names: L[names.index(nm)] = 1
        est = float(L @ np.asarray(r.params)); se = float(np.sqrt(L @ V_full @ L))
        out.append(dict(isletmeci=o, IRR=np.exp(est), lo=np.exp(est - 1.96 * se), hi=np.exp(est + 1.96 * se)))
    if not ok or any(not np.isfinite(x["IRR"]) or not np.isfinite(x["lo"]) for x in out): return "BASARISIZ", "NaN/sonsuz", chi2, df, p, out
    return "TAMAM", res["yontem"], chi2, df, p, out

def karar(wald_p, ests):
    """ests: [dict(lo,hi)] ; Plan A karar ucgeni."""
    if not np.isfinite(wald_p) or len(ests) < 2: return "KARAR YOK (model basarisiz ya da <2 isletmeci)"
    non = any(a["hi"] < b["lo"] or b["hi"] < a["lo"] for i, a in enumerate(ests) for b in ests[i + 1:])
    tez = wald_p < 0.01 and non
    zit = tez and any(e["hi"] < 1 for e in ests) and any(e["lo"] > 1 for e in ests)
    if zit: return "Yon zitligi ayakta (tez ayakta)"
    if tez: return "Tez ayakta (yon zitligi yok)"
    return "Tez curudu: fark filo bilesimiyle aciklanabilir"

for SC in ["MERKEZ", "UST"]:
    P = load(SC); N = P[P.gen.isin([NG, CEO])].copy()
    rows, joint, kati, kar = [], [], [], []
    for oc in OUTC:
        use, okrows = [], []
        for code, nm in OPS.items():
            d0 = N[(N.op == code)]
            gens = d0.groupby("gen").w.sum().reindex([NG, CEO]).fillna(0)
            d = d0[d0.age5.notna()]
            k = d.groupby(["age5", "airbus"]).w.sum().unstack().reindex(columns=[0, 1]).fillna(0)
            ages = k[(k[0] >= 20) & (k[1] >= 20)].index.tolist()
            d = d[d.age5.isin(ages)]
            base = dict(senaryo=SC, sonuc=oc, isletmeci=code, ad=nm, NG_ky_tum=gens[NG], ceo_ky_tum=gens[CEO], yas_gruplari=",".join(ages),
                        n_satir=len(d), n_ucak=d.aircraft_id.nunique(), NG_ky=d[d.airbus == 0].w.sum(), ceo_ky=d[d.airbus == 1].w.sum())
            if code == "ASAA" and not (gens[NG] >= 30 and gens[CEO] >= 30 and len(ages) > 0):
                rows.append(dict(base, durum="DENENMEDI (Alaska kosulu saglanmadi: iki nesilde >=30 ucak-yili ve ortak yas)", IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, yontem="")); continue
            if len(ages) == 0:
                rows.append(dict(base, durum="BASARISIZ", yontem="ortak yas grubu yok (>=20 ucak-yili)", IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan)); continue
            res, r = run_nb("airbus + C(year)" + (" + C(age5)" if len(ages) > 1 else ""), d, oc)
            rows.append(dict(base, **res)); print(SC, oc, code, fmt(res), res["durum"], flush=True)
            if res["durum"] == "TAMAM": use.append(d); okrows.append(dict(isletmeci=code, lo=res["lo"], hi=res["hi"], IRR=res["IRR"]))
        # ortak model
        if len(use) >= 2:
            dj = pd.concat(use); du, y, chi2, df, wp, eff = int_model(dj, oc)
            joint.append(dict(senaryo=SC, sonuc=oc, isletmeciler=",".join(sorted(dj.op.unique())), n_satir=len(dj), durum=du, yontem=y, chi2=chi2, df=df, wald_p=wp,
                              **{f"ortak_{e['isletmeci']}_IRR": e["IRR"] for e in eff}))
            kar.append(dict(senaryo=SC, sonuc=oc, kaynak="ayri modeller + ortak Wald", wald_p=wp, karar=karar(wp, okrows) if du == "TAMAM" else "KARAR YOK (ortak model BASARISIZ)"))
            print(SC, oc, "ortak Wald p", wp, du, "->", kar[-1]["karar"], flush=True)
        else:
            joint.append(dict(senaryo=SC, sonuc=oc, durum="BASARISIZ", yontem="<2 basarili isletmeci modeli")); kar.append(dict(senaryo=SC, sonuc=oc, kaynak="ayri modeller + ortak Wald", wald_p=np.nan, karar="KARAR YOK"))
        # kati eslestirme + her isletmeciyi sirayla cikar
        sub, ops, rhs = strict_pair(P, NG, CEO)
        sets = [("tum", None)] + [(f"{o} cikarildi", o) for o in ops]
        for lab, o in sets:
            d = sub if o is None else sub[sub.op != o]
            ro = [x for x in ops if x != o]
            f = rhs if len(ro) > 1 else rhs.replace(" + C(op)", "")
            res, r = run_nb(f, d, oc)
            row = dict(senaryo=SC, sonuc=oc, cikarilan=lab, kalan_isletmeciler=",".join(ro), n_satir=len(d), n_ucak=d.aircraft_id.nunique(), formul=f, **res)
            if len(ro) >= 2:
                du, y, chi2, df, wp, eff = int_model(d, oc)
                row.update(etkilesim_durum=du, etkilesim_wald_p=wp, etkilesim_karar=karar(wp, eff) if du == "TAMAM" else "KARAR YOK (BASARISIZ)")
            kati.append(row); print(SC, oc, "kati", lab, fmt(res), res["durum"], row.get("etkilesim_karar", ""), flush=True)
    pd.DataFrame(rows).to_csv(f"{TAB}/z_A_isletmeci_{SC}.csv", index=False)
    pd.DataFrame(joint).to_csv(f"{TAB}/z_A_ortak_{SC}.csv", index=False)
    pd.DataFrame(kar).to_csv(f"{TAB}/z_A_karar_{SC}.csv", index=False)
    pd.DataFrame(kati).to_csv(f"{TAB}/z_A_kati_looo_{SC}.csv", index=False)
print("BITTI A")
