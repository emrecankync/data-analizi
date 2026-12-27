"""YENI ADIM 6 - Kabul testleri (sartname 7), karar tablosu (sartname 8), birlesik tablolar ve sonuc_rapor.md. python -I src/y6_rapor.py <W>"""
import sys, re, io, os
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
W = sys.argv[1]; OUT, TAB = "data/processed", "results/tables"
spec = importlib.util.spec_from_file_location("y4", "src/y4_panel.py"); y4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(y4)
SC = ["ALT", "MERKEZ", "UST"]; W0, W1 = pd.Timestamp("2020-01-01"), pd.Timestamp("2026-09-15")
buf = io.StringIO()
def P(*a): print(*a, file=buf)
def md(df, idx=False):
    d = df.reset_index() if idx else df
    L = ["| " + " | ".join(map(str, d.columns)) + " |", "|" + "|".join("---" for _ in d.columns) + "|"]
    for r in d.itertuples(index=False):
        L.append("| " + " | ".join(f"{v:,}" if isinstance(v, (int, np.integer)) else (f"{v:,.3f}" if isinstance(v, (float, np.floating)) and abs(v) < 100 else (f"{v:,.1f}" if isinstance(v, (float, np.floating)) else str(v))) for v in r) + " |")
    return "\n".join(L)
panel = {s: pd.read_parquet(f"{OUT}/y_panel_{s}.parquet") for s in SC}
mod = pd.concat([pd.read_csv(f"{TAB}/y_modeller_{s}.csv") for s in SC]); looo = pd.concat([pd.read_csv(f"{TAB}/y_looo_{s}.csv") for s in SC])
looo_y = pd.concat([pd.read_csv(f"{TAB}/y_looo_yolcu_{s}.csv") for s in SC])
mod[mod.grup.isin(["M0_M3", "ARA"])].round(4).to_csv(f"{TAB}/05_nb_regresyon_IRR.csv", index=False)
mod[mod.grup.isin(["SENS", "TEK"])].round(4).to_csv(f"{TAB}/06_duyarlilik.csv", index=False)
mod[mod.grup == "07b"].round(4).to_csv(f"{TAB}/07b_nesil_kati_eslestirme_IRR.csv", index=False)
looo.round(4).to_csv(f"{TAB}/y_looo_tum.csv", index=False)
# birlesik ham ve yillik tablolar
for pre, nm in [("y02_ham_govde_uretici", "02_govde_uretici_oranlar"), ("y03_ham_rol_govde_uretici", "03_rol_govde_uretici_oranlar"), ("y13_yillik_exposure", "13_yillik_trend")]:
    pd.concat([pd.read_csv(f"{TAB}/{pre}_{s}.csv") for s in SC]).to_csv(f"{TAB}/{nm}.csv", index=False)
old_ty = pd.read_parquet("data/processed/tail_year.parquet"); old_ev = pd.read_parquet("data/processed/sdr_ba.parquet")
old_tab = pd.read_csv(f"{TAB}/05_nb_regresyon_IRR.csv") if False else None
tests = []
def T(no, ad, ok, detay): tests.append((no, ad, "GECTI" if ok else "KALDI", detay))

