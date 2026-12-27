"""B. Payda etkisini ayirma. python -I src/z_B.py (cwd = yeni/). Cikti: z_B_modeller_{SC}.csv, z_B_karar_{SC}.csv"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z_ortak import *
for SC in ["MERKEZ", "UST"]:
    P = load(SC)
    tot = P.groupby("aircraft_id").n_all.sum(); sdr_ids = tot[tot > 0].index
    pos = P[P.n_all > 0].groupby("aircraft_id").year.agg(["min", "max"])
    V1 = P
    V2 = P[P.aircraft_id.isin(sdr_ids)]
    V3 = V2.merge(pos, left_on="aircraft_id", right_index=True); V3 = V3[(V3.year >= V3["min"]) & (V3.year <= V3["max"])].drop(columns=["min", "max"])
    VARS = [("1 tam panel", V1), ("2 SDR'siz ucaklar cikarildi", V2), ("3 ayrica ilk-son SDR yili arasi", V3)]
    rows = []
    for vn, V in VARS:
        M3v = with_opgrp(m3_base(V))   # op_grp tum orneklemde (iki govde birlikte), y5_models ile ayni
        for body in BODYS:
            b0 = V[V.body == body]; b3 = M3v[M3v.body == body]
            for oc in OUTC:
                rr = raw_ratio(b0)
                for model, d, f in [("M0 (tum satirlar)", b0, "airbus"), ("M3", b3, F3)]:
                    res, _ = run_nb(f, d, oc)
                    rows.append(dict(senaryo=SC, varyant=vn, govde=body, sonuc=oc, model=model, n_satir=len(d), n_ucak=d.aircraft_id.nunique(), ucak_yil=d.w.sum(),
                                     ham_Boeing_100ky=rr[oc + "_100ky_Boeing"], ham_Airbus_100ky=rr[oc + "_100ky_Airbus"], ham_oran=rr[oc + "_oran"], **res))
                    print(SC, vn, body, oc, model, fmt(res), res["durum"], flush=True)
    T = pd.DataFrame(rows); T.to_csv(f"{TAB}/z_B_modeller_{SC}.csv", index=False)
    kar = []
    for body in BODYS:
        for oc in OUTC:
            g = T[(T.govde == body) & (T.sonuc == oc) & (T.model == "M3")].set_index("varyant")
            v = list(g.index); i1, i2, i3 = g.loc[v[0], "IRR"], g.loc[v[1], "IRR"], g.loc[v[2], "IRR"]
            ok = all(g.durum == "TAMAM")
            f2, f3 = (i2 / i1 - 1) * 100, (i3 / i1 - 1) * 100
            dec = "BASARISIZ (karar yok)" if not ok else ("Payda etkisi onemsiz" if abs(f2) < 5 and abs(f3) < 5 else "Payda etkisi onemsiz DEGIL")
            kar.append(dict(senaryo=SC, govde=body, sonuc=oc, IRR_1=i1, IRR_2=i2, IRR_3=i3, fark_1_2_yuzde=f2, fark_1_3_yuzde=f3, karar=dec))
    pd.DataFrame(kar).to_csv(f"{TAB}/z_B_karar_{SC}.csv", index=False)
print("BITTI B")
