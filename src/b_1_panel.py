"""BTS plani, adim 1: ucak x ay paneli (UST birincil, MERKEZ duyarlilik) + plan 3.4 + ortak yardimcilar.
Calistirma (cwd = yeni/): python -I -X utf8 src/b_1_panel.py"""
import os, sys, warnings
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
warnings.filterwarnings("ignore")
OUT, TAB, BTS = "data/processed", "results/tables", "../bts"
W0, W1 = pd.Timestamp("2020-01-01"), pd.Timestamp("2026-08-31")   # plan 2.1: Eylul 2026 tamamen disarida
OUTC = ["n_disr", "n_fail"]
# Plan 6.1: kod esleme tablosu (SDR sonuclariyla karsilastirmadan once donduruldu)
OT_MAP = {"AA": "AALA", "DL": "DALA", "UA": "CALA", "WN": "SWAA", "AS": "ASAA", "B6": "YENA", "NK": "GTIA", "HA": "HALA", "G4": "WX0A", "F9": "F3LA"}
B43_MAP = dict(OT_MAP, **{"FX": "FDEA", "5X": "IPXA", "5Y": "UIEA", "KAQ": "KCSA", "ABX": "ABXA", "SY": "SCNA", "KLQ": "K11A"})
SCALE = {"W": 1.0, "D": 1000.0, "H": 1000.0, "M": 1.0}   # sayisal olcek; yalniz sabit terimi kaydirir, IRR degismez

def norm_tl(s):
    return s.astype(str).str.strip().str.upper().str.replace(r"^N", "", regex=True)

# ---------------------------------------------------------------- model
def fit(formula, d, oc, expo="W"):
    """NB2, offset log(maruziyet), aircraft_id kumeli SE. Plan 8.2 / 8.3."""
    bad = dict(IRR=np.nan, lo=np.nan, hi=np.nan, p=np.nan, b=np.nan, se=np.nan, durum="DEGERLENDIRILEMEDI")
    if d.airbus.nunique() < 2 or len(d) < 100:
        return dict(bad, yontem=f"yetersiz veri (satir={len(d)}, uretici={d.airbus.nunique()})"), None
    d = d.copy(); d["off"] = np.log(d[expo] / SCALE[expo]); grp = pd.factorize(d.aircraft_id)[0]
    last = []
    try:
        m = smf.negativebinomial(f"{oc} ~ {formula}", data=d, offset=d["off"])
        pz = smf.poisson(f"{oc} ~ {formula}", data=d, offset=d["off"]).fit(disp=0, method="newton", maxiter=100)
        start = np.r_[np.asarray(pz.params, float), 0.5]
    except Exception as ex: return dict(bad, yontem=str(ex)[:80]), None
    # Sira: varsayilan BFGS; gecersizse Poisson baslangicli BFGS 500, Newton 500, Nelder-Mead 3000 (plan 8.2 sirasi)
    for meth, it, sp, lab in (("bfgs", 500, None, "bfgs"), ("bfgs", 500, start, "bfgs+start"), ("newton", 500, start, "newton+start"), ("nm", 3000, start, "nm+start")):
        try:
            r = m.fit(disp=0, method=meth, maxiter=it, start_params=sp, cov_type="cluster", cov_kwds={"groups": grp})
            pv, se = np.asarray(r.params, float), np.asarray(r.bse, float)
            # sahte yakinsama denetimi: alpha->0 sinirinda BFGS "yakinsadi" diyebiliyor; alpha ve skor (ortalama) ayrica sinanir
            alpha = pv[-1]; skor = np.abs(r.model.score(pv)).max() / len(d) if alpha > 1e-6 else np.inf
        except Exception as ex: last.append(f"{lab}: {str(ex)[:50]}"); continue
        conv = bool(r.mle_retvals.get("converged", False))
        if conv and np.isfinite(pv).all() and np.isfinite(se).all() and (se > 0).all() and skor < 1e-3:
            b, s = float(r.params["airbus"]), float(r.bse["airbus"])
            return dict(IRR=np.exp(b), lo=np.exp(b - 1.96 * s), hi=np.exp(b + 1.96 * s), p=float(r.pvalues["airbus"]), b=b, se=s, durum="TAMAM", yontem=lab), r
        last.append(f"{lab}: yakinsama={conv}, alpha={alpha:.2e}, skor={skor:.1e}")
    return dict(bad, yontem="; ".join(last)), None

