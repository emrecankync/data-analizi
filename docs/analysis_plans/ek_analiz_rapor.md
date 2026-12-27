# Ek analiz raporu (A-E, 19.12.2026)

Plan: `is/ek_analiz_plani.md` (sonuçlardan önce sabit; ölçüt, eşik, örnek değiştirilmedi). Kodlar: `yeni/src/z_ortak.py, z_A.py ... z_E.py`; tablolar `yeni/results/tables/z_*.csv`; tablo üretimi `z_rapor.py`; çalışma kayıtları `is/z_log/`. Ana senaryo MERKEZ; A, B, E ayrıca UST. NB2, offset log(w), küme uçak (C hariç). IRR = Airbus / Boeing.

## 0. M3 yeniden üretimi (MERKEZ)
Dar n_disr 1,018, dar n_fail 0,996, geniş n_disr 1,276, geniş n_fail 1,413: dördü de tuttu (z_0_tekrar.py).

## Kararlar
- A (tez): n_disr ve n_fail, hem MERKEZ hem UST: **Yön zıtlığı ayakta** (Wald p < 0,001; Delta ve United GA'ları 1'in zıt yanlarında, birbirini örtmüyor). Ayrı Alaska modelleri kararı değiştirmez: Alaska hariç de Delta (n_disr 1,918; n_fail 1,280) tümüyle 1'in üstünde, United (0,712; 0,796) tümüyle altında. Katı NG/ceo havuzu IRR'si 1'e yakın (n_disr 0,935; n_fail 1,035), yani havuzlanmış fark işletmeciler arası zıt etkilerin ortalamasıdır. Alaska n_disr ayrı modeli BASARISIZ.
- B: **Payda etkisi önemsiz**, 4 gövde x sonuç hücresinin hepsinde, MERKEZ ve UST. En büyük mutlak fark: MERKEZ geniş n_fail varyant 3'te %4,1; UST geniş n_disr varyant 3'te %3,2; hepsi %5'in altında.
- C: **Geniş gövde farkı ayakta DEĞİL**: jackknife GA 1'i içeriyor (geniş n_disr 0,738-2,204; n_fail 0,666-2,996). Dar gövde de aynı. Yolcu ve katı NG/ceo örneklerinde de GA 1'i içeriyor. Tüm tekrarlar yakınsadı.
- D: yakın yıl yöntemi kapsam %98,0, doğruluk %99,1; sahip adı kapsam %71,5, doğruluk %99,3. Sağlam M3'te IRR'ler en çok %3,2 değişir, yön ve anlamlılık korunur. Karar ölçütü planda yok; yalnız bildirim.
- E: **Yaş duyarlılığı ayakta**: geniş n_fail'de takvim yaşı IRR'si saat yaşı IRR'sinden %14,8 düşük (MERKEZ), %15,2 düşük (UST).

## Başarısız modeller
- A: Alaska n_disr ayrı modeli (MERKEZ ve UST) "Singular matrix" ile BASARISIZ; Alaska'sız ortak n_disr modeli (3 işletmeci) bu yüzden kullanıldı.
- C, B, D, E: başarısız model yok. C'de ilk koşuda 6 tekrar kodumdaki referans-düzey hatasından düştü (referans işletmeci çıkarılınca), kod düzeltilip yeniden koşuldu; son koşuda yakınsamayan tekrar 0.

## Beklenmedik sonuç ve kontrol
- Alaska n_fail ayrı model IRR 0,017 (0,011-0,025), MERKEZ ve UST. Kontrol: GLM-Poisson aynı veride 0,016; ham sayılar: Alaska NG 9141 arıza / 941 uçak-yılı (9,7), ceo 47 / 84 (0,56). Yani model hatası değil, raporlama farkıdır (Alaska NG çok SDR dolduruyor). Ortak n_fail Wald p'si bu uçtan beslenir; Alaska'sız da karar aynı.
- Genişlik uyarısı (C): geniş yolcu örneği G=5 olduğundan t(4) GA'sı çok geniş (n_fail 0,003-612); bilgi taşımaz.

