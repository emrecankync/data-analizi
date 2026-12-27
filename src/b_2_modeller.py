"""BTS plani, adim 2: A1-A4, orneklem gecisi, kabul testleri. Calistirma (cwd = yeni/): python -I -X utf8 src/b_2_modeller.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b_1_panel import *
from scipy import stats
F = "airbus + C(year) + C(op_grp) + C(age5)"
TRIO = {"DALA": "Delta", "CALA": "United", "AALA": "American"}
a1, gecis, a2, a2j, a3, a3j, a4, a4t, kar, kab = ([] for _ in range(10))

def strip(res): return {k: v for k, v in res.items() if k not in ("b", "se")}

def heterojen(R, sc, oc, etiket):
    """A2/A3: ayri D modelleri + airbus x isletmeci ortak Wald. R: isletmeci kosullari uygulanmis satirlar."""
    est = {}; use = []
    for op, d in R.items():
        rhs = "airbus + C(year)" + (" + C(age5)" if d.age5.nunique() > 1 else "")
        res, _ = fit(rhs, d, oc, "D")
        (a2 if etiket == "A2" else a3).append(dict(senaryo=sc, sonuc=oc, isletmeci=op, ad=TRIO[op], n_satir=len(d), n_ucak=d.aircraft_id.nunique(),
                                                  airbus_W=d[d.airbus == 1].W.sum(), boeing_W=d[d.airbus == 0].W.sum(), yas=",".join(sorted(d.age5.unique())), **strip(res)))
        if d.airbus.nunique() == 2: use.append(d)
        if res["durum"] == "TAMAM": est[op] = res
    j = dict(senaryo=sc, sonuc=oc, durum="DEGERLENDIRILEMEDI", chi2=np.nan, df=np.nan, wald_p=np.nan)
    if len(use) >= 2:
        d = pd.concat(use)
        res, r = fit("airbus * C(op) + C(year)" + (" + C(age5)" if d.age5.nunique() > 1 else ""), d, oc, "D")
        j.update(isletmeciler=",".join(sorted(d.op.unique())), n_satir=len(d), yontem=res["yontem"])
        if r is not None:
            idx = [i for i, n in enumerate(r.params.index) if n.startswith("airbus:")]
            b = np.asarray(r.params)[idx]; V = np.asarray(r.cov_params())[np.ix_(idx, idx)]
            chi2 = float(b @ np.linalg.solve(V, b)); j.update(durum="TAMAM", chi2=chi2, df=len(idx), wald_p=float(stats.chi2.sf(chi2, len(idx))))
    (a2j if etiket == "A2" else a3j).append(j)
    return est, j

def same_side(es):
    return all(e["hi"] < 1 for e in es) or all(e["lo"] > 1 for e in es)

for sc in ["UST", "MERKEZ"]:
    T = panel(sc); R = model_rows(T)
    dar = R[R.body == "Dar"].copy()
    # H ortak ornegi: blok toplami sifir/bos olan ay-satirlari disarida, satirlar yeniden kurulur
    Hm = T[(T.durum == "etkin") & (T.blk_bos == 0) & (T.block_min > 0)]
    hr = rows_from(T, Hm); hr = hr[hr.age5.notna() & (hr.body == "Dar")].copy()
    hr["op_grp"] = hr.op.map(dict(zip(R.op, R.op_grp)))
    kab.append(dict(senaryo=sc, test="H ortak orneginde dislanan etkin ucak-ay (Dar, blok bos)", deger=int(((T.durum == "etkin") & (T.body == "Dar") & ~((T.blk_bos == 0) & (T.block_min > 0))).sum()), gecti=None))
    # orneklem gecisi: ayni ucak-yillari, tum uygun aylar
    full = T[T.carrier_yil.notna() & (T.durum != "karantina") & (T.body == "Dar")].copy(); full["carrier"] = full.carrier_yil
    fr = rows_from(T, full); fr = fr[fr.age5.notna()].copy(); fr["op_grp"] = fr.op.map(dict(zip(R.op, R.op_grp)))
    for oc in OUTC:
        res = {}
        for lab, d, ex in [("W", dar, "W"), ("D", dar, "D"), ("M", dar, "M"), ("H_ortak", hr, "H"), ("D_H_ortak", hr, "D"), ("W_H_ortak", hr, "W")]:
            res[lab], _ = fit(F, d, oc, ex)
            a1.append(dict(senaryo=sc, sonuc=oc, payda=lab, n_satir=len(d), n_ucak=d.aircraft_id.nunique(), olay=int(d[oc].sum()), maruziyet=d[ex].sum(), **strip(res[lab])))
        chg = change(res["D"]["IRR"], res["W"]["IRR"])
        kar.append(dict(senaryo=sc, analiz="A1", sonuc=oc, deger=chg, karar=klas(chg), not_=f"IRR_W={res['W']['IRR']:.3f}, IRR_D={res['D']['IRR']:.3f}"))
        fres, _ = fit(F, fr, oc, "W")
        gecis.append(dict(senaryo=sc, sonuc=oc, IRR_W_tum_uygun_ay=fres["IRR"], lo=fres["lo"], hi=fres["hi"], IRR_W_etkin=res["W"]["IRR"], degisim_yuzde=change(res["W"]["IRR"], fres["IRR"]),
                          n_tum=len(fr), n_etkin=len(dar), olay_tum=int(fr[oc].sum()), olay_etkin=int(dar[oc].sum()), durum=fres["durum"]))
        # A2
        ests, j = heterojen({op: dar[dar.op == op] for op in TRIO}, sc, oc, "A2")
        if len(ests) == 3 and j["durum"] == "TAMAM":
            es = list(ests.values())
            opp = any(e["lo"] > 1 for e in es) and any(e["hi"] < 1 for e in es)
            k = "AYAKTA" if j["wald_p"] < 0.001 and opp else ("CURUDU" if same_side(es) and j["wald_p"] >= 0.05 else "ZAYIFLADI")
        else: k = "DEGERLENDIRILEMEDI"
        kar.append(dict(senaryo=sc, analiz="A2", sonuc=oc, deger=j["wald_p"], karar=k, not_="; ".join(f"{TRIO[o]} {e['IRR']:.3f} [{e['lo']:.3f}-{e['hi']:.3f}]" for o, e in ests.items())))
        # A3
        sets = {}
        for op in TRIO:
            d = dar[(dar.op == op) & dar.gen.isin(["B737 NG", "A320ceo ailesi"])]
            tot = d.groupby("airbus").W.sum()
            kk = d.groupby(["age5", "airbus"]).W.sum().unstack().reindex(columns=[0, 1]).fillna(0)
            ages = kk[(kk[0] >= 20) & (kk[1] >= 20)].index.tolist()
            if tot.get(0, 0) >= 30 and tot.get(1, 0) >= 30 and ages: sets[op] = d[d.age5.isin(ages)]
            else: a3.append(dict(senaryo=sc, sonuc=oc, isletmeci=op, ad=TRIO[op], n_satir=0, durum="KOSUL SAGLANMADI", yontem=f"NG W={tot.get(0,0):.1f}, ceo W={tot.get(1,0):.1f}, ortak yas={ages}"))
        ests, j = heterojen(sets, sc, oc, "A3")
        if "DALA" in ests and "CALA" in ests and j["durum"] == "TAMAM" and len(ests) == len(sets):
            d_, u = ests["DALA"], ests["CALA"]
            if d_["lo"] > 1 and u["hi"] < 1 and j["wald_p"] < 0.001: k = "AYAKTA"
            elif same_side([d_, u]) or (d_["hi"] < 1 and u["lo"] > 1): k = "CURUDU"
            else: k = "ZAYIFLADI"
        else: k = "DEGERLENDIRILEMEDI"
        kar.append(dict(senaryo=sc, analiz="A3", sonuc=oc, deger=j["wald_p"], karar=k, not_="; ".join(f"{TRIO[o]} {e['IRR']:.3f} [{e['lo']:.3f}-{e['hi']:.3f}]" for o, e in ests.items())))
        # A4: isletmeci jackknife (D modeli)
        full_res = res["D"]; ops = sorted(dar.op.unique()); bs = []
        for o_ in ops:
            r_, _ = fit(F, dar[dar.op != o_], oc, "D")
            a4t.append(dict(senaryo=sc, sonuc=oc, cikarilan=o_, op_W=dar[dar.op == o_].W.sum(), IRR=r_["IRR"], durum=r_["durum"], yontem=r_["yontem"]))
            bs.append(r_["b"])
        G = len(ops); bs = np.array(bs)
        row = dict(senaryo=sc, sonuc=oc, G=G, IRR=full_res["IRR"], eksik_tekrar=int(np.isnan(bs).sum()))
        if full_res["durum"] == "TAMAM" and not np.isnan(bs).any():
            se = np.sqrt((G - 1) / G * ((bs - full_res["b"]) ** 2).sum()); t = stats.t.ppf(0.975, G - 1)
            lo, hi = np.exp(full_res["b"] - t * se), np.exp(full_res["b"] + t * se); irr = np.exp(bs)
            both = (irr > 1).any() and (irr < 1).any(); inc = lo <= 1 <= hi
            k = "AYAKTA" if inc and both else ("CURUDU" if (not inc) and (not both) else "ZAYIFLADI")
            row.update(lo=lo, hi=hi, se_jk=se, cikarma_min=irr.min(), cikarma_max=irr.max(), durum="TAMAM")
        else: k = "DEGERLENDIRILEMEDI"; row.update(durum=k)
        a4.append(row); kar.append(dict(senaryo=sc, analiz="A4", sonuc=oc, deger=row.get("lo", np.nan), karar=k,
                                        not_=f"GA [{row.get('lo', np.nan):.3f}-{row.get('hi', np.nan):.3f}], cikarma {row.get('cikarma_min', np.nan):.3f}-{row.get('cikarma_max', np.nan):.3f}"))
        print(sc, oc, "tamam", flush=True)
    # ---------------- plan 8.1 kabul testleri
    act = T[T.durum == "etkin"]; allr = rows_from(T)
    st = pd.read_csv(f"{TAB}/b_eslesme_ozeti.csv").set_index("senaryo").loc[sc]
    HAM = os.path.exists(f"{OUT}/y_sdr_match.parquet")   # raw-data checks are skipped if the matched SDR file is absent
    K = sdr_events() if HAM else None
    def t_(ad, v, ok): kab.append(dict(senaryo=sc, test=ad, deger=v, gecti=bool(ok)))
    v = int(T.duplicated(["aircraft_id", "ym"]).sum() + (T.gun > pd.PeriodIndex(T.ym, freq="M").days_in_month).sum()); t_("mukerrer ucak-gun", v, v == 0)
    v = int((allr.groupby(["aircraft_id", "year"]).W.sum() > 1 + 1e-9).sum()); t_("ucak-yil W > 1", v, v == 0)
    if HAM: v = int(K.OperatorControlNumber.duplicated().sum()); t_("cogaltilmis SDR (kimlik)", v, v == 0)
    for c in ["n_all"] + OUTC:
        v = int(allr[c].sum() - act[c].sum()); t_(f"model satiri - etkin ay {c} farki", v, v == 0)
        if not HAM: continue
        ev = K.merge(act[["aircraft_id", "ym"]].assign(ym=lambda z: pd.PeriodIndex(z.ym, freq="M")), on=["aircraft_id", "ym"])
        v = int(ev[c].sum() - act[c].sum()); t_(f"olay tablosu - panel {c} farki", v, v == 0)
    v = int(((T.gun < 0) | (T.D < 0) | (T.block_min < 0)).sum()); t_("negatif maruziyet", v, v == 0)
    v = int((T.diverted > T.D).sum()); t_("divert > kalkis (ucak-ay)", v, v == 0)
    v = float(st.bts_ucus - st.karantina_ucus - st.eslesmeyen_ucus - act.D.sum()); t_("eslestirme kaynakli ucus sayim farki", v, v == 0)
    v = float(act.D.sum() - allr.D.sum()); t_("ay paneli - model satiri ucus farki", v, v == 0)
    # A1 kimlikleri: W ve D ayni data frame (dar); offset pozitifligi ayrica sinanir
    v = int(((dar.W <= 0) | (dar.D <= 0) | (dar.M <= 0)).sum()); t_("A1 satirlarinda sifir maruziyet (W/D/M)", v, v == 0)
    ids = [(r["n_satir"], r["olay"]) for r in a1 if r["senaryo"] == sc and r["payda"] in ("W", "D", "M") and r["sonuc"] == "n_disr"]
    t_("A1 W/D/M satir ve olay toplami birebir (farkli kombinasyon sayisi)", len(set(ids)), len(set(ids)) == 1)

for name, rows in [("a1", a1), ("a1_gecis", gecis), ("a2_isletmeci", a2), ("a2_ortak", a2j), ("a3_isletmeci", a3), ("a3_ortak", a3j),
                   ("a4_jackknife", a4), ("a4_tekrarlar", a4t), ("kararlar_a1_a4", kar), ("kabul_testleri", kab)]:
    pd.DataFrame(rows).to_csv(f"{TAB}/b_{name}.csv", index=False)
pd.set_option("display.width", 250)
for name, rows in [("A1", a1), ("GECIS", gecis), ("A2", a2), ("A2j", a2j), ("A3", a3), ("A3j", a3j), ("A4", a4), ("KARAR", kar), ("KABUL", kab)]:
    print("=====", name); print(pd.DataFrame(rows).to_string())
