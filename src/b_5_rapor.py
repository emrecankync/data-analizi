"""BTS plani, adim 5: b_*.csv -> ../is/bts_rapor.md. Calistirma (cwd = yeni/): python -I -X utf8 src/b_5_rapor.py"""
import numpy as np, pandas as pd
TAB = "results/tables"
r = lambda n: pd.read_csv(f"{TAB}/b_{n}.csv")

def fm(v):
    if pd.isna(v): return "-"
    if isinstance(v, (bool, np.bool_)): return "evet" if v else "HAYIR"
    if isinstance(v, (float, np.floating)):
        if v == int(v) and abs(v) < 1e12: return str(int(v))
        return f"{v:.2e}" if abs(v) < 0.001 else (f"{v:.3f}" if abs(v) < 100 else f"{v:.1f}")
    return str(v).replace("|", "/")

def tab(d, cols=None):
    d = d[cols] if cols else d
    return "\n".join(["| " + " | ".join(d.columns) + " |", "|" + "---|" * len(d.columns)] + ["| " + " | ".join(fm(v) for v in row) + " |" for row in d.itertuples(index=False)]) + "\n"

kar = pd.concat([r("kararlar_a1_a4"), r("kararlar_a5"), r("kararlar_divert")], ignore_index=True)
u = kar[kar.senaryo == "UST"]
def get(a, o): return u[(u.analiz == a) & (u.sonuc == o)].karar.iat[0]
def genel(o):
    a, b = get("A2", o), get("A3", o)
    if a == b == "AYAKTA": return "AYAKTA"
    if "DEGERLENDIRILEMEDI" in (a, b): return "DEGERLENDIRILEMEDI"
    if a == b == "CURUDU":
        t = r("a2_isletmeci"); t = t[(t.senaryo == "UST") & (t.sonuc == o)]
        return "CURUDU" if not ((t.lo > 1).any() and (t.hi < 1).any()) else "ZAYIFLADI"
    return "ZAYIFLADI"

fails = []
for n, ad in [("a1", "A1"), ("a2_isletmeci", "A2"), ("a2_ortak", "A2 ortak"), ("a3_isletmeci", "A3"), ("a3_ortak", "A3 ortak"), ("a4_tekrarlar", "A4 tekrar"), ("a5_modeller", "A5")]:
    t = r(n)
    for _, x in t[t.durum != "TAMAM"].iterrows():
        fails.append(dict(analiz=ad, ayrinti=", ".join(f"{k}={fm(v)}" for k, v in x.items() if k in ("senaryo", "sonuc", "isletmeci", "payda", "cikarilan", "model", "durum", "yontem") and pd.notna(v))))

S = []
S.append("# BTS uçuş maruziyeti analizi: sonuç raporu\n\nPlan: `is/bts_plani.md`. Betikler: `yeni/src/b_1..b_5`; tablolar: `yeni/results/tables/b_*.csv`; panel (uçak x ay, UST ve MERKEZ): `yeni/data/processed/b_panel.parquet`.\n"
         "Birincil: UST paneli, n_disr. Destek: n_fail. Duyarlılık: MERKEZ. IRR = Airbus/Boeing. Hiçbir sonuç üretici emniyet üstünlüğü anlamına gelmez.\n")
S.append(f"## 0. Genel hüküm (plan 9.1)\n\n- n_disr (birincil): **{genel('n_disr')}** (A2 {get('A2','n_disr')}, A3 {get('A3','n_disr')}).\n- n_fail (destek): **{genel('n_fail')}** (A2 {get('A2','n_fail')}, A3 {get('A3','n_fail')}).\n")
S.append("## 1. Tüm kararlar\n\n" + tab(kar, ["senaryo", "analiz", "sonuc", "deger", "karar", "not_"]) +
         "\n`deger`: A1 ve A5 için % değişim; A2/A3 için etkileşim Wald p; A4 için jackknife alt sınır; Divert için % fazlalık.\n")
cols = ["senaryo", "sonuc", "payda", "n_satir", "n_ucak", "olay", "maruziyet", "IRR", "lo", "hi", "p", "durum"]
S.append("## 2. A1: dar gövdede payda etkisi\n\n" + tab(r("a1"), cols) +
         "\nW = etkin aylardaki tescil süresi (uçak-yılı), D = kalkış, M = etkin ay, H = blok saat. `*_H_ortak`: blok toplamı boş/sıfır uçak-ayları atılıp satırlar yeniden kurulmuş örnek.\n\n"
         "### Tam uygun aydan etkin aya örneklem geçişi (aynı uçak-yılları, W paydası; saf payda etkisine katılmaz)\n\n" + tab(r("a1_gecis")))
S.append("## 3. A2: işletmeci heterojenliği (dar gövde, D)\n\n" + tab(r("a2_isletmeci"), ["senaryo", "sonuc", "ad", "n_satir", "n_ucak", "airbus_W", "boeing_W", "IRR", "lo", "hi", "p", "durum"]) + "\n" +
         tab(r("a2_ortak"), ["senaryo", "sonuc", "isletmeciler", "n_satir", "chi2", "df", "wald_p", "durum"]))