## Varsayımlar
- A: "aynı eşleştirme" ve yaş kapısı: ayrı modellerde yaş grubu yalnız iki üretici de >=20 uçak-yılıysa; Alaska için ayrıca iki nesilde >=30 uçak-yılı (koşul sağlandı: NG 1100, ceo 211). Ortak modelde yalnız ayrı modeli TAMAM olan işletmeciler ve onların yaş grupları. "Örtüşmüyor" = iki işletmecinin GA aralıkları kesişmiyor. Katı çıkarma satırlarının kararı için, her kalan kümede airbus x işletmeci modelinin Wald p'si ve işletmeci başına etkileri (GA) kullanıldı; planda bu satırların kararı açık değildi.
- B: "aynı eşleştirme" = ana M0/M3 örnekleri (dar ve geniş gövde ayrı). op_grp her varyantın M3 örneğinde, iki gövde birlikte, 30 uçak-yılı eşiğiyle yeniden kuruldu. Fark ölçüsü: IRR_k / IRR_1 - 1.
- C: referans düzey DIGER (yoksa en büyük işletmeci) ve çıkarılan işletmeci referanssa yeniden seçilir (airbus katsayısını etkilemez). "Yalnız yolcu" = dar ve geniş gövde M3'ünde role = Yolcu; op_grp tam M3'te sabit. NG/ceo = y5_models 07b katı eşleştirmesi (4 işletmeci). Tekrar başarısızsa sonuç EKSIK kuralı uygulandı (hiç EKSIK çıkmadı).
- D: (i) eşitlikte erken yıl (y4_panel ile aynı); doğrulama yalnız op_sdr bilinen satırlarda yapıldı, bu yüzden tescil sahibi adı kapsamı yalnız 18 desenle sınırlı. Sağlam M3'te op_grp bu örnekte yeniden kuruldu.
- E: ölçülen = y4_panel'deki util kuralı (>=2 SDR, >=180 gün aralık, 200-6000 saat/yıl); yeniden ölçüm panel util_h ile fark 0,0. Karar yalnız geniş gövde n_fail için; diğer satırlar bilgi. op_grp ortak satırlarda (iki gövde birlikte) kuruldu.
- Süre ölçülmedi. Hiçbir y_*.parquet, y_*.csv ya da MAKALE_v2.* değiştirilmedi.

# Tablolar

### A. NG/A320ceo, işletmeci bazında

Yöntem: NB2, offset log(w), küme uçak; ayrı model `airbus + C(year) + C(age5)`, yaş grubu yalnız iki üretici de en az 20 uçak-yılıysa; ortak model `airbus*C(op) + C(year) + C(age5)`, Wald = airbus x işletmeci terimleri birlikte sıfır. IRR = Airbus / Boeing.

**MERKEZ, ayrı işletmeci modelleri** (kaynak: z_A_isletmeci_MERKEZ.csv)

| Sonuç | İşletmeci | NG uçak-yılı (modelde) | ceo uçak-yılı (modelde) | Yaş grupları | IRR (%95 GA) | p | Durum |
|---|---|---|---|---|---|---|---|
| aksatan olay | Delta | 1217,0 | 1545,4 | 0-4,15-19,20-24,25+,5-9 | 1,918 (1,653-2,225) | <0,001 | TAMAM |
| aksatan olay | United | 1740,3 | 1145,3 | 10-14,15-19,20-24,25+ | 0,712 (0,637-0,797) | <0,001 | TAMAM |
| aksatan olay | American | 2005,3 | 2589,2 | 0-4,10-14,15-19,20-24,25+,5-9 | 0,900 (0,806-1,005) | 0,062 | TAMAM |
| aksatan olay | Alaska | 857,9 | 199,1 | 10-14,15-19,5-9 | - | - | BASARISIZ (nm: Singular matrix) |
| sistem+motor arizasi | Delta | 1217,0 | 1545,4 | 0-4,15-19,20-24,25+,5-9 | 1,280 (1,175-1,394) | <0,001 | TAMAM |
| sistem+motor arizasi | United | 1740,3 | 1145,3 | 10-14,15-19,20-24,25+ | 0,796 (0,740-0,856) | <0,001 | TAMAM |
| sistem+motor arizasi | American | 2005,3 | 2589,2 | 0-4,10-14,15-19,20-24,25+,5-9 | 1,280 (1,218-1,345) | <0,001 | TAMAM |
| sistem+motor arizasi | Alaska | 857,9 | 199,1 | 10-14,15-19,5-9 | 0,017 (0,011-0,025) | <0,001 | TAMAM |

