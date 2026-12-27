"""z_*.csv dosyalarindan rapor metni uretir: is/ek_analiz_rapor.md ve (--foy) makale/veri_foyu.md sonuna '## 20. Ek analizler'. cwd = yeni/"""
import sys, io
import numpy as np, pandas as pd
T = "results/tables/"
def n(x, d=3):
    if x is None or (isinstance(x, float) and not np.isfinite(x)): return "-"
    return f"{x:.{d}f}".replace(".", ",")
def pv(x):
    if x is None or not np.isfinite(x): return "-"
    return "<0,001" if x < 0.001 else n(x, 3)
def ci(r): return f"{n(r['IRR'])} ({n(r['lo'])}-{n(r['hi'])})" if np.isfinite(r["IRR"]) else "-"
def tbl(h, rows):
    s = "| " + " | ".join(h) + " |\n|" + "|".join(["---"] * len(h)) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s + "\n"
OC = {"n_disr": "aksatan olay", "n_fail": "sistem+motor arizasi"}; BD = {"Dar": "Dar", "Genis": "Geniş"}
o = io.StringIO(); w = o.write
# ---------- A
w("### A. NG/A320ceo, işletmeci bazında\n\nYöntem: NB2, offset log(w), küme uçak; ayrı model `airbus + C(year) + C(age5)`, yaş grubu yalnız iki üretici de en az 20 uçak-yılıysa; ortak model `airbus*C(op) + C(year) + C(age5)`, Wald = airbus x işletmeci terimleri birlikte sıfır. IRR = Airbus / Boeing.\n\n")
for sc in ["MERKEZ", "UST"]:
    a = pd.read_csv(f"{T}z_A_isletmeci_{sc}.csv"); w(f"**{sc}, ayrı işletmeci modelleri** (kaynak: z_A_isletmeci_{sc}.csv)\n\n")
    rows = []
    for _, r in a.iterrows():
        rows.append([OC[r.sonuc], r.ad, n(r.NG_ky, 1), n(r.ceo_ky, 1), r.yas_gruplari, ci(r), pv(r.p), r.durum if r.durum != "BASARISIZ" else f"BASARISIZ ({r.yontem})"])
    w(tbl(["Sonuç", "İşletmeci", "NG uçak-yılı (modelde)", "ceo uçak-yılı (modelde)", "Yaş grupları", "IRR (%95 GA)", "p", "Durum"], rows))
    j = pd.read_csv(f"{T}z_A_ortak_{sc}.csv"); k = pd.read_csv(f"{T}z_A_karar_{sc}.csv")
    w(f"**{sc}, ortak model Wald ve karar** (kaynak: z_A_ortak_{sc}.csv, z_A_karar_{sc}.csv)\n\n")
    w(tbl(["Sonuç", "İşletmeciler", "chi2", "sd", "Wald p", "Karar"], [[OC[r.sonuc], r.isletmeciler, n(r.chi2, 1), int(r.df), pv(r.wald_p), kk.karar] for (_, r), (_, kk) in zip(j.iterrows(), k.iterrows())]))
    s = pd.read_csv(f"{T}z_A_kati_looo_{sc}.csv"); w(f"**{sc}, NG/ceo katı eşleştirme, her işletmeci sırayla çıkarıldı** (kaynak: z_A_kati_looo_{sc}.csv; son iki sütun aynı kalan işletmecilerde airbus x işletmeci modeli)\n\n")
    w(tbl(["Sonuç", "Çıkarılan", "Kalan", "IRR (%95 GA)", "p", "Etkileşim Wald p", "Karar"], [[OC[r.sonuc], r.cikarilan, r.kalan_isletmeciler, ci(r), pv(r.p), pv(r.etkilesim_wald_p), r.etkilesim_karar] for _, r in s.iterrows()]))
