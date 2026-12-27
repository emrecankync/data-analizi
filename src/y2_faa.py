"""YENI ADIM 2 - FAA MASTER+DEREG -> tescil kayitlari (record) ve ucak kimligi (aircraft_id).
Kullanim: python -I src/y2_faa.py <faa_dizin>   Cikti: data/processed/y_faa_rec.parquet, y_faa_audit_*.csv"""
import re, sys
import numpy as np, pandas as pd
FAA = sys.argv[1]; OUT = "data/processed"; TAB = "results/tables"
GENS = ["B717","B737 Classic","B737 NG","B737 MAX","B747","B757","B767","B777","B787","A220","A300",
        "A320ceo ailesi","A320neo ailesi","A330ceo","A330neo","A350"]
def faa_gen(model):
    if not isinstance(model, str): return None
    m = re.sub(r"^B-?(?=\d{3})", "", model.upper().replace(" ", ""))
    if m.startswith("BD-500") or m.startswith("BD500"): return "A220"
    if m.startswith("717-"): return "B717"
    mm = re.match(r"^737-?(.*)$", m)
    if mm:
        r = mm.group(1)
        if r in ("7","8","9","10","8200"): return "B737 MAX"
        if r[:1] in "2345": return "B737 Classic"      # eski kod: 737-2xx de Classic
        if r[:1] in "6789": return "B737 NG"
        return None
    for p in ("747","757","767","777","787"):
        if m.startswith(p): return "B"+p
    mm = re.match(r"^A3(19|20|21)-?\d{3}(.*)$", m)
    if mm: return "A320neo ailesi" if mm.group(2).startswith("N") else "A320ceo ailesi"
    if m.startswith("A300"): return "A300"
    if m.startswith("A330-9"): return "A330neo"
    if m.startswith("A330"): return "A330ceo"
    if m.startswith("A350"): return "A350"
    return None
FAMILY = {"B717":"B717","B737 Classic":"B737","B737 NG":"B737","B737 MAX":"B737","B747":"B747","B757":"B757","B767":"B767",
          "B777":"B777","B787":"B787","A220":"A220","A300":"A300","A320ceo ailesi":"A320F","A320neo ailesi":"A320F",
          "A330ceo":"A330","A330neo":"A330","A350":"A350"}
BODY = {"B717":"Dar","B737":"Dar","B757":"Dar","A220":"Dar","A320F":"Dar","B747":"Genis","B767":"Genis","B777":"Genis",
        "B787":"Genis","A300":"Genis","A330":"Genis","A350":"Genis"}
def mgrp(n):
    n = n if isinstance(n, str) else ""
    if n.startswith("BOEING"): return "Boeing"
    if n.startswith("AIRBUS") or n.startswith("C SERIES"): return "Airbus"
    return "Diger"
def ser_key(x):
    return re.sub(r"[^A-Z0-9]", "", x.upper()).lstrip("0") if isinstance(x, str) else ""
M = pd.read_parquet(f"{FAA}/master.parquet"); D = pd.read_parquet(f"{FAA}/dereg.parquet")
a = pd.DataFrame({"src":"MASTER","tl":M["N-NUMBER"].str.upper(),"serial_raw":M["SERIAL NUMBER"],"model":M.MODEL_NAME,"mfr_name":M.MFR_NAME,
    "year_mfr":M["YEAR MFR"],"cert":M["CERT ISSUE DATE_dt"],"awd":M["AIR WORTH DATE_dt"],"cancel":pd.NaT,"name":M.NAME,
    "status":M["STATUS CODE"],"last":M["LAST ACTION DATE_dt"]})
b = pd.DataFrame({"src":"DEREG","tl":D["N-NUMBER"].str.upper(),"serial_raw":D["SERIAL-NUMBER"],"model":D.MODEL_NAME,"mfr_name":D.MFR_NAME,
    "year_mfr":D["YEAR-MFR"],"cert":D["CERT-ISSUE-DATE_dt"],"awd":D["AIR-WORTH-DATE_dt"],"cancel":D["CANCEL-DATE_dt"],"name":D.NAME,
    "status":D["STATUS-CODE"],"last":D["LAST-ACT-DATE_dt"]})
R = pd.concat([a, b], ignore_index=True)
R["mfr"] = R.mfr_name.map(mgrp); R["gen"] = R.model.map(faa_gen)
R = R[R.gen.notna() & (R.mfr != "Diger")].copy()
R["family"] = R.gen.map(FAMILY); R["body"] = R.family.map(BODY)
R["ser_key"] = R.serial_raw.map(ser_key)
R["serial_up"] = R.serial_raw.str.strip().str.upper()
ym = pd.to_numeric(R.year_mfr, errors="coerce"); R["ym"] = ym.where(ym.between(1950, 2026))
nos = R.ser_key == ""
R["aircraft_id"] = np.where(nos, R.mfr + "|" + R.family + "|NOSER-" + R.tl, R.mfr + "|" + R.family + "|" + R.ser_key)
R = R.reset_index(drop=True); R["rid"] = R.index; nos = R.ser_key == ""
# --- tutarlilik denetimleri (aircraft_id icinde)
g = R[~nos].groupby("aircraft_id")
aud = g.agg(n_rec=("rid","size"), n_gen=("gen","nunique"), n_ym=("ym","nunique"), n_mfrname=("mfr_name","nunique"))
aud.to_csv(f"{TAB}/y_faa_audit_ucak.csv")
bad_gen = aud.index[aud.n_gen > 1]; bad_ym = aud.index[aud.n_ym > 1]
print("kayit", len(R), "ucak", R.aircraft_id.nunique(), "serisiz kayit", int(nos.sum()), "gen celiskili", len(bad_gen), "uretim yili celiskili", len(bad_ym))
# ucak ozeti
def mode(s):
    s = s.dropna(); return s.value_counts().index[0] if len(s) else np.nan
A = R.groupby("aircraft_id").agg(mfr=("mfr","first"), family=("family","first"), body=("body","first"), gen=("gen", mode),
                                 ym=("ym", lambda s: s.dropna().iloc[0] if s.dropna().nunique() == 1 else np.nan),
                                 ym_celiski=("ym", lambda s: s.dropna().nunique() > 1), ym_eksik=("ym", lambda s: s.dropna().empty)).reset_index()
A.to_parquet(f"{OUT}/y_faa_air.parquet", index=False)
R.to_parquet(f"{OUT}/y_faa_rec.parquet", index=False)
R[R.aircraft_id.isin(bad_gen)].to_csv(f"{TAB}/y_faa_audit_gen_celiski.csv", index=False)
print(A.groupby(["mfr","gen"]).agg(ucak=("aircraft_id","size"), ym_eksik=("ym_eksik","sum"), ym_celiski=("ym_celiski","sum")))
