"""BTS plani, adim 4: divert gecerlilik kontrolu (plan 7) - KESIFSEL (SDR tedbir kodunun resmi listesi yok).
Calistirma (cwd = yeni/): python -I -X utf8 src/b_4_divert.py"""
import os, sys, glob
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b_1_panel import *
PP = [f"PrecautionaryProcedure{x}" for x in "ABCD"]
raw = pd.concat([pd.read_csv(f, dtype=str, usecols=["OperatorControlNumber", "Discrepancy"] + PP, encoding="latin-1") for f in sorted(glob.glob("data/raw/SDR-*.csv"))])
raw["kodA"] = (raw[PP].apply(lambda s: s.str.strip().str.upper()) == "A").any(axis=1)
dup = int(raw.OperatorControlNumber.duplicated().sum())
raw = raw.groupby("OperatorControlNumber", as_index=False).agg(kodA=("kodA", "max"), metin=("Discrepancy", "first"))
K = sdr_events()
A = pd.read_parquet(f"{OUT}/y_faa_air.parquet", columns=["aircraft_id", "gen"])
N = K.merge(A, on="aircraft_id", how="left"); N = N[N.gen == "B737 NG"].merge(raw, on="OperatorControlNumber", how="left")
txt = N.metin.fillna("").str.upper()
GENIS = r"DIVERT|DIVERSION|RETURNED|AIR ?TURN ?BACK|UNSCHEDULED LANDING|UNSCHEDULED LDG|\bATB\b|\bRTB\b|LANDED"
DAR = r"DIVERT|DIVERSION|RETURN(?:ED|ING)? (?:TO )?(?:THE )?(?:FIELD|GATE|DEPARTURE|ORIGIN|STATION|[A-Z]{3}\b)(?!SERVICE)|AIR ?TURN ?BACK|UNSCHEDULED LANDING|UNSCHEDULED LDG|\bATB\b|\bRTB\b|LANDED"
kod = []
for lab, rx in [("brief ifadeleri", GENIS), ("dar (RETURNED TO SERVICE sayilmaz)", DAR)]:
    h = txt.str.contains(rx, regex=True) & (True)
    if lab.startswith("dar"): h = txt.str.replace(r"RETURN(?:ED|ING)? (?:\w+ ){0,2}TO SERVICE", " ", regex=True).str.contains(rx, regex=True)
    for grup, m in [("kod A", N.kodA == True), ("kod A degil", N.kodA != True), ("kod A & aksatan", (N.kodA == True) & N.disruptive)]:
        kod.append(dict(ifade=lab, grup=grup, kayit=int(m.sum()), metin_uyumlu=int((h & m).sum()), oran_pct=100 * (h & m).sum() / max(m.sum(), 1)))
    kod.append(dict(ifade=lab, grup="metni uyumlu kayitlarda kod A payi", kayit=int(h.sum()), metin_uyumlu=int((h & (N.kodA == True)).sum()), oran_pct=100 * (h & (N.kodA == True)).sum() / max(h.sum(), 1)))
pd.DataFrame(kod).to_csv(f"{TAB}/b_divert_kod_uyumu.csv", index=False)
print("ham CSV mukerrer OCN", dup, "; metni bulunamayan NG kaydi", int(N.metin.isna().sum())); print(pd.DataFrame(kod).round(1).to_string())
ev = N[(N.kodA == True) & N.disruptive].groupby(["aircraft_id", "ym"]).size().rename("sdr_A").reset_index()
ev["ym"] = ev.ym.astype(str)
rows, kar = [], []
for sc in ["UST", "MERKEZ"]:
    T = panel(sc); T = T[(T.durum == "etkin") & (T.gen == "B737 NG")].merge(ev, on=["aircraft_id", "ym"], how="left")
    T["sdr_A"] = T.sdr_A.fillna(0)
    g = T.groupby("carrier").agg(W=("w_ay", "sum"), D=("D", "sum"), diverted=("diverted", "sum"), sdr_A=("sdr_A", "sum"), n_disr=("n_disr", "sum"), block=("block_min", "size"))
    g = g[g.W >= 100].drop(columns="block")
    g["divert_1000D"] = 1000 * g.diverted / g.D; g["sdrA_1000D"] = 1000 * g.sdr_A / g.D; g["sdr_bts_orani"] = g.sdr_A / g.diverted
    rows.append(g.reset_index().assign(senaryo=sc))
    if "AA" in g.index and "WN" in g.index:
        rs = g.sdrA_1000D["AA"] / g.sdrA_1000D["WN"]; rb = g.divert_1000D["AA"] / g.divert_1000D["WN"]; ex = 100 * (rs / rb - 1)
        k = "AYAKTA" if ex > 13 else ("ZAYIFLADI" if ex > 4.1 else "CURUDU")
        kar.append(dict(senaryo=sc, analiz="Divert (KESIFSEL)", sonuc="aksatan SDR kod A", deger=ex, karar=k, not_=f"AA/WN SDR orani {rs:.3f}, BTS divert orani {rb:.3f}"))
    else:
        kar.append(dict(senaryo=sc, analiz="Divert (KESIFSEL)", sonuc="aksatan SDR kod A", deger=np.nan, karar="DEGERLENDIRILEMEDI", not_="AA ya da WN 737 NG W<100"))
pd.concat(rows).to_csv(f"{TAB}/b_divert_isletmeci.csv", index=False)
pd.DataFrame(kar).to_csv(f"{TAB}/b_kararlar_divert.csv", index=False)
print(pd.concat(rows).round(3).to_string()); print(pd.DataFrame(kar).to_string())