# ---------- B
w("### B. Payda etkisini ayırma\n\nVaryant 1 tam panel, 2 hiç SDR'si olmayan uçaklar çıkarılmış, 3 ayrıca her uçak ilk ve son SDR yılı arasına kısıtlı. Ham oran = Airbus / Boeing aksatan ya da arıza sayısı oranı (100 uçak-yılı başına). op_grp her varyantın M3 örneğinde (iki gövde birlikte) 30 uçak-yılı eşiğiyle kurulur.\n\n")
for sc in ["MERKEZ", "UST"]:
    m = pd.read_csv(f"{T}z_B_modeller_{sc}.csv"); w(f"**{sc}** (kaynak: z_B_modeller_{sc}.csv)\n\n"); rows = []
    for (v, b, oc), g in m.groupby(["varyant", "govde", "sonuc"], sort=False):
        g0 = g[g.model.str.startswith("M0")].iloc[0]; g3 = g[g.model == "M3"].iloc[0]
        rows.append([v, BD[b], OC[oc], n(g0.ham_oran), ci(g0), ci(g3), n(g3.n_satir, 0), g3.durum])
    w(tbl(["Varyant", "Gövde", "Sonuç", "Ham oran", "M0 IRR (GA)", "M3 IRR (GA)", "M3 satır", "Durum"], rows))
    k = pd.read_csv(f"{T}z_B_karar_{sc}.csv"); w(f"**{sc} karar** (kaynak: z_B_karar_{sc}.csv; ölçüt: M3 IRR farkı < %5)\n\n")
    w(tbl(["Gövde", "Sonuç", "IRR 1", "IRR 2", "IRR 3", "Fark 1-2 (%)", "Fark 1-3 (%)", "Karar"], [[BD[r.govde], OC[r.sonuc], n(r.IRR_1), n(r.IRR_2), n(r.IRR_3), n(r.fark_1_2_yuzde, 2), n(r.fark_1_3_yuzde, 2), r.karar] for _, r in k.iterrows()]))
# ---------- C
w("### C. İşletmeci düzeyinde jackknife (MERKEZ)\n\nDelete-one-cluster, küme = gerçek işletmeci kodu (DIGER içindekiler dahil), op_grp tam örnekte sabit; Var = (G-1)/G x toplam (b_g - b_tam)^2; t(G-1) ile GA ve p. Her tekrar tam örnek katsayılarından başlatıldı, yakınsama her tekrarda kontrol edildi. Kaynak: z_C_jackknife_MERKEZ.csv (tekrarlar: z_C_tekrarlar_MERKEZ.csv).\n\n")
c = pd.read_csv(f"{T}z_C_jackknife_MERKEZ.csv"); ad = {"Dar": "Dar", "Dar_yolcu": "Dar, yalnız yolcu", "Genis": "Geniş", "Genis_yolcu": "Geniş, yalnız yolcu", "NG_ceo": "NG/ceo katı"}
w(tbl(["Örnek", "Sonuç", "G", "Tam IRR", "Küme-dayanıklı GA", "Jackknife GA", "Jackknife p", "Yakınsamayan", "Durum", "GA 1'i dışlıyor"],
      [[ad[r.set], OC[r.sonuc], int(r.G), n(r.IRR_kume_dayanikli), f"{n(r.lo_kume)}-{n(r.hi_kume)}", f"{n(r.lo)}-{n(r.hi)}" if r.durum == "TAMAM" else "-", pv(r.p), int(r.yakinsamayan_tekrar), r.durum,
        ("evet" if r.GA_1i_dislar else "hayır") if r.durum == "TAMAM" else "-"] for _, r in c.iterrows()]))
