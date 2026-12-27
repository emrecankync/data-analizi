"""YENI ADIM 3 - Tescil donemleri (UST araligi) ve SDR esleme (sartname 1.5 karar tablosu).
Cikti: data/processed/y_rec_int.parquet, y_sdr_match.parquet, results/tables/01_veri_akisi.csv, y_esleme_*.csv"""
import re
from collections import defaultdict, Counter
import numpy as np, pandas as pd
OUT, TAB = "data/processed", "results/tables"
W0, W1 = pd.Timestamp("2020-01-01"), pd.Timestamp("2026-09-15")
R = pd.read_parquet(f"{OUT}/y_faa_rec.parquet"); A = pd.read_parquet(f"{OUT}/y_faa_air.parquet").set_index("aircraft_id")
S = pd.read_parquet(f"{OUT}/y_sdr_all.parquet"); S["fam_sdr"] = S.fam_sdr.astype(object).where(S.fam_sdr.notna(), None)
# ---- kayit araliklari
R["end"] = np.where(R.src == "MASTER", W1, R.cancel); R["end"] = pd.to_datetime(R["end"])
R["ym_air"] = R.aircraft_id.map(A.ym)
R["jan1"] = pd.to_datetime(R.ym_air.map(lambda y: f"{int(y)}-01-01" if pd.notna(y) else None))
R["ym_bilinmiyor"] = R.jan1.isna()
R["flag_end_yok"] = R.end.isna()
R["flag_iptal_oncesi"] = R.cancel.notna() & R.cert.notna() & (R.cancel < R.cert)
R["flag_cert_yok"] = R.cert.isna()
R = R.sort_values(["aircraft_id", "end", "cert"], na_position="last").reset_index(drop=True)
ust = []
for aid, g in R.groupby("aircraft_id", sort=False):
    prev = pd.NaT
    for r in g.itertuples():
        base = r.jan1 if pd.notna(r.jan1) else W0
        s = base
        if pd.notna(prev) and pd.notna(r.end):
            cand = prev + pd.Timedelta(days=1)
            if cand <= r.end: s = max(base, cand)
        ust.append(s)
        if pd.notna(r.end): prev = r.end if pd.isna(prev) else max(prev, r.end)
R["ust_start"] = ust
R.to_parquet(f"{OUT}/y_rec_int.parquet", index=False)
# ---- SDR esleme
usable = R[R.end.notna()]
tail_recs = defaultdict(list); aid_recs = defaultdict(list); ser_aids = defaultdict(set); tail_any = defaultdict(set)
for r in R.itertuples():
    tail_any[r.tl].add(r.aircraft_id)
for r in usable.itertuples():
    tail_recs[r.tl].append(r); aid_recs[r.aircraft_id].append(r)
for aid, row in A.iterrows():
    pass
R_ser = R[R.ser_key != ""].drop_duplicates("aircraft_id")
for r in R_ser.itertuples():
    ser_aids[(r.mfr, r.ser_key)].add(r.aircraft_id)
digits = lambda s: re.sub(r"\D", "", s or "")
ser_dig = defaultdict(set)
for (m, k), ids in ser_aids.items():
    d = digits(k)
    if len(d) >= 3 and d == k: ser_dig[(m, d)] |= ids
fam_of = A.family.to_dict()
US = re.compile(r"^[1-9][0-9]{0,4}[A-Z]{0,2}$")
def valid_recs(aid, d, tail=None):
    return [r for r in aid_recs.get(aid, []) if r.ust_start <= d <= r.end and (tail is None or r.tl == tail)]
def tail_valid_aids(t, d, fam):
    out = set()
    for r in tail_recs.get(t, []):
        if r.ust_start <= d <= r.end and (fam is None or r.family == fam): out.add(r.aircraft_id)
    return out
def serkey(x):
    return re.sub(r"[^A-Z0-9]", "", x.upper()).lstrip("0") if isinstance(x, str) else ""