P("# Yeni payda: sonuc raporu\n")
P("Kod: W/yeni/src/y1..y6 (olay tanimlari step1_prepare.py ile ayni; ata_group, disruptive, operational aynen). Tum CSV: W/yeni/results/tables. Senaryolar: ALT (CERT ISSUE ve ilk SDR'den erken), MERKEZ (CERT, uygun AIR WORTH, ilk SDR'nin en erkeni), UST (uretim yilinin 1 Ocak'i / onceki DEREG iptalinden sonrasi). Bitis: DEREG CANCEL-DATE (son gecerli gun olarak alindi, DOGRULANMADI) / MASTER 2026-09-15. Pencere 2020-01-01..2026-09-15 iki uc dahil; w = gun / yilin gun sayisi.\n")
# ----------------- (a) akis
flow = pd.read_csv(f"{TAB}/01_veri_akisi.csv")
P("## (a) SDR esleme akisi (mukerrersiz Boeing+Airbus baslangic = 307.607)\n"); P(md(flow))
ay = pd.read_csv(f"{TAB}/y_ayri_sayilan_kayitlar.csv")
P("\nAyri sayilan FAA kayitlari (pencereyle ortusen, bitisi bilinen):\n"); P(md(ay))
dsl = pd.concat([pd.read_csv(f"{TAB}/y_panel_dislanan_{s}.csv") for s in SC]); P("\nPanelden dislanan kayit (neden):\n"); P(md(dsl))
M = pd.read_parquet(f"{OUT}/y_sdr_match.parquet")
fam_bad = M[M.kod.str.startswith(("C_", "Q_"))]
P(f"\nTescil duzeltilen 1.485 SDR (C_), karantina 519 (Q_). Duzeltme/karantina listesi: results/tables/y_esleme_duzeltme_karantina.csv; donem disi: y_esleme_donem_disi.csv. Her duzeltmede ham tescil (tail_raw), duzeltilmis tescil (tail_final) ve kod saklandi.\n")
# ----------------- (b) eski/yeni
P("## (b) Eski ve yeni ucak / ucak-yili / ham oran\n")
rows = []
og = old_ty.groupby(["body", "manufacturer"]).agg(ucak=("tail", "nunique"), ucak_yil=("w", "sum"), sdr=("n_all", "sum"), fail=("n_fail", "sum") if "n_fail" in old_ty else ("n_sist", "sum"), disr=("n_disr", "sum")).reset_index() if False else None
old_ty["n_fail"] = old_ty.n_sist + old_ty.n_moto
for (b, m), g in old_ty.groupby(["body", "manufacturer"]):
    rows.append(dict(senaryo="ESKI", govde=b, uretici=m, ucak=g.groupby("tail").ngroups, ucak_yil=g.w.sum(), sifir_sdr_ucak=int((g.groupby("tail").n_all.sum() == 0).sum()),
                     sdr=g.n_all.sum(), ariza_100ky=100 * g.n_fail.sum() / g.w.sum(), aksatan_100ky=100 * g.n_disr.sum() / g.w.sum(), sdr_100ky=100 * g.n_all.sum() / g.w.sum()))
for s in SC:
    for (b, m), g in panel[s].groupby(["body", "mfr"]):
        rows.append(dict(senaryo=s, govde=b, uretici=m, ucak=g.aircraft_id.nunique(), ucak_yil=g.w.sum(), sifir_sdr_ucak=int((g.groupby("aircraft_id").n_all.sum() == 0).sum()),
                         sdr=g.n_all.sum(), ariza_100ky=100 * g.n_fail.sum() / g.w.sum(), aksatan_100ky=100 * g.n_disr.sum() / g.w.sum(), sdr_100ky=100 * g.n_all.sum() / g.w.sum()))