# ---------- D
w("### D. İşletmeci atamasının doğruluğu (MERKEZ)\n\nSDR'den işletmecisi bilinen uçak-yıllarda o yılın işletmecisi gizlendi. (i) aynı tescil döneminde en yakın başka SDR yılı; (ii) tescil sahibi adı (18 havayolu deseni). Kaynak: z_D_dogruluk_MERKEZ.csv, z_D_uzaklik_MERKEZ.csv.\n\n")
d = pd.read_csv(f"{T}z_D_dogruluk_MERKEZ.csv")
w(tbl(["Yöntem", "Gövde", "Üretici", "Satır", "Kapsam (%)", "Doğruluk (%)"], [[r.yontem, r.govde, r.uretici, int(r.satir), n(r.kapsam_pay, 1), n(r.dogruluk, 1)] for _, r in d.iterrows()]))
u = pd.read_csv(f"{T}z_D_uzaklik_MERKEZ.csv"); u = u[(u.govde == "Tum")]
w("Yöntem (i), yıl uzaklığına göre (tüm gövde ve üreticiler):\n\n"); w(tbl(["Yıl uzaklığı", "Satır", "Doğru", "Doğruluk (%)"], [[r.yil_uzakligi, int(r.satir), int(r.dogru), n(r.dogruluk, 1)] for _, r in u.iterrows()]))
u = pd.read_csv(f"{T}z_D_uzaklik_MERKEZ.csv"); u = u[u.govde != "Tum"]
w("Yöntem (i), uzaklık x gövde x üretici (kaynak: z_D_uzaklik_MERKEZ.csv):\n\n"); w(tbl(["Yıl uzaklığı", "Gövde", "Üretici", "Satır", "Doğruluk (%)"], [[r.yil_uzakligi, BD[r.govde], r.uretici, int(r.satir), n(r.dogruluk, 1)] for _, r in u.iterrows()]))
s = pd.read_csv(f"{T}z_D_saglam_m3_MERKEZ.csv"); w("Sağlam M3 (yalnız işletmecisi o yılın SDR'sinden ya da sahip adından gelen satırlar), kaynak: z_D_saglam_m3_MERKEZ.csv\n\n")
w(tbl(["Gövde", "Sonuç", "Model", "Satır", "IRR (GA)", "p", "Fark tam M3'e göre (%)"], [[BD[r.govde], OC[r.sonuc], r.model, int(r.n_satir), ci(r), pv(r.p), n(r.IRR_fark_yuzde_tam_a_gore, 1)] for _, r in s.iterrows()]))
# ---------- E
w("### E. Saat tabanlı yaş\n\nKullanım yoğunluğu y4_panel.py ile aynı kodla uçak SDR'lerinden yeniden ölçüldü (200-6000 saat/yıl dışı atılır); ölçülemeyen uçak gövde x üretici medyanıyla dolu satırdır. Model örneği: M3 satırları, ölçülen kullanım, saat yaşı bilinen. Her iki yaş tanımı aynı satırlarda. Yaş duyarlılığı ölçütü: Geniş n_fail, takvim yaşı IRR'si saat yaşı IRR'sinden en az %5 düşük.\n\n")
for sc in ["MERKEZ", "UST"]:
    e = pd.read_csv(f"{T}z_E_kullanim_pay_{sc}.csv"); w(f"**{sc}, medyanla doldurulan pay** (kaynak: z_E_kullanim_pay_{sc}.csv)\n\n")
    w(tbl(["Gövde", "Üretici", "Satır", "Uçak", "Medyanlı satır (%)", "Medyanlı uçak-yılı (%)", "Medyanlı uçak (%)"], [[BD[r.govde], r.uretici, int(r.satir), int(r.ucak), n(r.medyanla_dolu_satir_pay, 1), n(r.medyanla_dolu_ucak_yil_pay, 1), n(r.medyanla_dolu_ucak_pay, 1)] for _, r in e.iterrows()]))
    m = pd.read_csv(f"{T}z_E_modeller_{sc}.csv"); k = pd.read_csv(f"{T}z_E_karar_{sc}.csv"); w(f"**{sc}, M3 saat yaşı ve takvim yaşı** (kaynak: z_E_modeller_{sc}.csv, z_E_karar_{sc}.csv)\n\n"); rows = []
    for _, r in k.iterrows():
        g = m[(m.govde == r.govde) & (m.sonuc == r.sonuc)]; nn = int(g.n_satir.iloc[0])
        rows.append([BD[r.govde], OC[r.sonuc], nn, ci(g[g.yas == "saat yasi"].iloc[0]), ci(g[g.yas == "takvim yasi"].iloc[0]), n(r.fark_yuzde, 1), r.karar.replace("(ana karar disi) ", "ana karar dışı")])
    w(tbl(["Gövde", "Sonuç", "Satır", "Saat yaşı IRR (GA)", "Takvim yaşı IRR (GA)", "Takvim/saat - 1 (%)", "Karar"], rows))
txt = o.getvalue()
if "--foy" in sys.argv:
    p = "../makale/veri_foyu.md"; s = open(p, encoding="utf-8").read()
    assert "## 20. Ek analizler" not in s
    open(p, "w", encoding="utf-8").write(s.rstrip("\n") + "\n\n## 20. Ek analizler\n\nÖlçütler `is/ek_analiz_plani.md` içinde sonuçlar görülmeden sabitlenmiştir; kodlar `yeni/src/z_A.py ... z_E.py`, tablolar `yeni/results/tables/z_*.csv`. IRR = Airbus / Boeing. Başarısız ya da yakınsamayan model sonuç diye sunulmaz.\n\n" + txt.replace("### ", "### 20."))
else:
    open("../is/ek_analiz_rapor_tablolar.md", "w", encoding="utf-8").write(txt)
