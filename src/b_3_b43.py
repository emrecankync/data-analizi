"""BTS plani, adim 3: A5 (B-43 envanteri) ve plan 6 (bagimsiz isletmeci dogrulamasi).
Calistirma (cwd = yeni/): python -I -X utf8 src/b_3_b43.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b_1_panel import *
F = "airbus + C(year) + C(op_grp) + C(age5)"

def serkey(s):
    return s.fillna("").astype(str).str.upper().str.replace(r"[^A-Z0-9]", "", regex=True).str.lstrip("0")

def b43_match(sc):
    """Panel ucak-yili (2020-2025) x B-43 (yil, tescil, OPERATING_STATUS=Y); seri/uretici uyusmazligi karantina."""
    k = pd.read_csv(f"{TAB}/y_kayit_arali_{sc}.csv", dtype={"tl": str, "aircraft_id": str}, parse_dates=["start", "end"])
    k = k[k.dislan.isna()].copy(); k["tl"] = norm_tl(k.tl)
    cand = []
    for y in range(2020, 2026):
        g = k[(k.start <= pd.Timestamp(f"{y}-12-31")) & (k.end >= pd.Timestamp(f"{y}-01-01"))][["aircraft_id", "tl"]].drop_duplicates()
        cand.append(g.assign(year=y))
    cand = pd.concat(cand)
    b = pd.read_parquet(f"{BTS}/b43.parquet")
    b = b[b.TAIL_NUMBER.notna()].copy(); b["year"] = b.YEAR.astype(int); b["tl"] = norm_tl(b.TAIL_NUMBER)
    b = b[b.year.between(2020, 2025) & (b.OPERATING_STATUS.str.strip().str.upper() == "Y")]
    m = cand.merge(b[["tl", "year", "CARRIER", "SERIAL_NUMBER", "MANUFACTURER", "ACQUISITION_DATE"]], on=["tl", "year"])
    mfr = m.aircraft_id.str.split("|").str[0]; ser = serkey(m.aircraft_id.str.split("|").str[-1])
    bser = serkey(m.SERIAL_NUMBER)
    dg, bdg = ser.str.replace(r"\D", "", regex=True), bser.str.replace(r"\D", "", regex=True)
    m["seri_ok"] = (ser == bser) | ((dg.str.len() >= 3) & (dg == bdg))
    bm = m.MANUFACTURER.fillna("").str.upper()
    m["mfr_ok"] = np.where(mfr == "Airbus", bm.str.contains("AIRBUS"), bm.str.contains("BOEING"))
    ok = m[m.seri_ok & m.mfr_ok].copy()
    ok["acq"] = pd.to_datetime(ok.ACQUISITION_DATE, format="%m/%d/%Y %I:%M:%S %p", errors="coerce")
    ncar = ok.groupby(["aircraft_id", "year"]).CARRIER.nunique()
    ok = ok.sort_values(["acq", "CARRIER"], na_position="first").drop_duplicates(["aircraft_id", "year"], keep="last")
    keys_ok = set(zip(ok.aircraft_id, ok.year))
    bad = m[~pd.Series(list(zip(m.aircraft_id, m.year)), index=m.index).isin(keys_ok)].drop_duplicates(["aircraft_id", "year"])
    st = dict(senaryo=sc, eslesen_ucak_yil=len(ok), karantina_ucak_yil=len(bad), karantina_seri=int((~bad.seri_ok).sum()), karantina_uretici=int((~bad.mfr_ok).sum()),
              cok_tasiyicili_ucak_yil=int((ncar > 1).sum()))
    return ok[["aircraft_id", "year", "CARRIER"]].rename(columns={"CARRIER": "b43"}), st, bad

# ---------------------------------------------------------------- A5
match, stat, bad = b43_match("UST")
bad[["aircraft_id", "year", "tl", "CARRIER", "SERIAL_NUMBER", "MANUFACTURER", "seri_ok", "mfr_ok"]].to_csv(f"{TAB}/b_a5_karantina.csv", index=False)
P = pd.read_parquet(f"{OUT}/y_panel_UST.parquet"); P = P[P.year.between(2020, 2025)].copy()
P["W"] = P.w; P["n_fail"] = P.n_fail.astype(int)
P = P.merge(match, on=["aircraft_id", "year"], how="left")
rows, kar = [], []
def grp(d, col, thr=30):
    k = d.groupby(col).W.sum(); d["op_grp"] = np.where(d[col].map(k) >= thr, d[col], "DIGER"); return d
def run(etiket, d, oc):
    res, _ = fit(F, d, oc, "W")
    rows.append(dict(model=etiket, sonuc=oc, n_satir=len(d), n_ucak=d.aircraft_id.nunique(), airbus_W=d[d.airbus == 1].W.sum(), boeing_W=d[d.airbus == 0].W.sum(),
                     olay=int(d[oc].sum()), **{k: v for k, v in res.items() if k not in ("b", "se")}))
    print(etiket, oc, res["IRR"], res["durum"], flush=True)
    return res
# genis govde: isletmeci = B-43 CARRIER (birincil); panel ataması (duyarlilik)
B = grp(P[P.b43.notna() & P.age5.notna()].copy(), "b43")
Pn = grp(P[P.b43.notna() & P.age5.notna() & (P.op != "UNKNOWN")].copy(), "op")
for etiket, d, dl in [("genis, B-43 isletmeci", B[B.body == "Genis"], ("b43", "DL")), ("genis, panel isletmeci (duyarlilik)", Pn[Pn.body == "Genis"], ("op", "DALA"))]:
    for oc in OUTC:
        a = run(etiket + " - tum", d, oc); b = run(etiket + " - Delta cikarildi", d[d[dl[0]] != dl[1]], oc)
        chg = change(b["IRR"], a["IRR"])
        if not np.isfinite(chg): k = "DEGERLENDIRILEMEDI"
        elif chg > 13.0 and b["lo"] <= 1 <= b["hi"]: k = "AYAKTA"
        elif chg <= 4.1 and ((a["hi"] < 1 and b["hi"] < 1) or (a["lo"] > 1 and b["lo"] > 1)): k = "CURUDU"
        else: k = "ZAYIFLADI"
        kar.append(dict(senaryo="UST", analiz="A5 genis " + ("(birincil, n_fail karar)" if "B-43" in etiket and oc == "n_fail" else "(ek)"), sonuc=oc, deger=chg, karar=k,
                        not_=f"{etiket}: tum {a['IRR']:.3f} [{a['lo']:.3f}-{a['hi']:.3f}], Delta'siz {b['IRR']:.3f} [{b['lo']:.3f}-{b['hi']:.3f}]"))
# kargo: ayni (panel) isletmeci atamasiyla envanter kisiti oncesi / sonrasi
C = grp(P[(P.role == "Kargo/Diger") & (P.op != "UNKNOWN") & P.age5.notna()].copy(), "op")
for etiket, d in [("kargo (tum govde)", C), ("kargo genis govde", C[C.body == "Genis"])]:
    for oc in OUTC:
        a = run(etiket + " - tum UST", d, oc); b = run(etiket + " - B-43 kisitli", d[d.b43.notna()], oc)
        chg = change(b["IRR"], a["IRR"])
        kar.append(dict(senaryo="UST", analiz="A5 " + etiket, sonuc=oc, deger=chg, karar=klas(chg), not_=f"once {a['IRR']:.3f} [{a['lo']:.3f}-{a['hi']:.3f}], sonra {b['IRR']:.3f} [{b['lo']:.3f}-{b['hi']:.3f}]"))
pd.DataFrame(rows).to_csv(f"{TAB}/b_a5_modeller.csv", index=False)
pd.DataFrame(kar).to_csv(f"{TAB}/b_kararlar_a5.csv", index=False)

# ---------------------------------------------------------------- plan 6
pd.DataFrame([dict(kaynak="On-Time", kod=a, sdr_designator=b) for a, b in OT_MAP.items()] + [dict(kaynak="B-43", kod=a, sdr_designator=b) for a, b in B43_MAP.items()]).to_csv(f"{TAB}/b_isletmeci_kod_esleme.csv", index=False)
dog, karis, unk, stats_ = [], [], [], [stat]
for sc in ["UST", "MERKEZ"]:
    Q = pd.read_parquet(f"{OUT}/y_panel_{sc}.parquet", columns=["aircraft_id", "year", "w", "op", "op_kaynak", "n_all"])
    T = panel(sc)
    ot = T[T.carrier_yil.notna()][["aircraft_id", "year", "carrier_yil"]].drop_duplicates(["aircraft_id", "year"]).rename(columns={"carrier_yil": "kod"})
    bm, st, _ = b43_match(sc)
    if sc == "MERKEZ": stats_.append(st)
    for kaynak, ext, mp, yrs in [("On-Time", ot, OT_MAP, (2020, 2026)), ("B-43", bm.rename(columns={"b43": "kod"}), B43_MAP, (2020, 2025))]:
        x = Q[Q.year.between(*yrs)].merge(ext, on=["aircraft_id", "year"], how="left")
        x["sdr_var"] = np.where(x.n_all > 0, "SDR var", "SDR yok"); x["yeni"] = x.kod.map(mp)
        cuts = [("tum", "tum", x)] + [(k, "tum", g) for k, g in x.groupby("op_kaynak")] + [("tum", s, g) for s, g in x.groupby("sdr_var")] + [(k, s, g) for (k, s), g in x.groupby(["op_kaynak", "sdr_var"])]
        for kad, sv, g in cuts:
            e = g[g.kod.notna()]; m_ = e[e.yeni.notna() & (e.op != "UNKNOWN")]
            dog.append(dict(senaryo=sc, kaynak=kaynak, kademe=kad, sdr=sv, ucak_yil=len(g), dis_kaynakta=len(e), kapsam_pct=100 * len(e) / len(g),
                            esleme_kodu_yok=int(e.yeni.isna().sum()), karsilastirilan=len(m_), dogru=int((m_.op == m_.yeni).sum()),
                            dogru_pct=100 * (m_.op == m_.yeni).mean() if len(m_) else np.nan))
        e = x[x.kod.notna()].copy(); e["dis"] = e.yeni.fillna("eslemesiz:" + e.kod)
        karis.append(e.groupby(["op_kaynak", "sdr_var", "op", "dis"]).size().rename("ucak_yil").reset_index().assign(senaryo=sc, kaynak=kaynak))
        u = x[x.op == "UNKNOWN"]
        unk.append(dict(senaryo=sc, kaynak=kaynak, unknown_ucak_yil=len(u), cozulen=int(u.kod.notna().sum()), pay_pct=100 * u.kod.notna().mean(),
                        unknown_W=u.w.sum(), cozulen_W=u[u.kod.notna()].w.sum(), pay_W_pct=100 * u[u.kod.notna()].w.sum() / u.w.sum()))
pd.DataFrame(dog).to_csv(f"{TAB}/b_atama_dogrulama.csv", index=False)
pd.concat(karis).to_csv(f"{TAB}/b_atama_karisiklik.csv", index=False)
pd.DataFrame(unk).to_csv(f"{TAB}/b_atama_unknown.csv", index=False)
pd.DataFrame(stats_).to_csv(f"{TAB}/b_b43_eslesme.csv", index=False)
pd.set_option("display.width", 250)
for n in ["b43_eslesme", "a5_modeller", "kararlar_a5", "atama_unknown"]:
    print("=====", n); print(pd.read_csv(f"{TAB}/b_{n}.csv").to_string())
d = pd.DataFrame(dog); print(d[(d.senaryo == "UST")].round(2).to_string())
k = pd.concat(karis); k = k[(k.senaryo == "UST") & (k.op != "UNKNOWN") & (k.op != k.dis)]
print(k.groupby(["kaynak", "op", "dis"]).ucak_yil.sum().sort_values(ascending=False).head(25))