bt = pd.DataFrame(rows); bt.round(2).to_csv(f"{TAB}/y_eski_yeni_ham.csv", index=False); P(md(bt.round(1)))
tot = [dict(senaryo="ESKI", ucak=old_ty.groupby(["manufacturer", "tail"]).ngroups, ucak_yil=old_ty.w.sum(), sdr=len(old_ev))]
for s in SC: tot.append(dict(senaryo=s, ucak=panel[s].aircraft_id.nunique(), ucak_yil=panel[s].w.sum(), sdr=int(panel[s].n_all.sum())))
P("\nToplam:\n"); P(md(pd.DataFrame(tot).round(1)))
un = pd.concat([pd.read_csv(f"{TAB}/y_unknown_yas_eksik_pay_{s}.csv") for s in SC]); un.to_csv(f"{TAB}/y_unknown_yas_eksik_pay.csv", index=False)
P("\nUNKNOWN isletmeci (M3'ten cikarilan) ve takvim yasi eksik (M3'ten cikarilan) pay, uretici ve govde bazinda:\n"); P(md(un.round(1)))
srcs = pd.concat([panel[s].assign(senaryo=s).groupby(["senaryo", "op_kaynak"]).w.sum().rename("ucak_yil").reset_index() for s in SC]); P("\nIsletmeci kaynagi (ucak-yili):\n"); P(md(srcs.round(0)))
P("\nIsletmeci esleme tablosu: results/tables/isletmeci_esleme.csv (sahip adi -> OperatorDesignator; SDR operatoruyle uyum son sutunlarda).\n")
# ----------------- (c) M3 yan yana
eski = pd.read_csv("results/tables/05_nb_regresyon_IRR.csv") if False else None
oldreg = pd.read_csv(f"{W}/base/results/tables/05_nb_regresyon_IRR.csv"); oldreg = oldreg[oldreg.model.str.startswith("M3")]
OCM = {"n_disr": "Aksatan olay (tedbir uygulanan)", "n_fail": "Sistem+motor arızası (yapı hariç)"}
def row_old(body, oc):
    r = oldreg[(oldreg.govde == ("Dar gövde" if body == "Dar" else "Geniş gövde")) & (oldreg.sonuc == OCM[oc])].iloc[0]
    return r.IRR_Airbus_vs_Boeing, r.ga_alt, r.ga_ust
def fmt(i, l, h): return "n/a" if i != i else f"{i:.3f} ({l:.3f}-{h:.3f})"
P("## (c) M3: eski ve ALT/MERKEZ/UST (IRR Airbus/Boeing, %95 GA, aircraft_id kumeli)\n")
cr = []
for body in ["Dar", "Genis"]:
    for oc in ["n_disr", "n_fail"]:
        r = dict(govde=body, sonuc=oc, ESKI_M3=fmt(*row_old(body, oc)))
        for s in SC:
            for lab, key in [("M3", "M3 (yil+isletmeci+takvim yasi)"), ("ARA", "ARA: yeni payda + eski saat yasi")]:
                x = mod[(mod.senaryo == s) & (mod.govde == body) & (mod.sonuc == oc) & (mod.model == key)].iloc[0]
                r[f"{s}_{lab}"] = fmt(x.IRR, x.lo, x.hi) + ("" if x.durum == "TAMAM" else " BASARISIZ")
        cr.append(r)
P(md(pd.DataFrame(cr)))
P("\nM0 (ham, M3 ornegi) ve ornek etkisi (ARA ornegi, takvim yasi):\n")
cr2 = []
for body in ["Dar", "Genis"]:
    for oc in ["n_disr", "n_fail"]:
        r = dict(govde=body, sonuc=oc)
        for s in SC:
            for lab, key in [("M0_tum", "M0 ham (tum satirlar)"), ("M0_M3orn", "M0 ham (M3 ornegi)"), ("ARA_orn_takvim", "ARA ornegi, M3 takvim yasi (ornek etkisi)")]:
                x = mod[(mod.senaryo == s) & (mod.govde == body) & (mod.sonuc == oc) & (mod.model == key)].iloc[0]
                r[f"{s}_{lab}"] = fmt(x.IRR, x.lo, x.hi)
        cr2.append(r)
P(md(pd.DataFrame(cr2)))
P("\nOkuma: ESKI -> ARA farki paydadan (ayni saat-yasi, yeni payda), ARA -> M3 farki yastan (takvim yasi) ve ornek degisiminden gelir; 'ARA ornegi, takvim yasi' satiri ornek etkisini ayirir.\n")
# ----------------- (d) alt modeller
P("## (d) Yolcu, iki ureticiyi isleten, tek isletmeci, 07b\n")
def show(grup, models=None):
    d = mod[mod.grup == grup].copy(); d["IRR (GA)"] = [fmt(a, b, c) + ("" if e == "TAMAM" else " BASARISIZ") for a, b, c, e in zip(d.IRR, d.lo, d.hi, d.durum)]
    cols = ["senaryo", "govde", "sonuc", "model", "n_ucak", "n_satir", "IRR (GA)"]
    return d[cols].sort_values(["govde", "sonuc", "model", "senaryo"])