S.append("## 4. A3: 737 NG / A320ceo, ortak yaş (D)\n\n" + tab(r("a3_isletmeci"), ["senaryo", "sonuc", "ad", "yas", "n_satir", "airbus_W", "boeing_W", "IRR", "lo", "hi", "p", "durum"]) + "\n" +
         tab(r("a3_ortak"), ["senaryo", "sonuc", "isletmeciler", "n_satir", "chi2", "df", "wald_p", "durum"]))
S.append("## 5. A4: işletmeci jackknife (A1 D modeli)\n\n" + tab(r("a4_jackknife"), ["senaryo", "sonuc", "G", "IRR", "lo", "hi", "cikarma_min", "cikarma_max", "eksik_tekrar", "durum"]) +
         "\n" + tab(r("a4_tekrarlar").query("senaryo=='UST'"), ["sonuc", "cikarilan", "op_W", "IRR", "durum"]))
S.append("## 6. A5: B-43 envanteri (2020-2025, yıllık W, UST)\n\n" + tab(r("b43_eslesme")) + "\n" +
         tab(r("a5_modeller"), ["model", "sonuc", "n_satir", "n_ucak", "airbus_W", "boeing_W", "olay", "IRR", "lo", "hi", "p", "durum"]))
p = r("etkin_disi_pay")
x = p[(p.senaryo == "UST") & p.sonuc.isin(["n_disr", "n_fail"])]
x = x[(x.isletmeci == "tum") | (x.sdr_uygun_ay >= 30)]
S.append("## 7. Etkinlik dışı SDR payı (plan 3.4; en az bir etkin ayı olan uçak-yılları, UST)\n\nİşletmeci satırlarında yalnız en az 30 SDR olanlar (tamamı CSV'de). Pay %.\n\n" +
         tab(x, ["uretici", "isletmeci", "sonuc", "sdr_uygun_ay", "sdr_sifir_kalkis", "sdr_bts_yok", "pay_sifir_kalkis", "pay_bts_yok", "etkin_disi_pay", "ay_etkin", "ay_bts_yok"]) +
         "\n### Hiç BTS eşleşmesi olmayan uçaklar\n\n" + tab(r("hic_eslesmeyen")) + "\n### Uçuş eşleştirme özeti\n\n" + tab(r("eslesme_ozeti").set_index("senaryo").T.reset_index().rename(columns={"index": "kalem"})))
d = r("atama_dogrulama")
S.append("## 8. Bağımsız işletmeci doğrulaması (plan 6)\n\nKod eşlemesi (koda sabit yazıldı): `b_isletmeci_kod_esleme.csv`. Eşlemesi olmayan dış kod yanlış sayılmadı. Karışıklık matrisi: `b_atama_karisiklik.csv`.\n\n" +
         tab(d, ["senaryo", "kaynak", "kademe", "sdr", "ucak_yil", "dis_kaynakta", "kapsam_pct", "esleme_kodu_yok", "karsilastirilan", "dogru", "dogru_pct"]) +
         "\n### UNKNOWN kayıtlarının çözülebilen payı\n\n" + tab(r("atama_unknown")))
k = pd.read_csv(f"{TAB}/b_atama_karisiklik.csv")
km = k[(k.senaryo == "UST") & (k.op != "UNKNOWN") & (k.op != k.dis)].groupby(["kaynak", "op", "dis"], as_index=False).ucak_yil.sum().sort_values("ucak_yil", ascending=False).head(15)
S.append("### En büyük uyuşmazlık hücreleri (UST; op = eski atama, dis = dış kaynak)\n\n" + tab(km))
S.append("## 9. Divert kontrolü (plan 7): KEŞİFSEL\n\nSDR tedbir kodunun resmi listesi yok; PrecautionaryProcedureA-D içinde \"A\" plansız iniş varsayıldı. 737 NG metin uyumu:\n\n" + tab(r("divert_kod_uyumu")) +
         "\n" + tab(r("divert_isletmeci"), ["senaryo", "carrier", "W", "D", "diverted", "sdr_A", "n_disr", "divert_1000D", "sdrA_1000D", "sdr_bts_orani"]) + "\n" + tab(r("kararlar_divert"), ["senaryo", "deger", "karar", "not_"]) +
         "\nBu fark eksik bildirim oranını ya da kurumsal raporlama nedenini belirlemez (plan 7.3). Kod kullanım alışkanlığı işletmeciler arasında farklı olabilir.\n")
