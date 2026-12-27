"""YENI ADIM 4 - FAA kayitlarindan uc senaryolu panel (ALT / MERKEZ / UST), SDR sonradan left join.
Cikti: data/processed/y_panel_<SENARYO>.parquet, results/tables/isletmeci_esleme.csv, y_panel_dislanan.csv"""
import re, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model_map import PAX_OPERATORS  # noqa
OUT, TAB = "data/processed", "results/tables"
W0, W1 = pd.Timestamp("2020-01-01"), pd.Timestamp("2026-09-15")
YDAYS = {y: (pd.Timestamp(f"{y}-12-31") - pd.Timestamp(f"{y}-01-01")).days + 1 for y in range(2020, 2027)}

def build_panel(R, firstsdr, scen):
    """R: kayit tablosu (rid, aircraft_id, ust_start, end, cert, awd, jan1,...); firstsdr: rid -> ilk eslesen SDR tarihi.
    Dondurur: (kayit aralik tablosu, gun tablosu aircraft x year), dislanan kayitlar"""
    r = R.copy(); r["first_sdr"] = r.rid.map(firstsdr)
    cert_ok = r.cert.notna() & ~r.flag_iptal_oncesi & (r.cert <= r.end)
    awd_ok = r.awd.notna() & (r.awd <= r.end) & (r.jan1.isna() | (r.awd >= r.jan1))
    if scen == "UST":
        st = r.ust_start.copy()
    else:
        c = [r.cert.where(cert_ok), r.first_sdr]
        if scen == "MERKEZ": c.append(r.awd.where(awd_ok))
        st = pd.concat(c, axis=1).min(axis=1)
        st = pd.to_datetime(st)
        st = pd.concat([st, r.ust_start], axis=1).max(axis=1).where(st.notna())   # UST'nin onune gecmesin
    r["start"] = st
    r["dislan"] = np.select([r.end.isna(), r.end < W0, r.start.isna() & r.flag_iptal_oncesi, r.start.isna(), r.start > r.end],
                            ["iptal_tarihi_yok", "pencere_oncesi_bitti(analiz disi, sorun degil)", "iptal_sertifikadan_once_baska_tarih_yok",
                             "baslangic_tarihi_eksik", "baslangic_bitisten_sonra"], "")
    return r

def day_table(r):
    rows = []
    for aid, g in r[r.dislan == ""].groupby("aircraft_id"):
        iv = sorted((max(a, W0), min(b, W1), rid) for a, b, rid in zip(g.start, g.end, g.rid))
        iv = [x for x in iv if x[0] <= x[1]]
        # birlesik gun kumesi: yil bazinda
        for y in range(2020, 2027):
            ys, ye = pd.Timestamp(f"{y}-01-01"), min(pd.Timestamp(f"{y}-12-31"), W1)
            seg = sorted((max(a, ys), min(b, ye), rid) for a, b, rid in iv if max(a, ys) <= min(b, ye))
            if not seg: continue
            merged = []
            for a, b, rid in seg:
                if merged and a <= merged[-1][1] + pd.Timedelta(days=1): merged[-1][1] = max(merged[-1][1], b)
                else: merged.append([a, b])
            days = sum((b - a).days + 1 for a, b in merged)
            per = {}
            for a, b, rid in seg: per[rid] = per.get(rid, 0) + (b - a).days + 1
            rows.append((aid, y, days, max(per, key=per.get)))
    return pd.DataFrame(rows, columns=["aircraft_id", "year", "days", "rid_dom"])

OWNER = [  # (regex, designator, aciklama)
 (r"^AMERICAN AIRLINES", "AALA", "American"), (r"^DELTA AIR", "DALA", "Delta"), (r"^UNITED AIRLINES", "CALA", "United"),
 (r"^SOUTHWEST AIRLINE", "SWAA", "Southwest"), (r"^ALASKA AIRLINES", "ASAA", "Alaska"), (r"^JETBLUE AIRWAYS", "YENA", "JetBlue"),
 (r"^SPIRIT AIRLINES", "GTIA", "Spirit"), (r"^HAWAIIAN AIRLINES", "HALA", "Hawaiian"), (r"^ALLEGIANT AIR", "WX0A", "Allegiant"),
 (r"^SUN COUNTRY", "SCNA", "Sun Country"), (r"^FRONTIER AIRLINES", "F3LA", "Frontier"), (r"^FEDERAL EXPRESS", "FDEA", "FedEx"),
 (r"^UNITED PARCEL SERVICE", "IPXA", "UPS"), (r"^ATLAS AIR INC", "UIEA", "Atlas"), (r"^KALITTA AIR LLC", "KCSA", "Kalitta Air"),
 (r"^KALITTA CHARTERS II", "K11A", "Kalitta Charters"), (r"^ABX AIR", "ABXA", "ABX"),
 (r"^AIR TRANSPORT INTERNATIONAL", "", "ATI (FAA dosyasinda bu ada kayit yok; SDR kodu dogrulanamadi)")]