P("### Yolcu ve iki ureticiyi isleten (M3)\n"); P(md(show("SENS")))
P("\n### Tek isletmeci (Delta/United/American; ham ve yil+takvim yasi)\n"); P(md(show("TEK")))
P("\n### 07b kati eslestirme (NG/ceo ve MAX/neo; her nesilde >=30 ucak-yili olan isletmeciler)\n"); P(md(show("07b")))
oldb = pd.read_csv(f"{W}/base/results/tables/07b_nesil_kati_eslestirme_IRR.csv")
ob = oldb[oldb.boeing.isin(["B737 NG", "B737 MAX"]) & oldb.sonuc.isin(OCM.values())][["boeing", "sonuc", "isletmeciler", "IRR_Airbus_vs_Boeing", "ga_alt", "ga_ust"]]
P("\nEski 07b (karsilastirma icin):\n"); P(md(ob.round(3)))
# ----------------- (e) LOOO
P("\n## (e) Leave-one-operator-out (M3; her seferinde bir isletmeci cikarilir)\n")
rows = []
for (s, b, oc), g in looo.groupby(["senaryo", "govde", "sonuc"]):
    ok = g[g.durum == "TAMAM"]; bas = int((g.durum != "TAMAM").sum())
    mn, mx = ok.loc[ok.IRR.idxmin()], ok.loc[ok.IRR.idxmax()]
    rows.append(dict(senaryo=s, govde=b, sonuc=oc, n_cikarma=len(g), basarisiz=bas, IRR_min=f"{mn.IRR:.3f} (-{mn.disarida})", IRR_max=f"{mx.IRR:.3f} (-{mx.disarida})",
                     GA_alt_min=round(ok.lo.min(), 3), GA_ust_max=round(ok.hi.max(), 3), hepsi_GA_1i_icerir=bool(((ok.lo <= 1) & (ok.hi >= 1)).all()), hepsi_GA_alt_gt1=bool((ok.lo > 1).all())))
lo_s = pd.DataFrame(rows); lo_s.to_csv(f"{TAB}/y_looo_ozet.csv", index=False); P(md(lo_s))
rowsy = []
for (s, b, oc), g in looo_y.groupby(["senaryo", "govde", "sonuc"]):
    ok = g[g.durum == "TAMAM"]
    rowsy.append(dict(senaryo=s, govde=b, sonuc=oc, n_cikarma=len(g), basarisiz=int((g.durum != "TAMAM").sum()), IRR_min=round(ok.IRR.min(), 3), IRR_max=round(ok.IRR.max(), 3), GA_alt_min=round(ok.lo.min(), 3), GA_ust_max=round(ok.hi.max(), 3)))
P("\nYalniz yolcu alt orneginde LOOO (karar F4 icin):\n"); P(md(pd.DataFrame(rowsy)))
# ----------------- (f) karar
F = [("F1 Dar govde aksatan olay (M3)", "M0_M3", "M3 (yil+isletmeci+takvim yasi)", "Dar", "n_disr", 0.97, 1.03, "ci1", False),
     ("F2 Dar govde sistem+motor (M3)", "M0_M3", "M3 (yil+isletmeci+takvim yasi)", "Dar", "n_fail", 0.98, 1.09, "ci1", False),
     ("F3 Genis govde sistem+motor (M3)", "M0_M3", "M3 (yil+isletmeci+takvim yasi)", "Genis", "n_fail", 1.54, 1.81, "lo1", False),
     ("F4 Genis govde yolcu aksatan olay (M3 yolcu)", "SENS", "yalniz yolcu (M3)", "Genis", "n_disr", 0.92, 1.32, "ci1", True)]
