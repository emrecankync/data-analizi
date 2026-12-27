"""D. Isletmeci atamasinin dogrulugu + saglam M3. python -I src/z_D.py (cwd = yeni/). Yalniz MERKEZ."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z_ortak import *
SC = "MERKEZ"; P = load(SC)
# --- dogruluk: op_sdr bilinen satirlar, o yilin isletmecisi gizlenir
K = P[P.op_sdr.notna()].copy()
has = P[P.op_sdr.notna()][["aircraft_id", "rid_dom", "year", "op_sdr"]]
grp = {k: g.reset_index(drop=True) for k, g in has.groupby(["aircraft_id", "rid_dom"])}
pred1, dist = [], []
for a, rd, y, own in zip(K.aircraft_id, K.rid_dom, K.year, K.op_sdr):
    g = grp.get((a, rd)); g = g[g.year != y] if g is not None else None
    if g is None or len(g) == 0: pred1.append(None); dist.append(np.nan); continue
    dd = (g.year - y).abs(); j = dd.sort_values(kind="stable").index[0]   # esitlikte erken yil (y4_panel ile ayni)
    pred1.append(g.at[j, "op_sdr"]); dist.append(int(dd[j]))
K["pred_yakin"] = pred1; K["uzaklik"] = dist; K["pred_sahip"] = K.owner_op
K["pred_birlesik"] = K.pred_yakin.where(K.pred_yakin.notna(), K.pred_sahip)
def acc(g, col):
    c = g[col].notna(); return pd.Series(dict(satir=len(g), kapsam=int(c.sum()), kapsam_pay=100 * c.mean(), dogru=int((g[col] == g.op_sdr)[c].sum()),
                                              dogruluk=100 * (g[col] == g.op_sdr)[c].mean() if c.any() else np.nan))
rows = []
for yontem, col in [("i. en yakin baska SDR yili (ayni tescil donemi)", "pred_yakin"), ("ii. tescil sahibi adi", "pred_sahip"), ("birlesik (i, yoksa ii)", "pred_birlesik")]:
    for (b, m), g in list(K.groupby(["body", "mfr"])) + [(("Tum", "Tum"), K)]:
        rows.append(dict(yontem=yontem, govde=b, uretici=m, **acc(g, col).to_dict()))
pd.DataFrame(rows).round(3).to_csv(f"{TAB}/z_D_dogruluk_{SC}.csv", index=False)
rows = []
for dd, g in K[K.pred_yakin.notna()].groupby(K.uzaklik.clip(upper=4)):
    for (b, m), h in list(g.groupby(["body", "mfr"])) + [(("Tum", "Tum"), g)]:
        rows.append(dict(yil_uzakligi=("4+" if dd >= 4 else int(dd)), govde=b, uretici=m, satir=len(h), dogru=int((h.pred_yakin == h.op_sdr).sum()), dogruluk=100 * (h.pred_yakin == h.op_sdr).mean()))
pd.DataFrame(rows).round(3).to_csv(f"{TAB}/z_D_uzaklik_{SC}.csv", index=False)
# --- saglam M3
S = P[P.op_kaynak.isin(["sdr_yil", "sahip_adi"])]
rows = []
SAMP = {"M3 tam": with_opgrp(m3_base(P)), "Saglam M3 (yalniz sdr_yil + sahip_adi)": with_opgrp(m3_base(S))}   # op_grp tum orneklemde
for body in BODYS:
    for oc in OUTC:
        for lab, src in SAMP.items():
            d = src[src.body == body]; res, _ = run_nb(F3, d, oc)
            rows.append(dict(senaryo=SC, govde=body, sonuc=oc, model=lab, n_satir=len(d), n_ucak=d.aircraft_id.nunique(), airbus_ky=d[d.airbus == 1].w.sum(), boeing_ky=d[d.airbus == 0].w.sum(), **res))
            print(body, oc, lab, fmt(res), res["durum"], flush=True)
T = pd.DataFrame(rows)
T["IRR_fark_yuzde_tam_a_gore"] = np.nan
for (b, oc), g in T.groupby(["govde", "sonuc"]):
    full = g[g.model == "M3 tam"].IRR.iloc[0]
    for i in g.index: T.loc[i, "IRR_fark_yuzde_tam_a_gore"] = (T.loc[i, "IRR"] / full - 1) * 100
T.to_csv(f"{TAB}/z_D_saglam_m3_{SC}.csv", index=False)
print("BITTI D")