def klas(chg):
    """Plan 5.1 esikleri."""
    if not np.isfinite(chg): return "DEGERLENDIRILEMEDI"
    return "AYAKTA" if chg <= 4.1 else ("ZAYIFLADI" if chg <= 13.0 else "CURUDU")

def change(a, b):
    return 100 * abs(a / b - 1)

# ---------------------------------------------------------------- panel
def month_frame(sc):
    """Ucak x ay: gecerli tescil gunu ve o aydaki (tescil, aircraft_id) ciftleri."""
    k = pd.read_csv(f"{TAB}/y_kayit_arali_{sc}.csv", dtype={"tl": str, "aircraft_id": str}, parse_dates=["start", "end"])
    k = k[k.dislan.isna()].copy()
    k["a"] = k.start.clip(lower=W0); k["z"] = k.end.clip(upper=W1); k = k[k.a <= k.z]
    k["tl"] = norm_tl(k.tl)
    k["ym"] = [pd.period_range(a, z, freq="M") for a, z in zip(k.a, k.z)]
    e = k[["aircraft_id", "tl", "a", "z", "ym"]].explode("ym", ignore_index=True)
    e["ym"] = pd.PeriodIndex(e.ym, freq="M")
    e["a"] = np.maximum(e.a.values, e.ym.dt.start_time.values)
    e["z"] = np.minimum(e.z.values, e.ym.dt.end_time.dt.normalize().values)
    e = e.sort_values(["aircraft_id", "ym", "a", "z"]).reset_index(drop=True)
    g = e.groupby(["aircraft_id", "ym"])
    prev = g.z.cummax().groupby([e.aircraft_id, e.ym]).shift()
    st = e.a.where(prev.isna() | (e.a > prev), prev + pd.Timedelta(days=1))
    e["gun"] = ((e.z - st).dt.days + 1).clip(lower=0)          # ayni ayda cakisan araliklar bir kez sayilir
    days = e.groupby(["aircraft_id", "ym"], as_index=False).gun.sum()
    pairs = e[["tl", "ym", "aircraft_id"]].drop_duplicates()
    return days, pairs

def load_bts():
    o = pd.read_parquet(f"{BTS}/ontime_ay.parquet")
    o["ym"] = pd.PeriodIndex.from_fields(year=o.Year, month=o.Month, freq="M")
    o = o[(o.ym >= pd.Period("2020-01", "M")) & (o.ym <= pd.Period("2026-08", "M"))].copy()
    o["blk_bos"] = ((o.flights > 0) & ~(o.block_min > 0)).astype(int)
    return o.groupby(["tl", "ym", "Reporting_Airline"], as_index=False)[["flights", "diverted", "block_min", "blk_bos"]].sum()

def sdr_events():
    M = pd.read_parquet(f"{OUT}/y_sdr_match.parquet")
    K = M[M.kabul & (M.date >= W0) & (M.date <= W1)].copy()
    K["ym"] = K.date.dt.to_period("M")
    K["n_fail"] = (~K.ata_group.str.startswith("Yap")).astype(int)    # y4_panel.py: Sistemler + Motor/APU
    K["n_disr"] = K.disruptive.astype(int); K["n_all"] = 1
    return K