def owner_op(name):
    if not isinstance(name, str): return None
    n = name.strip().upper()
    for rx, code, _ in OWNER:
        if code and re.match(rx, n): return code
    return None

if __name__ == "__main__":
    R = pd.read_parquet(f"{OUT}/y_rec_int.parquet"); A = pd.read_parquet(f"{OUT}/y_faa_air.parquet").set_index("aircraft_id")
    M = pd.read_parquet(f"{OUT}/y_sdr_match.parquet"); K = M[M.kabul].copy()
    K["ata_fail"] = K.ata_group.isin(["Sistemler (21-46)", "Motor/APU (49,71-80)"])
    firstsdr = K.groupby("rid").date.min()
    # SDR'den: ucak-yil olay sayilari, baskin isletmeci, saat bilgisi
    K["rid"] = K.rid.astype(int)
    cnt = K.groupby(["aircraft_id", "year"]).agg(n_all=("date", "size"), n_oper=("operational", "sum"), n_disr=("disruptive", "sum"), n_fail=("ata_fail", "sum")).reset_index()
    opy = (K[K.operator.notna()].groupby(["aircraft_id", "year"]).operator.agg(lambda s: s.value_counts().index[0]).rename("op_sdr").reset_index())
    # eski saat-tabanli yas icin (ARA): ucak basina kullanim ve referans toplam saat
    def slope(g, col):
        g = g[[col, "date"]].dropna()
        if len(g) < 2: return np.nan
        if (g.date.max() - g.date.min()).days < 180: return np.nan
        x = (g.date - g.date.min()).dt.days.values / 365.25; y = g[col].values
        o = np.argsort(x); x, y = x[o], y[o]
        if len(x) > 60:
            sel = np.linspace(0, len(x) - 1, 60).astype(int); x, y = x[sel], y[sel]
        i, j = np.triu_indices(len(x), 1); dx = x[j] - x[i]; ok = dx > 0.25
        return float(np.median((y[j] - y[i])[ok] / dx[ok])) if ok.sum() else np.nan
    util = K.groupby("aircraft_id").apply(lambda g: slope(g, "tt"), include_groups=False).rename("util_h")
    util[(util < 200) | (util > 6000)] = np.nan
    kt = K.dropna(subset=["tt"])
    ref = kt.groupby("aircraft_id").agg(ref_tt=("tt", "median"), ref_date=("date", lambda s: s.sort_values().iloc[len(s) // 2]))
    own_chk = []; ayri = []
    for scen in ["ALT", "MERKEZ", "UST"]:
        r = build_panel(R, firstsdr, scen)
        r[["rid", "aircraft_id", "tl", "src", "start", "end", "dislan"]].to_csv(f"{TAB}/y_kayit_arali_{scen}.csv", index=False)
        dl = r[(r.dislan != "") & ~r.dislan.str.startswith("pencere_oncesi")]; r.loc[r.dislan.str.startswith("pencere_oncesi"), "dislan"] = "PRE"
        dt = day_table(r.assign(dislan=np.where(r.dislan == "PRE", "", r.dislan)))
        dt["w"] = dt.days / dt.year.map(YDAYS)
        P = dt.merge(cnt, on=["aircraft_id", "year"], how="left")
        for c in ["n_all", "n_oper", "n_disr", "n_fail"]: P[c] = P[c].fillna(0).astype(int)
        a = A.reset_index()[["aircraft_id", "mfr", "gen", "body", "family", "ym", "ym_celiski"]]
        P = P.merge(a, on="aircraft_id", how="left")
        P["cal_age"] = P.year - P.ym
        P.loc[P.ym_celiski.fillna(False) | (P.cal_age < 0), "cal_age"] = np.nan
        P["age5"] = pd.cut(P.cal_age, [-1, 4, 9, 14, 19, 24, 1000], labels=["0-4", "5-9", "10-14", "15-19", "20-24", "25+"]).astype(object)
        # isletmeci
        P = P.merge(opy, on=["aircraft_id", "year"], how="left")
        P["op"] = P.op_sdr; P["op_kaynak"] = np.where(P.op.notna(), "sdr_yil", "")
        recname = R.set_index("rid").name
        P["owner_op"] = P.rid_dom.map(recname).map(owner_op)
        P = P.sort_values(["aircraft_id", "year"]).reset_index(drop=True)
        # en yakin yil (ayni tescil donemi = ayni baskin kayit)
        has = P[P.op_sdr.notna()][["aircraft_id", "rid_dom", "year", "op_sdr"]]
        grp = {k: g for k, g in has.groupby(["aircraft_id", "rid_dom"])}
        miss = P.index[P.op.isna()]
        for i in miss:
            g = grp.get((P.at[i, "aircraft_id"], P.at[i, "rid_dom"]))
            if g is not None:
                d = (g.year - P.at[i, "year"]).abs(); j = d.sort_values(kind="stable").index[0]
                P.at[i, "op"] = g.at[j, "op_sdr"]; P.at[i, "op_kaynak"] = "sdr_yakin_yil"
        m2 = P.op.isna() & P.owner_op.notna(); P.loc[m2, "op"] = P.owner_op[m2]; P.loc[m2, "op_kaynak"] = "sahip_adi"
        P["op"] = P.op.fillna("UNKNOWN"); P.loc[P.op == "UNKNOWN", "op_kaynak"] = "bilinmiyor"
        P["role"] = np.where(P.op.isin(PAX_OPERATORS), "Yolcu", "Kargo/Diger")
        # sahip adi eslemesi dogrulama (SDR operatoru ile ayni mi)
        chk = P[P.owner_op.notna() & P.op_sdr.notna()]
        own_chk.append((scen, len(chk), int((chk.owner_op == chk.op_sdr).sum())))
        # ARA: eski saat tabanli yas
        P = P.merge(ref, left_on="aircraft_id", right_index=True, how="left").merge(util, left_on="aircraft_id", right_index=True, how="left")
        med_og = P.groupby(["op", "gen"]).util_h.transform("median"); med_g = P.groupby("gen").util_h.transform("median")
        P["util_h"] = P.util_h.fillna(med_og).fillna(med_g)
        mid = pd.to_datetime(P.year.astype(str) + "-07-01")
        P["age_tt"] = (P.ref_tt + (mid - P.ref_date).dt.days / 365.25 * P.util_h).clip(lower=0)
        P["age_bin_old"] = pd.cut(P.age_tt, [-1, 10_000, 25_000, 40_000, 60_000, 1e9], labels=["<10k", "10-25k", "25-40k", "40-60k", ">60k"]).astype(object)
        P["airbus"] = (P.mfr == "Airbus").astype(int); P["log_w"] = np.log(P.w)
        P["body_tr"] = P.body
        P.to_parquet(f"{OUT}/y_panel_{scen}.parquet", index=False)
        n_in_panel = int(P.n_all.sum()); n_acc = len(K)
        rel = r[r.end.notna() & (r.end >= W0)]
        ay = dict(senaryo=scen, kayit_pencereyle_ortusen=len(rel), iptal_sertifikadan_once=int(rel.flag_iptal_oncesi.sum()),
                  iptal_sert_once_dislanan=int((rel.flag_iptal_oncesi & (rel.dislan != "")).sum()), sertifika_tarihi_yok=int(rel.flag_cert_yok.sum()),
                  sertifika_yok_dislanan=int((rel.flag_cert_yok & (rel.dislan != "")).sum()), iptal_tarihi_yok=int(r.flag_end_yok.sum()),
                  uretim_yili_yok_kayit=int(rel.ym_bilinmiyor.sum()), dislanan_toplam=int((rel.dislan != "").sum()))
        ayri.append(ay)
        dl.groupby("dislan").size().rename("kayit").reset_index().assign(senaryo=scen).to_csv(f"{TAB}/y_panel_dislanan_{scen}.csv", index=False)
        print(scen, "panel satir", len(P), "ucak", P.aircraft_id.nunique(), "ucak-yil", round(P.w.sum(), 1), "SDR panelde", n_in_panel, "/", n_acc,
              dict(dl.dislan.value_counts()), "ym_yok_ucak_yil", int(P.cal_age.isna().sum()))
    pd.DataFrame(ayri).to_csv(f"{TAB}/y_ayri_sayilan_kayitlar.csv", index=False); print(pd.DataFrame(ayri).T)
    # isletmeci esleme tablosu
    rows = []
    P = pd.read_parquet(f"{OUT}/y_panel_MERKEZ.parquet")
    for rx, code, nm in OWNER:
        sub = P[P.owner_op == code] if code else P.iloc[0:0]
        sd = sub[sub.op_sdr.notna()]
        rows.append(dict(sahip_adi_deseni=rx, havayolu=nm, OperatorDesignator=code, eslesen_ucak_yil=len(sub),
                         sdr_olan_ucak_yil=len(sd), sdr_operatoru_ayni=int((sd.op_sdr == code).sum())))
    pd.DataFrame(rows).to_csv(f"{TAB}/isletmeci_esleme.csv", index=False)
    print(pd.DataFrame(rows).to_string()); print(own_chk)