dec = []
def cond(x, lo_b, hi_b, kind):
    if x.durum != "TAMAM": return None, 0
    inband = lo_b <= x.IRR <= hi_b
    ci = (x.lo <= 1 <= x.hi) if kind == "ci1" else (x.lo > 1)
    ok = inband and ci
    if ok: return True, 0
    if x.IRR < lo_b: d = -1
    elif x.IRR > hi_b: d = 1
    else: d = (1 if x.IRR > 1 else -1) if kind == "ci1" else -1
    return False, d
for nm, grp, model, body, oc, lb, hb, kind, yol in F:
    res, dirs, det = [], [], []
    for s in SC:
        x = mod[(mod.senaryo == s) & (mod.grup == grp) & (mod.model == model) & (mod.govde == body) & (mod.sonuc == oc)].iloc[0]
        c, d = cond(x, lb, hb, kind); res.append(c); dirs.append(d); det.append(f"{s}: {fmt(x.IRR, x.lo, x.hi)} -> {'SAGLANDI' if c else ('MODEL YOK' if c is None else 'SAGLANMADI')}")
        L = (looo_y if yol else looo); g = L[(L.senaryo == s) & (L.govde == body) & (L.sonuc == oc) & (L.durum == "TAMAM")]
        if kind == "lo1": pres = bool((g.IRR > 1).all() and (g.lo > 1).all())
        else: pres = bool(g.IRR.between(lb, hb).all())
        yon = bool(((g.lo <= 1) & (g.hi >= 1)).all()) if kind == "ci1" else bool((g.lo > 1).all())
        det[-1] += f"; LOOO IRR {g.IRR.min():.3f} (-{g.loc[g.IRR.idxmin()].disarida}) .. {g.IRR.max():.3f} (-{g.loc[g.IRR.idxmax()].disarida}) (bant icinde kalma: {'korundu' if pres else 'KORUNMADI'}; yalniz-yon okumasi [tum GA'lar " + ("1'i iceriyor" if kind == "ci1" else "1'in ustunde") + f"]: {'korundu' if yon else 'KORUNMADI'})"
        res[-1] = res[-1]; dirs[-1] = dirs[-1]
        if not pres: res.append("looo_bozuk")
    if any(r is None for r in res): st = "BELIRSIZ"
    elif all(r is True for r in res): st = "AYAKTA"
    elif "looo_bozuk" in res and any(r is True for r in res): st = "BELIRSIZ"
    elif all(r is False or r == "looo_bozuk" for r in res) and len({d for d in dirs}) == 1 and 0 not in dirs and not any(r is True for r in res): st = "DEGISTI"
    else: st = "BELIRSIZ"
    dec.append(dict(bulgu=nm, esik=f"IRR {lb}-{hb}; GA " + ("1'i icerir" if kind == "ci1" else "alt sinir > 1"), karar=st, ayrinti=" | ".join(det)))