res = []
OUTSCOPE = {"B727", "A310", "A380"}
for r in S.itertuples(index=False):
    code = aid = rid = None; tl_new = r.tail_c; ser_filled = False; method = ""
    if not r.gecerli:
        res.append(("X_GECERSIZ_TARIH_TESCIL", None, None, r.tail_c, "", False)); continue
    if r.date < pd.Timestamp("2020-01-01") or r.date > W1:
        res.append(("X_PENCERE_DISI_TARIH", None, None, r.tail_c, "", False)); continue
    if r.fam_sdr in OUTSCOPE:
        res.append(("X_KAPSAM_DISI_TIP", None, None, r.tail_c, "", False)); continue
    t, d, fam, mfr = r.tail_c, r.date, r.fam_sdr, r.mfr
    sk = serkey(r.serial_raw)
    A_ids = set(ser_aids.get((mfr, sk), ())) if sk else set()
    method_sd = "seri"
    if sk and not A_ids:
        dg = digits(sk)
        if len(dg) >= 3 and (mfr, dg) in ser_dig:
            A_ids = set(ser_dig[(mfr, dg)]); method_sd = "seri_rakam"
    if fam is not None: A_ids = {a for a in A_ids if fam_of.get(a) == fam}
    Tv = tail_valid_aids(t, d, fam)
    if A_ids:
        hit = [a for a in A_ids if a in Tv]
        if len(hit) == 1:
            a = hit[0]; rr = valid_recs(a, d, t)[0]
            res.append(("A_KABUL_TESCIL_SERI_DONEM" if method_sd == "seri" else "A_KABUL_SERI_BICIM", a, rr.rid, t, "", False)); continue
        if len(hit) > 1:
            res.append(("Q_BELIRSIZ_SERI", None, None, t, "", False)); continue
        if len(A_ids) == 1:
            a = next(iter(A_ids)); vr = valid_recs(a, d)
            if not vr:
                res.append(("X_UCAK_DONEM_DISI", a, None, t, "", False)); continue
            Tvall = tail_valid_aids(t, d, None)
            if Tvall and a not in Tvall:
                res.append(("Q_TESCIL_SERI_CELISKI", None, None, t, "", False)); continue
            rr = vr[0]
            res.append(("C_TESCIL_DUZELTILDI" if t not in tail_any else "C_ESKI_TESCIL_DUZELTILDI", a, rr.rid, rr.tl, t, False)); continue
        # birden fazla ucak (seri ailede belirsiz) ve tescil hicbirine uymuyor
        res.append(("Q_BELIRSIZ_SERI", None, None, t, "", False)); continue
    # seri yok ya da FAA'da bulunamadi
    if not sk:
        if len(Tv) == 1:
            a = next(iter(Tv)); rr = valid_recs(a, d, t)[0]
            res.append(("A_KABUL_SERI_TAMAMLANDI", a, rr.rid, t, "", True)); continue
        if len(Tv) > 1:
            res.append(("Q_BELIRSIZ_TESCIL", None, None, t, "", False)); continue
        if t in tail_any:
            res.append(("X_UCAK_DONEM_DISI", None, None, t, "", False)); continue
        res.append(("X_YABANCI_BICIM" if not US.match(t) else "X_HAYALET_TESCIL_SERISIZ", None, None, t, "", False)); continue
    # seri dolu ama FAA'da yok
    if t in tail_any or Tv:
        res.append(("X_SERI_DOGRULANAMADI", None, None, t, "", False)); continue
    res.append(("X_YABANCI_BICIM" if not US.match(t) else "X_HAYALET_TESCIL_SERI", None, None, t, "", False))
M = pd.DataFrame(res, columns=["kod", "aircraft_id", "rid", "tail_final", "tail_eski", "seri_tamamlandi"])
M = pd.concat([S.reset_index(drop=True), M], axis=1)
M["kabul"] = M.kod.str.startswith(("A_", "C_"))
M.to_parquet(f"{OUT}/y_sdr_match.parquet", index=False)
cnt = M.kod.value_counts().rename_axis("kod").reset_index(name="sdr")
flow = pd.read_csv(f"{TAB}/y_flow_sdr_basi.csv")
base = int(flow.kayit.iloc[2])
rows = [("Mukerrersiz Boeing+Airbus baslangic", base)] + [(f"  {k}", int(v)) for k, v in zip(cnt.kod, cnt.sdr)]
rows += [("KABUL (A_)", int(M.kod.str.startswith("A_").sum())), ("DUZELTILEN (C_)", int(M.kod.str.startswith("C_").sum())),
         ("KARANTINA (Q_)", int(M.kod.str.startswith("Q_").sum())), ("DISLANAN (X_)", int(M.kod.str.startswith("X_").sum())),
         ("Toplam (uzlastirma)", len(M))]
pd.DataFrame(rows, columns=["adim", "kayit"]).to_csv(f"{TAB}/01_veri_akisi.csv", index=False)
print(pd.DataFrame(rows).to_string(index=False))
M[M.kod.str.startswith(("C_", "Q_"))][["OperatorControlNumber","date","tail_raw","tail_final","serial_raw","AircraftModel","kod","aircraft_id"]].to_csv(f"{TAB}/y_esleme_duzeltme_karantina.csv", index=False)
M[M.kod.str.startswith("X_UCAK_DONEM")|M.kod.str.startswith("X_SERI")][["OperatorControlNumber","date","tail_raw","serial_raw","AircraftModel","kod","aircraft_id"]].to_csv(f"{TAB}/y_esleme_donem_disi.csv", index=False)