def build(sc, o, K):
    days, pairs = month_frame(sc)
    nac = pairs.groupby(["tl", "ym"]).aircraft_id.transform("nunique")
    amb = pairs[nac > 1]
    x = o.merge(pairs[nac == 1], on=["tl", "ym"], how="left")
    ambkeys = pd.MultiIndex.from_frame(amb[["tl", "ym"]].drop_duplicates())
    isamb = pd.MultiIndex.from_frame(x[["tl", "ym"]]).isin(ambkeys)
    st = dict(bts_ucus=o.flights.sum(), karantina_ucus=x[isamb].flights.sum(), eslesmeyen_ucus=x[~isamb & x.aircraft_id.isna()].flights.sum())
    x = x[~isamb & x.aircraft_id.notna()]
    st["eslesen_ucus"] = x.flights.sum()
    c = x.groupby(["aircraft_id", "ym", "Reporting_Airline"], as_index=False)[["flights", "diverted", "block_min", "blk_bos"]].sum()
    st["iki_tasiyicili_ucak_ay"] = int(c.duplicated(["aircraft_id", "ym"]).sum())
    c = c.sort_values(["aircraft_id", "ym", "flights"], ascending=[True, True, False])
    a = c.groupby(["aircraft_id", "ym"], as_index=False).agg(carrier=("Reporting_Airline", "first"), D=("flights", "sum"), diverted=("diverted", "sum"),
                                                          block_min=("block_min", "sum"), blk_bos=("blk_bos", "sum"))
    T = days.merge(a, on=["aircraft_id", "ym"], how="left")
    q = pd.MultiIndex.from_frame(amb[["aircraft_id", "ym"]].drop_duplicates())
    T["durum"] = np.select([pd.MultiIndex.from_frame(T[["aircraft_id", "ym"]]).isin(q), T.D.fillna(0) > 0, T.D.notna()], ["karantina", "etkin", "sifir_kalkis"], "bts_yok")
    ev = K.groupby(["aircraft_id", "ym"], as_index=False)[["n_all"] + OUTC].sum()
    T = T.merge(ev, on=["aircraft_id", "ym"], how="left")
    for v in ["n_all"] + OUTC: T[v] = T[v].fillna(0).astype(int)
    st["sdr_kabul_pencerede"] = len(K); st["sdr_panelde"] = int(T.n_all.sum()); st["sdr_panel_disi"] = len(K) - int(T.n_all.sum())
    T["year"] = T.ym.dt.year
    T["ydays"] = np.where(T.year % 4 == 0, 366, 365)
    T["w_ay"] = T.gun / T.ydays
    A = pd.read_parquet(f"{OUT}/y_panel_{sc}.parquet", columns=["aircraft_id", "year", "mfr", "gen", "body", "age5"])
    T = T.merge(A, on=["aircraft_id", "year"], how="left")
    st["panel_ozelligi_eksik_ucak_ay"] = int(T.mfr.isna().sum())
    T["airbus"] = (T.mfr == "Airbus").astype(int)
    # ucak-yil isletmecisi (etkin aylarda en cok kalkis)
    dom = (T[T.durum == "etkin"].groupby(["aircraft_id", "year", "carrier"]).D.sum().reset_index()
           .sort_values("D", ascending=False).drop_duplicates(["aircraft_id", "year"])[["aircraft_id", "year", "carrier"]].rename(columns={"carrier": "carrier_yil"}))
    T = T.merge(dom, on=["aircraft_id", "year"], how="left")
    T["senaryo"] = sc; T["ym"] = T.ym.astype(str)
    st["senaryo"] = sc
    return T, st

def rows_from(T, months=None):
    """Plan 3.2: aircraft_id x yil x Reporting_Airline; yalniz verilen (varsayilan: etkin) aylar."""
    t = T[T.durum == "etkin"] if months is None else months
    g = t.groupby(["aircraft_id", "year", "carrier"], as_index=False).agg(
        D=("D", "sum"), block_min=("block_min", "sum"), M=("ym", "size"), W=("w_ay", "sum"), n_all=("n_all", "sum"), n_disr=("n_disr", "sum"),
        n_fail=("n_fail", "sum"), diverted=("diverted", "sum"), mfr=("mfr", "first"), gen=("gen", "first"), body=("body", "first"), age5=("age5", "first"), airbus=("airbus", "first"))
    g["H"] = g.block_min / 60
    g["op"] = g.carrier.map(OT_MAP).fillna(g.carrier)
    return g