dd = pd.DataFrame(dec); dd.to_csv(f"{TAB}/y_karar_tablosu.csv", index=False)
P("\n## (f) Karar tablosu (esikler sartname 8'deki gibi, degistirilmeden; 'iki senaryoda da' = uc senaryoda da)\n")
P("Kural (sonuc gorulmeden kodlandi): AYAKTA = kosul ALT, MERKEZ ve UST'te saglanir ve LOOO'da (tum isletmeci cikarmalari) IRR ayni esik bandinda kalir (F3 icin tum LOOO IRR>1 ve GA alt>1). DEGISTI = uc senaryoda da kosul saglanmaz ve sapma yonu ayni (bant disi ust/alt; banttaysa GA kosulu). Aksi halde ya da model tahmin edilemediyse BELIRSIZ.\n")
for r in dec: P(f"- **{r['bulgu']}** ({r['esik']}): **{r['karar']}**\n  - {r['ayrinti']}")
# ----------------- (g) kabul testleri
P("\n## (g) Kabul testleri\n")
# T1
n_old = len(old_ev); n_air = old_ty.groupby(["manufacturer", "tail"]).ngroups; ayr = old_ty.w.sum()
T(1, "Eski kodla 306.764 SDR, 7.253 ucak, 34.679 ucak-yili", n_old == 306764 and n_air == 7253 and round(ayr) == 34679, f"SDR {n_old:,}; ucak (uretici,tescil) {n_air:,}; ucak-yili {ayr:,.1f} (W/base, kod degistirilmeden)")
# T2
S = pd.read_parquet(f"{OUT}/y_sdr_all.parquet"); R = pd.read_parquet(f"{OUT}/y_rec_int.parquet")
US = re.compile(r"^[1-9][0-9]{0,4}[A-Z]{0,2}$"); d2 = []
for fam, n_exp, k_exp in [("B767", 647, 36), ("B787", 223, 27)]:
    ts = pd.Series(S[S.fam_sdr == fam].tail_c.dropna().unique()); n_tail = len(ts); k_fmt = int((~ts.str.match(US)).sum())
    Mx = M[M.fam_sdr == fam]; notfaa = set(ts) - set(R[R.gen == fam].tl); noacc = set(ts) - set(Mx[Mx.kabul].tail_c) - set(Mx[Mx.kabul].tail_final)
    ot = set(old_ev[old_ev.family == fam]["tail"]); d2.append(dict(aile=fam, ham_tescil=n_tail, beklenen=n_exp, bicim_sorunlu=k_fmt, beklenen_supheli=k_exp, FAA_gen_listesinde_yok=len(notfaa),
        hic_kabul_edilmeyen=len(noacc), eski_sdr_ba_tescil=len(ot), ham_ama_eskide_yok=len(ts[~ts.isin(ot)]), eski_ama_hamda_yok=len(ot - set(ts))))
d2 = pd.DataFrame(d2); ok2 = bool((d2.ham_tescil == d2.beklenen).all() and (d2.bicim_sorunlu == d2.beklenen_supheli).all())
T(2, "Ham 767/787: 647/36 ve 223/27; makaledeki 642/218 farki", ok2, "ham tescil sayilari ve bicim sorunlari asagidaki tabloda; 787 sayilari tutuyor, 767 tutmuyor" if not ok2 else "tutuyor")
P("Test 2 ayrinti (ham = model kodundan 767/787 ayrilan kayitlarin farkli tescilleri, bos tescil haric):\n"); P(md(d2))
x = S[S.fam_sdr == "B767"]; extra767 = sorted(set(x.tail_c.dropna()) - set(old_ev[old_ev.family == "B767"]["tail"])); extra787 = sorted(set(S[S.fam_sdr == "B787"].tail_c.dropna()) - set(old_ev[old_ev.family == "B787"]["tail"]))
for nm, ex in [("B767", extra767), ("B787", extra787)]:
    for t_ in ex:
        sub = S[S.tail_c == t_]; P(f"- {nm} ham ama eski analizde yok: {t_} ({len(sub)} kayit; tarih/tescil gecerli={bool(sub.gecerli.all())}; modeller {sorted(set(sub.AircraftModel.dropna()))[:3]}; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)")