**MERKEZ, ortak model Wald ve karar** (kaynak: z_A_ortak_MERKEZ.csv, z_A_karar_MERKEZ.csv)

| Sonuç | İşletmeciler | chi2 | sd | Wald p | Karar |
|---|---|---|---|---|---|
| aksatan olay | AALA,CALA,DALA | 126,0 | 2 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | AALA,ASAA,CALA,DALA | 607,9 | 3 | <0,001 | Yon zitligi ayakta (tez ayakta) |

**MERKEZ, NG/ceo katı eşleştirme, her işletmeci sırayla çıkarıldı** (kaynak: z_A_kati_looo_MERKEZ.csv; son iki sütun aynı kalan işletmecilerde airbus x işletmeci modeli)

| Sonuç | Çıkarılan | Kalan | IRR (%95 GA) | p | Etkileşim Wald p | Karar |
|---|---|---|---|---|---|---|
| aksatan olay | tum | AALA,ASAA,CALA,DALA | 0,935 (0,870-1,004) | 0,065 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | AALA cikarildi | ASAA,CALA,DALA | 0,949 (0,869-1,037) | 0,247 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | ASAA cikarildi | AALA,CALA,DALA | 0,974 (0,905-1,047) | 0,469 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | CALA cikarildi | AALA,ASAA,DALA | 1,037 (0,949-1,133) | 0,427 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | DALA cikarildi | AALA,ASAA,CALA | 0,798 (0,736-0,866) | <0,001 | <0,001 | Tez ayakta (yon zitligi yok) |
| sistem+motor arizasi | tum | AALA,ASAA,CALA,DALA | 1,035 (0,986-1,088) | 0,166 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | AALA cikarildi | ASAA,CALA,DALA | 0,822 (0,757-0,893) | <0,001 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | ASAA cikarildi | AALA,CALA,DALA | 1,145 (1,101-1,190) | <0,001 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | CALA cikarildi | AALA,ASAA,DALA | 1,128 (1,064-1,196) | <0,001 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | DALA cikarildi | AALA,ASAA,CALA | 0,973 (0,918-1,032) | 0,362 | <0,001 | Yon zitligi ayakta (tez ayakta) |

**UST, ayrı işletmeci modelleri** (kaynak: z_A_isletmeci_UST.csv)

| Sonuç | İşletmeci | NG uçak-yılı (modelde) | ceo uçak-yılı (modelde) | Yaş grupları | IRR (%95 GA) | p | Durum |
|---|---|---|---|---|---|---|---|
| aksatan olay | Delta | 1240,4 | 1582,1 | 0-4,15-19,20-24,25+,5-9 | 1,924 (1,657-2,233) | <0,001 | TAMAM |
| aksatan olay | United | 1742,2 | 1154,7 | 10-14,15-19,20-24,25+ | 0,710 (0,634-0,794) | <0,001 | TAMAM |
| aksatan olay | American | 2005,3 | 2589,2 | 0-4,10-14,15-19,20-24,25+,5-9 | 0,900 (0,806-1,005) | 0,062 | TAMAM |
| aksatan olay | Alaska | 857,9 | 202,0 | 10-14,15-19,5-9 | - | - | BASARISIZ (nm: Singular matrix) |
| sistem+motor arizasi | Delta | 1240,4 | 1582,1 | 0-4,15-19,20-24,25+,5-9 | 1,274 (1,168-1,389) | <0,001 | TAMAM |
| sistem+motor arizasi | United | 1742,2 | 1154,7 | 10-14,15-19,20-24,25+ | 0,793 (0,737-0,852) | <0,001 | TAMAM |
| sistem+motor arizasi | American | 2005,3 | 2589,2 | 0-4,10-14,15-19,20-24,25+,5-9 | 1,280 (1,218-1,345) | <0,001 | TAMAM |
| sistem+motor arizasi | Alaska | 857,9 | 202,0 | 10-14,15-19,5-9 | 0,017 (0,011-0,025) | <0,001 | TAMAM |

