"""E. Saat tabanli yas. python -I src/z_E.py (cwd = yeni/). Kullanim yogunlugu y4_panel.py ile ayni kodla yeniden olculur."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z_ortak import *

def slope(g, col):  # y4_panel.py'den birebir
    g = g[[col, "date"]].dropna()
    if len(g) < 2: return np.nan
    if (g.date.max() - g.date.min()).days < 180: return np.nan
    x = (g.date - g.date.min()).dt.days.values / 365.25; y = g[col].values
    o = np.argsort(x); x, y = x[o], y[o]
    if len(x) > 60:
        sel = np.linspace(0, len(x) - 1, 60).astype(int); x, y = x[sel], y[sel]
    i, j = np.triu_indices(len(x), 1); dx = x[j] - x[i]; ok = dx > 0.25
    return float(np.median((y[j] - y[i])[ok] / dx[ok])) if ok.sum() else np.nan

M = pd.read_parquet(f"{OUT}/y_sdr_match.parquet"); K = M[M.kabul].copy()
util = K.groupby("aircraft_id").apply(lambda g: slope(g, "tt"), include_groups=False).rename("util_olcum")
util[(util < 200) | (util > 6000)] = np.nan
for SC in ["MERKEZ", "UST"]:
    P = load(SC).merge(util, left_on="aircraft_id", right_index=True, how="left")
    P["olculen"] = P.util_olcum.notna()
    # dogrulama: olculen ucaklarda panel util_h = yeniden olculen
    chk = P[P.olculen]; uyum = float(np.nanmax(np.abs(chk.util_h - chk.util_olcum))) if len(chk) else np.nan
    print(SC, "olculen satirlarda max |util_h - yeniden olculen| =", uyum, flush=True)
    rows = []
    for (b, m), g in P.groupby(["body", "mfr"]):
        rows.append(dict(senaryo=SC, govde=b, uretici=m, satir=len(g), ucak=g.aircraft_id.nunique(), medyanla_dolu_satir_pay=100 * (~g.olculen).mean(),
                         medyanla_dolu_ucak_yil_pay=100 * g[~g.olculen].w.sum() / g.w.sum(), medyanla_dolu_ucak_pay=100 * (~g.groupby("aircraft_id").olculen.first()).mean()))
    pd.DataFrame(rows).round(2).to_csv(f"{TAB}/z_E_kullanim_pay_{SC}.csv", index=False)
    rows = []
    ES = m3_base(P); ES = ES[ES.olculen & ES.age_bin_old.notna() & ES.ref_tt.notna()]; ES = with_opgrp(ES)   # op_grp bu ortak satirlarda (iki govde birlikte)
    for body in BODYS:
        b3 = ES[ES.body == body]
        for oc in OUTC:
            for lab, f in [("saat yasi", "airbus + C(year) + C(op_grp) + C(age_bin_old)"), ("takvim yasi", F3)]:
                res, _ = run_nb(f, b3, oc)
                rows.append(dict(senaryo=SC, govde=body, sonuc=oc, yas=lab, n_satir=len(b3), n_ucak=b3.aircraft_id.nunique(), airbus_ky=b3[b3.airbus == 1].w.sum(), boeing_ky=b3[b3.airbus == 0].w.sum(), **res))
                print(SC, body, oc, lab, fmt(res), res["durum"], flush=True)
    T = pd.DataFrame(rows); T.to_csv(f"{TAB}/z_E_modeller_{SC}.csv", index=False)
    kar = []
    for body in BODYS:
        for oc in OUTC:
            g = T[(T.govde == body) & (T.sonuc == oc)].set_index("yas"); ok = all(g.durum == "TAMAM")
            ih, ic = g.loc["saat yasi", "IRR"], g.loc["takvim yasi", "IRR"]; d = (ic / ih - 1) * 100 if ok else np.nan
            dec = ("BASARISIZ (karar yok)" if not ok else ("Yas duyarliligi ayakta" if d <= -5 else "Yas duyarliligi ayakta DEGIL")) if (body == "Genis" and oc == "n_fail") else ("(ana karar disi) " + ("BASARISIZ" if not ok else ""))
            kar.append(dict(senaryo=SC, govde=body, sonuc=oc, IRR_saat=ih, IRR_takvim=ic, fark_yuzde=d, karar=dec))
    pd.DataFrame(kar).to_csv(f"{TAB}/z_E_karar_{SC}.csv", index=False)
print("BITTI E")