kab = r("kabul_testleri")
S.append("## 10. Kabul testleri (plan 8.1)\n\n" + tab(kab) + f"\nBaşarısız test sayısı: {int((kab.gecti.astype(str) == 'False').sum())}.\n")
S.append("## 11. Başarısız / yakınsamayan modeller (plan 8.3)\n\n" + (tab(pd.DataFrame(fails)) if fails else "Yok: raporlanan tüm modeller ve tüm jackknife tekrarları yakınsadı (sonlu katsayı, pozitif sonlu SE).\n"))
S.append("""## 12. Plandan sapmalar, varsayımlar, sınırlamalar

Varsayımlar (planda açık yazmayan seçimler):
- A2, A3, A4 dar gövdede (BTS'nin geniş gövdede karşılaştırmaya elverişsizliği, plan 2.7). İşletmeci grupları (W >= 30) yaşı dolu tüm etkin satırlarda bir kez kuruldu.
- Offset sayısal nedenle log(D/1000), log(H/1000); yalnız sabit terim kayar.
- n_fail = ata_group "Yapı" olmayanlar (y4_panel.py tanımı).
- A5: geniş gövdede işletmeci = B-43 CARRIER (panel ataması duyarlılık olarak verildi); Delta = DL. Kargo = y4 tanımı (role "Kargo/Diger", UNKNOWN hariç), önce/sonra aynı panel ataması. Aynı uçak-yılında birden çok B-43 taşıyıcısı varsa en son edinme tarihli satır.
- A5 seri karşılaştırması: biçim normalize edildi; en az 3 haneli rakam kısmı eşitse uyumlu sayıldı (y3_match.py ile aynı mantık).
- Plan 3.4: etkin olmayan ayın işletmecisi, uçak-yılının etkin aylarda en çok kalkış yaptığı taşıyıcı.
- Kod eşlemesi On-Time/B-43 -> SDR designator betikte sabit; önceden hazırlanmış kapsam çıktısı (işletmeci x taşıyıcı tablosu) görülmüştü.

Sapmalar ve sınırlamalar:
- Yakınsama (plan 8.2) sıkılaştırıldı: statsmodels BFGS bazı modellerde alpha->0 (Poisson) sınırında "yakınsadı" dedi; sonlu katsayı ve pozitif SE şartları bunu yakalamadı. Artık alpha > 1e-6 ve ortalama skor < 1e-3 de isteniyor; geçmeyen fit Poisson başlangıç değerleriyle BFGS, Newton, Nelder-Mead sırasıyla tekrarlanıyor (tablolarda `bfgs+start`). İlk (hatalı) koşuya göre değişenler (UST): A1 n_fail D IRR 0.903 -> 0.857 (değişim %8,2 -> %12,96; karar aynı), A3 United n_disr 0.674 -> 0.656, A4 n_fail jackknife GA [0.571-1.430] -> [0.582-1.261]. Hiçbir karar değişmedi.
- A1 n_fail değişimi %12,96 (MERKEZ %12,92); ÇÜRÜDÜ eşiği %13,0'a çok yakın, ZAYIFLADI kararı kırılgan.
- D modeli n_fail A1 katsayısı ayrıca scipy ile bağımsız en çoklandı (IRR 0.8567; betik 0.8566).
- Eski y5/z betikleri aynı gevşek yakınsama ölçütünü kullanıyor. Yalnız y5 UST M3 (Dar/Geniş x n_disr/n_fail) denetimli fit ile yeniden sınandı ve aynı çıktı; diğer eski modeller sınanmadı.
- A5 kargoda AYAKTA/ZAYIFLADI, A1 eşikleriyle "envanter kısıtı tahmini ne kadar değiştiriyor" sınıflamasıdır.
- Karantinaya düşen belirsiz tescil uçak-ayları uygun ay sayılmadı (UST: 1364 uçak-ay, 33 uçak, 1 SDR; uçuş yok).
- Blok süresi: ontime_ay toplamı eksik değerleri atlayarak alınmış; divert/eksik uçuşlarda blok boş olabilir ve kısmi eksik görülemez. Yalnız blok toplamı sıfır/boş uçak-ayları H örneğinden çıkarıldı. Plan 3.3'ün "tamamen veya kısmen eksik" şartı kısmi eksik için uygulanamadı.
- Divert'in flights içinde bir kez sayıldığı veri açıklamasından alındı (BTS satırı = tek uçuş); ham dosyada yeniden sınanmadı. Yalnız divert <= kalkış sınandı.
- Plan 7 KEŞİFSEL: kod "A" resmi listeyle doğrulanmadı.
- B-43 MANUFACTURER alanı bazı A320 satırlarında kiralayan/önceki işletmeci adı taşıyor (ör. easyJet/GOAL, CebuPacific); bunlar plan gereği üretici uyuşmazlığı olarak karantinada (seri uyumlu olsa da). Etki dar gövde Airbus envanterinde; A5 geniş gövdede üretici karantinası yok denecek kadar az, ayrıntı `b_a5_karantina.csv`.
- On-Time yalnız bildiren taşıyıcıların iç hat uçuşlarıdır; tahmin "iç hat kalkışına normalize edilmiş SDR yoğunluğu"dur (plan 3.5).
- Plan 9.2'deki açıklar (uluslararası kullanım, bakım maruziyeti, motor, yerde kalma, olay uçuşu, bildirim eğilimi) açık kalıyor.
""")
open("../is/bts_rapor.md", "w", encoding="utf-8").write("\n".join(S))
print("yazildi", sum(len(s) for s in S))