**UST, ortak model Wald ve karar** (kaynak: z_A_ortak_UST.csv, z_A_karar_UST.csv)

| Sonuç | İşletmeciler | chi2 | sd | Wald p | Karar |
|---|---|---|---|---|---|
| aksatan olay | AALA,CALA,DALA | 127,8 | 2 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | AALA,ASAA,CALA,DALA | 621,8 | 3 | <0,001 | Yon zitligi ayakta (tez ayakta) |

**UST, NG/ceo katı eşleştirme, her işletmeci sırayla çıkarıldı** (kaynak: z_A_kati_looo_UST.csv; son iki sütun aynı kalan işletmecilerde airbus x işletmeci modeli)

| Sonuç | Çıkarılan | Kalan | IRR (%95 GA) | p | Etkileşim Wald p | Karar |
|---|---|---|---|---|---|---|
| aksatan olay | tum | AALA,ASAA,CALA,DALA | 0,933 (0,869-1,003) | 0,059 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | AALA cikarildi | ASAA,CALA,DALA | 0,947 (0,867-1,034) | 0,226 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | ASAA cikarildi | AALA,CALA,DALA | 0,973 (0,905-1,046) | 0,458 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | CALA cikarildi | AALA,ASAA,DALA | 1,038 (0,950-1,134) | 0,414 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| aksatan olay | DALA cikarildi | AALA,ASAA,CALA | 0,796 (0,734-0,864) | <0,001 | <0,001 | Tez ayakta (yon zitligi yok) |
| sistem+motor arizasi | tum | AALA,ASAA,CALA,DALA | 1,033 (0,983-1,085) | 0,205 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | AALA cikarildi | ASAA,CALA,DALA | 0,817 (0,752-0,888) | <0,001 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | ASAA cikarildi | AALA,CALA,DALA | 1,143 (1,099-1,189) | <0,001 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | CALA cikarildi | AALA,ASAA,DALA | 1,127 (1,063-1,196) | <0,001 | <0,001 | Yon zitligi ayakta (tez ayakta) |
| sistem+motor arizasi | DALA cikarildi | AALA,ASAA,CALA | 0,969 (0,915-1,028) | 0,298 | <0,001 | Yon zitligi ayakta (tez ayakta) |

### B. Payda etkisini ayırma

Varyant 1 tam panel, 2 hiç SDR'si olmayan uçaklar çıkarılmış, 3 ayrıca her uçak ilk ve son SDR yılı arasına kısıtlı. Ham oran = Airbus / Boeing aksatan ya da arıza sayısı oranı (100 uçak-yılı başına). op_grp her varyantın M3 örneğinde (iki gövde birlikte) 30 uçak-yılı eşiğiyle kurulur.

**MERKEZ** (kaynak: z_B_modeller_MERKEZ.csv)

| Varyant | Gövde | Sonuç | Ham oran | M0 IRR (GA) | M3 IRR (GA) | M3 satır | Durum |
|---|---|---|---|---|---|---|---|
| 1 tam panel | Dar | aksatan olay | 1,238 | 1,231 (1,158-1,309) | 1,018 (0,956-1,083) | 32113 | TAMAM |
| 1 tam panel | Dar | sistem+motor arizasi | 0,836 | 0,835 (0,796-0,876) | 0,996 (0,953-1,042) | 32113 | TAMAM |
| 1 tam panel | Geniş | aksatan olay | 0,819 | 0,818 (0,711-0,940) | 1,276 (1,120-1,453) | 9158 | TAMAM |
| 1 tam panel | Geniş | sistem+motor arizasi | 1,085 | 1,080 (0,944-1,236) | 1,413 (1,257-1,588) | 9158 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Dar | aksatan olay | 1,202 | 1,195 (1,127-1,268) | 1,008 (0,947-1,072) | 31570 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Dar | sistem+motor arizasi | 0,812 | 0,809 (0,774-0,847) | 0,987 (0,944-1,032) | 31570 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Geniş | aksatan olay | 0,771 | 0,769 (0,672-0,880) | 1,275 (1,123-1,449) | 8958 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Geniş | sistem+motor arizasi | 1,021 | 1,018 (0,894-1,159) | 1,413 (1,259-1,586) | 8958 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Dar | aksatan olay | 1,245 | 1,243 (1,173-1,316) | 0,988 (0,929-1,050) | 26945 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Dar | sistem+motor arizasi | 0,841 | 0,842 (0,808-0,877) | 0,972 (0,933-1,011) | 26945 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Geniş | aksatan olay | 0,741 | 0,738 (0,647-0,840) | 1,325 (1,177-1,490) | 7554 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Geniş | sistem+motor arizasi | 0,982 | 0,975 (0,863-1,102) | 1,471 (1,358-1,592) | 7554 | TAMAM |