P("\nNot: 767 icin bicim kuraliyla bulunan sorunlu tescil sayisi 36 degil; 36'nin tanimi sartnamede verilmemis (DOGRULANMADI), bu yuzden test KALDI olarak birakildi.\n")
# T3
cs = M.kod.value_counts(); tot_ok = (M.kod.str.startswith("A_").sum() + M.kod.str.startswith("C_").sum() + M.kod.str.startswith("Q_").sum() + M.kod.str.startswith("X_").sum())
T(3, "Kabul+duzeltilen+dislanan toplami = mukerrersiz baslangic", tot_ok == 307607 == len(M), f"A {M.kod.str.startswith('A_').sum():,} + C {M.kod.str.startswith('C_').sum():,} + Q {M.kod.str.startswith('Q_').sum():,} + X {M.kod.str.startswith('X_').sum():,} = {tot_ok:,} (baslangic 307.607)")
# T4
K = M[M.kabul]; Rr = R.set_index("rid")
k_ok = K.aircraft_id.notna().all() and K.rid.notna().all() and K.OperatorControlNumber.is_unique
rr = Rr.loc[K.rid.astype(int)]; in_per = ((K.date.values >= rr.ust_start.values) & (K.date.values <= rr.end.values)).all() and (rr.aircraft_id.values == K.aircraft_id.values).all()
T(4, "Her kabul edilen SDR tam bir ucak ve gecerli doneme bagli", bool(k_ok and in_per), f"{len(K):,} SDR; aircraft_id/rid dolu ve tekil kontrol no: {k_ok}; tarih donem icinde ve kayit ayni ucaga ait: {bool(in_per)}")
# T5
bad5 = {}
for s in SC:
    r = y4.build_panel(R, K.groupby("rid").date.min(), s); r = r[r.dislan.isin(["", "pencere_oncesi_bitti(analiz disi, sorun degil)"]) | (r.dislan == "")]
    r = r[~r.dislan.str.startswith("pencere_oncesi")]; nd = 0
    for aid, g in r.groupby("aircraft_id"):
        mark = np.zeros((W1 - W0).days + 1, dtype=bool)
        for a, b in zip(g.start, g.end):
            a = max(a, W0); b = min(b, W1)
            if a <= b: mark[(a - W0).days:(b - W0).days + 1] = True
        nd += mark.sum()
    pn = panel[s].days.sum(); bad5[s] = (int(nd), int(pn))
T(5, "Ayni aircraft_id ve gun icin mukerrer exposure sifir", all(a == b for a, b in bad5.values()), "bagimsiz gun-bitmap toplami vs panel gunleri: " + "; ".join(f"{s} {a:,} / {b:,}" for s, (a, b) in bad5.items()))
# T6
w_ok = True; det6 = []
for s in SC:
    p = panel[s]; full = p[p.year <= 2025]; mx = full.groupby("year").w.max(); w26 = p[p.year == 2026].w.max()
    ok = bool((mx == 1.0).all() and abs(w26 - 258 / 365) < 1e-12 and (p.w <= 1).all() and (p[p.year == 2026].w <= 258 / 365 + 1e-12).all()); w_ok &= ok
    det6.append(f"{s}: max w 2020-2025 = {mx.min():.0f}-{mx.max():.0f}, 2026 = {w26:.6f} (258/365 = {258/365:.6f})")
T(6, "Tam yil w=1, tam 2026 w=258/365", w_ok, "; ".join(det6))
# T7
det7 = []; ok7 = True
for s in SC:
    r = y4.build_panel(R, pd.Series([pd.Timestamp("2099-01-01")], index=[-1]), s); dt = y4.day_table(r.assign(dislan=np.where(r.dislan.str.startswith("pencere_oncesi"), "", r.dislan)))
    ky_e = (dt.days / dt.year.map(y4.YDAYS)).sum(); ky_p = panel[s].w.sum(); same = abs(ky_e - ky_p) < 1e-9; ok7 &= same
    det7.append(f"{s}: SDR bos {ky_e:,.1f} vs SDR'li {ky_p:,.1f} ucak-yili ({'ayni' if same else 'FARKLI'})")
