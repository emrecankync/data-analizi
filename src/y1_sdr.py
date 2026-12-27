"""YENI ADIM 1 - SDR: model/gen elemesi YAPMADAN, ham tescil ve seri no saklanarak olay tablosu.
Olay tanimlari step1_prepare.py ile aynen (disruptive, operational, ata_group).
Cikti: data/processed/y_sdr_all.parquet, results/tables/y_flow_sdr_basi.csv"""
import glob, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model_map import parse_model, PAX_OPERATORS  # noqa
OUT, TAB = "data/processed", "results/tables"
os.makedirs(OUT, exist_ok=True); os.makedirs(TAB, exist_ok=True)
USE = ["OperatorControlNumber","DifficultyDate","OperatorDesignator","SDRType","JASCCode","NatureOfConditionA",
       "PrecautionaryProcedureA","PrecautionaryProcedureB","PrecautionaryProcedureC","PrecautionaryProcedureD",
       "StageOfOperationCode","HowDiscoveredCode","RegistryNNumber","AircraftMake","AircraftModel",
       "AircraftSerialNumber","AircraftTotalTime","AircraftTotalCycles"]
files = sorted(glob.glob("data/raw/SDR-*.csv"))
df = pd.concat([pd.read_csv(f, dtype=str, usecols=USE, low_memory=False) for f in files], ignore_index=True)
flow = [("Ham kayit (tum ureticiler)", len(df))]
df = df.drop_duplicates("OperatorControlNumber"); flow.append(("Mukerrer kontrol no cikarildi", len(df)))
df["AircraftMake"] = df.AircraftMake.str.strip().str.upper()
df = df[df.AircraftMake.isin(["BOEING", "AIRBUS"])].copy(); flow.append(("Yalniz BOEING+AIRBUS (mukerrersiz baslangic)", len(df)))
df["date"] = pd.to_datetime(df.DifficultyDate, format="%m/%d/%Y", errors="coerce")
df["tail_raw"] = df.RegistryNNumber; df["serial_raw"] = df.AircraftSerialNumber
t = df.RegistryNNumber.str.strip().str.upper()
# yalniz basta tek ABD oneki 'N' (ardindan rakam) standartlastirilir; lstrip("N") kaldirildi
df["tail_c"] = np.where(t.str.match(r"^N[0-9]", na=False), t.str[1:], t)
ok = df.date.notna() & df.tail_c.notna() & (df.tail_c != "")
flow.append(("Gecersiz tarih veya bos tescil (esleme disi)", int((~ok).sum())))
df["gecerli"] = ok
df["year"] = df.date.dt.year
df["operator"] = df.OperatorDesignator.str.strip().str.upper().replace("", np.nan)
df["mfr"] = df.AircraftMake.str.title()
def fam(mk, md):
    p = parse_model(mk, md)
    if not p: return None
    f = p[0]
    return "A320F" if f in ("A319", "A320", "A321") else f
df["fam_sdr"] = [fam(a, b) for a, b in zip(df.AircraftMake, df.AircraftModel)]
df["tt"] = pd.to_numeric(df.AircraftTotalTime, errors="coerce"); df["tc"] = pd.to_numeric(df.AircraftTotalCycles, errors="coerce")
df.loc[(df.tt <= 0) | (df.tt > 160_000), "tt"] = np.nan; df.loc[(df.tc <= 0) | (df.tc > 120_000), "tc"] = np.nan
procs = df[["PrecautionaryProcedureA","PrecautionaryProcedureB","PrecautionaryProcedureC","PrecautionaryProcedureD"]].fillna("")
df["disruptive"] = (~procs.isin(["", "K", "O"])).any(axis=1)
df["stage"] = df.StageOfOperationCode.fillna("NR")
IN_FLIGHT = {"TO","CL","CR","DE","AP","LD","HO","AA","EX","FF","AG"}
df["in_flight"] = df.stage.isin(IN_FLIGHT); df["operational"] = df.stage.isin(IN_FLIGHT | {"TX"})
df["jasc"] = df.JASCCode.str.strip().str.zfill(4); df["ata"] = pd.to_numeric(df.jasc.str[:2], errors="coerce")
def ata_group(a):
    if pd.isna(a): return "Bilinmiyor"
    a = int(a)
    if 51 <= a <= 57 or a == 5: return "Yapı (51-57)"
    if 71 <= a <= 80 or a == 49 or a == 61: return "Motor/APU (49,71-80)"
    return "Sistemler (21-46)"
df["ata_group"] = df.ata.map(ata_group)
keep = ["OperatorControlNumber","date","year","operator","mfr","AircraftModel","fam_sdr","tail_raw","serial_raw","tail_c",
        "gecerli","tt","tc","disruptive","operational","in_flight","ata","ata_group"]
df[keep].to_parquet(f"{OUT}/y_sdr_all.parquet", index=False)
pd.DataFrame(flow, columns=["adim","kayit"]).to_csv(f"{TAB}/y_flow_sdr_basi.csv", index=False)
print(flow, df.date.min(), df.date.max(), df.fam_sdr.value_counts(dropna=False).to_dict())