**MERKEZ karar** (kaynak: z_B_karar_MERKEZ.csv; ölçüt: M3 IRR farkı < %5)

| Gövde | Sonuç | IRR 1 | IRR 2 | IRR 3 | Fark 1-2 (%) | Fark 1-3 (%) | Karar |
|---|---|---|---|---|---|---|---|
| Dar | aksatan olay | 1,018 | 1,008 | 0,988 | -0,97 | -2,90 | Payda etkisi onemsiz |
| Dar | sistem+motor arizasi | 0,996 | 0,987 | 0,972 | -0,95 | -2,49 | Payda etkisi onemsiz |
| Geniş | aksatan olay | 1,276 | 1,275 | 1,325 | -0,02 | 3,84 | Payda etkisi onemsiz |
| Geniş | sistem+motor arizasi | 1,413 | 1,413 | 1,471 | -0,00 | 4,07 | Payda etkisi onemsiz |

**UST** (kaynak: z_B_modeller_UST.csv)

| Varyant | Gövde | Sonuç | Ham oran | M0 IRR (GA) | M3 IRR (GA) | M3 satır | Durum |
|---|---|---|---|---|---|---|---|
| 1 tam panel | Dar | aksatan olay | 1,283 | 1,277 (1,199-1,361) | 1,018 (0,956-1,083) | 32412 | TAMAM |
| 1 tam panel | Dar | sistem+motor arizasi | 0,867 | 0,866 (0,823-0,911) | 0,996 (0,953-1,041) | 32412 | TAMAM |
| 1 tam panel | Geniş | aksatan olay | 0,828 | 0,825 (0,712-0,955) | 1,274 (1,117-1,452) | 9332 | TAMAM |
| 1 tam panel | Geniş | sistem+motor arizasi | 1,096 | 1,087 (0,942-1,254) | 1,420 (1,262-1,597) | 9332 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Dar | aksatan olay | 1,198 | 1,194 (1,124-1,267) | 1,010 (0,950-1,075) | 31815 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Dar | sistem+motor arizasi | 0,809 | 0,809 (0,772-0,847) | 0,990 (0,947-1,035) | 31815 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Geniş | aksatan olay | 0,768 | 0,765 (0,667-0,877) | 1,274 (1,120-1,449) | 9120 | TAMAM |
| 2 SDR'siz ucaklar cikarildi | Geniş | sistem+motor arizasi | 1,017 | 1,008 (0,883-1,152) | 1,418 (1,261-1,594) | 9120 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Dar | aksatan olay | 1,244 | 1,241 (1,171-1,315) | 0,989 (0,930-1,052) | 26945 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Dar | sistem+motor arizasi | 0,840 | 0,841 (0,807-0,876) | 0,972 (0,934-1,012) | 26945 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Geniş | aksatan olay | 0,736 | 0,734 (0,643-0,836) | 1,315 (1,168-1,480) | 7554 | TAMAM |
| 3 ayrica ilk-son SDR yili arasi | Geniş | sistem+motor arizasi | 0,975 | 0,968 (0,856-1,095) | 1,461 (1,349-1,582) | 7554 | TAMAM |

**UST karar** (kaynak: z_B_karar_UST.csv; ölçüt: M3 IRR farkı < %5)