def model_rows(T):
    """Yas dolu etkin satirlar + bir kez kurulan isletmeci gruplari (plan 4.2)."""
    R = rows_from(T)
    R = R[R.age5.notna()].copy()
    k = R.groupby("op").W.sum()
    R["op_grp"] = np.where(R.op.map(k) >= 30, R.op, "DIGER")
    return R

def panel(sc):
    T = pd.read_parquet(f"{OUT}/b_panel.parquet")
    return T[T.senaryo == sc].copy()

# ---------------------------------------------------------------- calistir
if __name__ == "__main__":
    o = load_bts(); K = sdr_events()
    parts, stats_ = [], []
    for sc in ["UST", "MERKEZ"]:
        T, st = build(sc, o, K); parts.append(T); stats_.append(st)
        print(sc, st, T.durum.value_counts().to_dict(), flush=True)
    pd.concat(parts).to_parquet(f"{OUT}/b_panel.parquet", index=False)
    pd.DataFrame(stats_).to_csv(f"{TAB}/b_eslesme_ozeti.csv", index=False)
    pay, nom = [], []
    for T in parts:
        sc = T.senaryo.iat[0]
        x = T[T.carrier_yil.notna() & (T.durum != "karantina")].copy()      # en az bir etkin ayi olan ucak-yillari
        x["op"] = x.carrier_yil.map(OT_MAP).fillna(x.carrier_yil)
        groups = [("tum", "tum", x)] + [(m, "tum", g) for m, g in x.groupby("mfr")] + [(m, op, g) for (m, op), g in x.groupby(["mfr", "op"])] \
               + [(f"{m}/{b}", "tum", g) for (m, b), g in x.groupby(["mfr", "body"])]
        for m, op, g in groups:
            for oc in OUTC + ["n_all"]:
                tot = g[oc].sum(); s0 = g[g.durum == "sifir_kalkis"][oc].sum(); s1 = g[g.durum == "bts_yok"][oc].sum()
                pay.append(dict(senaryo=sc, uretici=m, isletmeci=op, sonuc=oc, sdr_uygun_ay=int(tot), sdr_sifir_kalkis=int(s0), sdr_bts_yok=int(s1),
                                pay_sifir_kalkis=100 * s0 / tot if tot else np.nan, pay_bts_yok=100 * s1 / tot if tot else np.nan,
                                etkin_disi_pay=100 * (s0 + s1) / tot if tot else np.nan,
                                ay_sifir_kalkis=int((g.durum == "sifir_kalkis").sum()), ay_bts_yok=int((g.durum == "bts_yok").sum()), ay_etkin=int((g.durum == "etkin").sum())))
        ever = set(T[T.durum == "etkin"].aircraft_id)
        for (b, m), g in T.groupby(["body", "mfr"]):
            u = g[~g.aircraft_id.isin(ever)]
            nom.append(dict(senaryo=sc, body=b, mfr=m, ucak=g.aircraft_id.nunique(), hic_eslesmeyen_ucak=u.aircraft_id.nunique(), W=g.w_ay.sum(),
                            hic_eslesmeyen_W=u.w_ay.sum(), n_disr_eslesmeyen=int(u.n_disr.sum()), n_fail_eslesmeyen=int(u.n_fail.sum())))
    pd.DataFrame(pay).to_csv(f"{TAB}/b_etkin_disi_pay.csv", index=False)
    pd.DataFrame(nom).to_csv(f"{TAB}/b_hic_eslesmeyen.csv", index=False)
    print(pd.DataFrame(pay).query("isletmeci=='tum' and sonuc!='n_all'").round(2).to_string()); print(pd.DataFrame(nom).round(1).to_string())