T(7, "SDR tablosu bosaltilinca panel ucak-yili degismemeli", ok7, "; ".join(det7) + (" | ALT ve MERKEZ baslangici ilk SDR tarihini kullandigi icin (karar 3, sartnamenin 7. maddesiyle celisir) fark BEKLENEN; UST degismez" if not ok7 else ""))
# T8
ok8 = True; d8 = []
for m in ["Boeing", "Airbus"]:
    v = {s: panel[s][panel[s].mfr == m].w.sum() for s in SC}; o = v["ALT"] <= v["UST"] + 1e-9 and v["MERKEZ"] <= v["UST"] + 1e-9 and v["ALT"] <= v["MERKEZ"] + 1e-9; ok8 &= o
    d8.append(f"{m}: ALT {v['ALT']:,.1f} <= MERKEZ {v['MERKEZ']:,.1f} <= UST {v['UST']:,.1f}")
for b in ["Dar", "Genis"]:
    for m in ["Boeing", "Airbus"]:
        v = {s: panel[s][(panel[s].mfr == m) & (panel[s].body == b)].w.sum() for s in SC}; ok8 &= v["ALT"] <= v["UST"] + 1e-9
T(8, "Her ureticide ALT exposure <= UST", ok8, "; ".join(d8))
# T9
ev = M[M.kabul].copy(); a = ev.ata
mak = a.between(21, 49) | a.between(71, 80)
old_fail = ev.ata_group.isin(["Sistemler (21-46)", "Motor/APU (49,71-80)"])
d9 = dict(eski_n_fail_olay=int(old_fail.sum()), makale_tanimi_n_fail=int(mak.sum()), eski_olup_makalede_degil=int((old_fail & ~mak).sum()), makalede_olup_eskide_degil=int((~old_fail & mak).sum()),
          Sistemler_etiketli_ATA_21_49_disi=int(((ev.ata_group == "Sistemler (21-46)") & ~a.between(21, 49)).sum()), Motor_etiketli_ATA61=int((a == 61).sum()), ATA47_48_Sistemler=int(a.isin([47, 48]).sum()))
P("\nTest 9 ayrinti: " + str(d9)); op = ev[old_fail & ~mak].ata.value_counts().head(8).to_dict(); P(f"Eski n_fail icinde ama makale tanimi (ATA 21-49 ve 71-80) disindaki en sik ATA kodlari: {op}")
T(9, "ata_group ile makaledeki ATA 21-49 ve 71-80 tanimi uyusmazligini raporla", True, f"raporlandi: eski n_fail {d9['eski_n_fail_olay']:,} vs makale tanimi {d9['makale_tanimi_n_fail']:,}; uyusmayan {d9['eski_olup_makalede_degil']:,} (eski fazla) / {d9['makalede_olup_eskide_degil']:,} (eski eksik). Olay tanimi degistirilmedi (karar 1). UYUSMAZLIK " + ("VAR" if d9["eski_olup_makalede_degil"] + d9["makalede_olup_eskide_degil"] > 0 else "YOK"))
# T10
allm = pd.concat([mod, looo, looo_y]); nb = allm[allm.durum != "TAMAM"]; badci = allm[(allm.durum == "TAMAM") & ~((allm.lo > 0) & (allm.hi > allm.lo) & np.isfinite(allm.lo))]
T(10, "Yakinsamayan/gecersiz GA veren model BASARISIZ isaretlenir", len(badci) == 0, f"toplam {len(allm):,} model; BASARISIZ isaretli {len(nb)}; TAMAM ama gecersiz GA {len(badci)}")
if len(nb): P("\nBASARISIZ modeller:\n"); P(md(nb[["senaryo", "grup", "govde", "sonuc", "model", "disarida", "yontem"]].fillna("") if "disarida" in nb else nb[["senaryo", "grup", "govde", "sonuc", "model", "yontem"]]))
tdf = pd.DataFrame(tests, columns=["test", "ad", "sonuc", "ayrinti"]); tdf.to_csv(f"{TAB}/y_kabul_testleri.csv", index=False)
P("\n"); P(md(tdf))
open(f"{W}/is/sonuc_rapor.md", "w", encoding="utf-8").write(buf.getvalue())
print(buf.getvalue()[-9000:])