| Gövde | Sonuç | IRR 1 | IRR 2 | IRR 3 | Fark 1-2 (%) | Fark 1-3 (%) | Karar |
|---|---|---|---|---|---|---|---|
| Dar | aksatan olay | 1,018 | 1,010 | 0,989 | -0,69 | -2,78 | Payda etkisi onemsiz |
| Dar | sistem+motor arizasi | 0,996 | 0,990 | 0,972 | -0,62 | -2,39 | Payda etkisi onemsiz |
| Geniş | aksatan olay | 1,274 | 1,274 | 1,315 | 0,01 | 3,23 | Payda etkisi onemsiz |
| Geniş | sistem+motor arizasi | 1,420 | 1,418 | 1,461 | -0,12 | 2,91 | Payda etkisi onemsiz |

### C. İşletmeci düzeyinde jackknife (MERKEZ)

Delete-one-cluster, küme = gerçek işletmeci kodu (DIGER içindekiler dahil), op_grp tam örnekte sabit; Var = (G-1)/G x toplam (b_g - b_tam)^2; t(G-1) ile GA ve p. Her tekrar tam örnek katsayılarından başlatıldı, yakınsama her tekrarda kontrol edildi. Kaynak: z_C_jackknife_MERKEZ.csv (tekrarlar: z_C_tekrarlar_MERKEZ.csv).

| Örnek | Sonuç | G | Tam IRR | Küme-dayanıklı GA | Jackknife GA | Jackknife p | Yakınsamayan | Durum | GA 1'i dışlıyor |
|---|---|---|---|---|---|---|---|---|---|
| Dar | aksatan olay | 45 | 1,017 | 0,956-1,083 | 0,636-1,628 | 0,942 | 0 | TAMAM | hayır |
| Dar | sistem+motor arizasi | 45 | 0,997 | 0,953-1,042 | 0,623-1,593 | 0,988 | 0 | TAMAM | hayır |
| Dar, yalnız yolcu | aksatan olay | 11 | 1,017 | 0,955-1,082 | 0,615-1,681 | 0,943 | 0 | TAMAM | hayır |
| Dar, yalnız yolcu | sistem+motor arizasi | 11 | 0,998 | 0,955-1,044 | 0,603-1,653 | 0,994 | 0 | TAMAM | hayır |
| Geniş | aksatan olay | 34 | 1,276 | 1,120-1,453 | 0,738-2,204 | 0,372 | 0 | TAMAM | hayır |
| Geniş | sistem+motor arizasi | 34 | 1,413 | 1,257-1,587 | 0,666-2,996 | 0,357 | 0 | TAMAM | hayır |
| Geniş, yalnız yolcu | aksatan olay | 5 | 1,100 | 0,885-1,367 | 0,047-25,549 | 0,937 | 0 | TAMAM | hayır |
| Geniş, yalnız yolcu | sistem+motor arizasi | 5 | 1,245 | 0,975-1,592 | 0,003-612,106 | 0,926 | 0 | TAMAM | hayır |
| NG/ceo katı | aksatan olay | 4 | 0,935 | 0,870-1,004 | 0,549-1,592 | 0,713 | 0 | TAMAM | hayır |
| NG/ceo katı | sistem+motor arizasi | 4 | 1,035 | 0,986-1,088 | 0,488-2,197 | 0,892 | 0 | TAMAM | hayır |

### D. İşletmeci atamasının doğruluğu (MERKEZ)

SDR'den işletmecisi bilinen uçak-yıllarda o yılın işletmecisi gizlendi. (i) aynı tescil döneminde en yakın başka SDR yılı; (ii) tescil sahibi adı (18 havayolu deseni). Kaynak: z_D_dogruluk_MERKEZ.csv, z_D_uzaklik_MERKEZ.csv.

| Yöntem | Gövde | Üretici | Satır | Kapsam (%) | Doğruluk (%) |
|---|---|---|---|---|---|
| i. en yakin baska SDR yili (ayni tescil donemi) | Dar | Airbus | 10053 | 97,9 | 99,4 |
| i. en yakin baska SDR yili (ayni tescil donemi) | Dar | Boeing | 16103 | 98,2 | 99,5 |
| i. en yakin baska SDR yili (ayni tescil donemi) | Genis | Airbus | 1553 | 98,0 | 98,2 |
| i. en yakin baska SDR yili (ayni tescil donemi) | Genis | Boeing | 5446 | 97,6 | 97,5 |
| i. en yakin baska SDR yili (ayni tescil donemi) | Tum | Tum | 33155 | 98,0 | 99,1 |
| ii. tescil sahibi adi | Dar | Airbus | 10053 | 56,5 | 99,0 |
| ii. tescil sahibi adi | Dar | Boeing | 16103 | 79,5 | 99,7 |
| ii. tescil sahibi adi | Genis | Airbus | 1553 | 84,3 | 96,3 |
| ii. tescil sahibi adi | Genis | Boeing | 5446 | 71,7 | 99,0 |
| ii. tescil sahibi adi | Tum | Tum | 33155 | 71,5 | 99,3 |
| birlesik (i, yoksa ii) | Dar | Airbus | 10053 | 98,6 | 99,4 |
| birlesik (i, yoksa ii) | Dar | Boeing | 16103 | 99,2 | 99,5 |
| birlesik (i, yoksa ii) | Genis | Airbus | 1553 | 98,6 | 98,2 |
| birlesik (i, yoksa ii) | Genis | Boeing | 5446 | 98,4 | 97,5 |
| birlesik (i, yoksa ii) | Tum | Tum | 33155 | 98,9 | 99,1 |

Yöntem (i), yıl uzaklığına göre (tüm gövde ve üreticiler):

| Yıl uzaklığı | Satır | Doğru | Doğruluk (%) |
|---|---|---|---|
| 1 | 30864 | 30657 | 99,3 |
| 2 | 1290 | 1245 | 96,5 |
| 3 | 264 | 244 | 92,4 |
| 4+ | 82 | 64 | 78,0 |

Yöntem (i), uzaklık x gövde x üretici (kaynak: z_D_uzaklik_MERKEZ.csv):

| Yıl uzaklığı | Gövde | Üretici | Satır | Doğruluk (%) |
|---|---|---|---|---|
| 1 | Dar | Airbus | 9320 | 99,6 |
| 1 | Dar | Boeing | 15211 | 99,7 |
| 1 | Geniş | Airbus | 1475 | 98,4 |
| 1 | Geniş | Boeing | 4858 | 97,8 |
| 2 | Dar | Airbus | 397 | 98,2 |
| 2 | Dar | Boeing | 493 | 95,9 |
| 2 | Geniş | Airbus | 41 | 95,1 |
| 2 | Geniş | Boeing | 359 | 95,5 |
| 3 | Dar | Airbus | 88 | 94,3 |
| 3 | Dar | Boeing | 96 | 91,7 |
| 3 | Geniş | Airbus | 3 | 100,0 |
| 3 | Geniş | Boeing | 77 | 90,9 |
| 4+ | Dar | Airbus | 37 | 81,1 |
| 4+ | Dar | Boeing | 19 | 68,4 |
| 4+ | Geniş | Airbus | 3 | 0,0 |
| 4+ | Geniş | Boeing | 23 | 91,3 |

Sağlam M3 (yalnız işletmecisi o yılın SDR'sinden ya da sahip adından gelen satırlar), kaynak: z_D_saglam_m3_MERKEZ.csv

| Gövde | Sonuç | Model | Satır | IRR (GA) | p | Fark tam M3'e göre (%) |
|---|---|---|---|---|---|---|
| Dar | aksatan olay | M3 tam | 32113 | 1,018 (0,956-1,083) | 0,585 | 0,0 |
| Dar | aksatan olay | Saglam M3 (yalniz sdr_yil + sahip_adi) | 25872 | 0,987 (0,928-1,049) | 0,669 | -3,0 |
| Dar | sistem+motor arizasi | M3 tam | 32113 | 0,996 (0,953-1,042) | 0,874 | 0,0 |
| Dar | sistem+motor arizasi | Saglam M3 (yalniz sdr_yil + sahip_adi) | 25872 | 0,991 (0,956-1,028) | 0,635 | -0,5 |
| Geniş | aksatan olay | M3 tam | 9158 | 1,276 (1,120-1,453) | <0,001 | 0,0 |
| Geniş | aksatan olay | Saglam M3 (yalniz sdr_yil + sahip_adi) | 6996 | 1,235 (1,095-1,393) | <0,001 | -3,2 |
| Geniş | sistem+motor arizasi | M3 tam | 9158 | 1,413 (1,257-1,588) | <0,001 | 0,0 |
| Geniş | sistem+motor arizasi | Saglam M3 (yalniz sdr_yil + sahip_adi) | 6996 | 1,368 (1,263-1,482) | <0,001 | -3,2 |

### E. Saat tabanlı yaş

Kullanım yoğunluğu y4_panel.py ile aynı kodla uçak SDR'lerinden yeniden ölçüldü (200-6000 saat/yıl dışı atılır); ölçülemeyen uçak gövde x üretici medyanıyla dolu satırdır. Model örneği: M3 satırları, ölçülen kullanım, saat yaşı bilinen. Her iki yaş tanımı aynı satırlarda. Yaş duyarlılığı ölçütü: Geniş n_fail, takvim yaşı IRR'si saat yaşı IRR'sinden en az %5 düşük.

**MERKEZ, medyanla doldurulan pay** (kaynak: z_E_kullanim_pay_MERKEZ.csv)

| Gövde | Üretici | Satır | Uçak | Medyanlı satır (%) | Medyanlı uçak-yılı (%) | Medyanlı uçak (%) |
|---|---|---|---|---|---|---|
| Dar | Airbus | 14662 | 2663 | 16,7 | 14,2 | 28,5 |
| Dar | Boeing | 22870 | 4238 | 18,2 | 15,6 | 31,1 |
| Geniş | Airbus | 2125 | 380 | 19,3 | 17,2 | 29,5 |
| Geniş | Boeing | 8971 | 1612 | 22,7 | 20,1 | 35,4 |

**MERKEZ, M3 saat yaşı ve takvim yaşı** (kaynak: z_E_modeller_MERKEZ.csv, z_E_karar_MERKEZ.csv)

| Gövde | Sonuç | Satır | Saat yaşı IRR (GA) | Takvim yaşı IRR (GA) | Takvim/saat - 1 (%) | Karar |
|---|---|---|---|---|---|---|
| Dar | aksatan olay | 29909 | 0,981 (0,921-1,044) | 0,988 (0,929-1,051) | 0,8 | ana karar dışı |
| Dar | sistem+motor arizasi | 29909 | 0,969 (0,929-1,011) | 0,967 (0,926-1,010) | -0,2 | ana karar dışı |
| Geniş | aksatan olay | 8384 | 1,627 (1,420-1,864) | 1,421 (1,255-1,609) | -12,7 | ana karar dışı |
| Geniş | sistem+motor arizasi | 8384 | 1,897 (1,740-2,068) | 1,615 (1,482-1,760) | -14,8 | Yas duyarliligi ayakta |

**UST, medyanla doldurulan pay** (kaynak: z_E_kullanim_pay_UST.csv)

| Gövde | Üretici | Satır | Uçak | Medyanlı satır (%) | Medyanlı uçak-yılı (%) | Medyanlı uçak (%) |
|---|---|---|---|---|---|---|
| Dar | Airbus | 15543 | 2735 | 20,9 | 20,1 | 30,4 |
| Dar | Boeing | 25261 | 4440 | 25,2 | 24,3 | 34,3 |
| Geniş | Airbus | 2339 | 386 | 25,0 | 24,1 | 30,6 |
| Geniş | Boeing | 9968 | 1665 | 29,7 | 28,8 | 37,4 |

**UST, M3 saat yaşı ve takvim yaşı** (kaynak: z_E_modeller_UST.csv, z_E_karar_UST.csv)

| Gövde | Sonuç | Satır | Saat yaşı IRR (GA) | Takvim yaşı IRR (GA) | Takvim/saat - 1 (%) | Karar |
|---|---|---|---|---|---|---|
| Dar | aksatan olay | 30071 | 0,989 (0,930-1,052) | 0,998 (0,938-1,062) | 0,9 | ana karar dışı |
| Dar | sistem+motor arizasi | 30071 | 0,980 (0,940-1,022) | 0,980 (0,939-1,022) | -0,0 | ana karar dışı |
| Geniş | aksatan olay | 8496 | 1,614 (1,408-1,849) | 1,407 (1,241-1,595) | -12,8 | ana karar dışı |
| Geniş | sistem+motor arizasi | 8496 | 1,898 (1,737-2,074) | 1,610 (1,472-1,759) | -15,2 | Yas duyarliligi ayakta |

