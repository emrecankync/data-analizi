# Ek analiz planı (19.12.2026, sonuçlar görülmeden sabitlendi)
Ana senaryo MERKEZ; A, B ve E ayrıca UST'de tekrarlanır. Sonuçlar n_disr ve n_fail. Kümeleme uçak kimliği (C hariç).
## A. NG/A320ceo, işletmeci bazında
- Yalnız B737 NG ve A320ceo ailesi. Delta, United, American ayrı modeller: airbus + yıl + age5, yalnız iki üreticinin de en az 20 uçak-yılı olduğu yaş grupları. Alaska: iki nesilde de en az 30 uçak-yılı ve ortak yaş varsa dene, yakınsamazsa BASARISIZ.
- Ortak model: airbus x işletmeci, Wald testi. Ayrıca NG/ceo katı eşleştirmesinde her işletmeciyi sırayla çıkar.
- Karar, her sonuç için ayrı. "Tez ayakta": Wald p < 0,01 ve en az iki işletmecinin %95 GA'ları örtüşmüyor. "Yön zıtlığı ayakta": ek olarak bir işletmecinin GA'sı tümüyle 1'in altında, başka birininki tümüyle üstünde. Hiçbiri yoksa "Tez çürüdü: fark filo bileşimiyle açıklanabilir".
## B. Payda etkisini ayırma
- Aynı eşleştirme, aynı olaylar, aynı yaş tanımı: (1) tam panel, (2) hiç SDR'si olmayan uçaklar çıkarılmış, (3) ayrıca her uçak ilk ve son SDR yılı arasına kısıtlanmış. Ham oran, M0 ve M3.
- "Payda etkisi önemsiz": M3 IRR'sinde (1)-(2) ve (1)-(3) farkı %5'ten küçük.
## C. İşletmeci düzeyinde belirsizlik
- Delete-one-cluster jackknife: M3'te gerçek işletmeci kodlarının her biri ("DIGER" içindekiler dahil) sırayla çıkarılır. Var = (G-1)/G x toplam (b_g - b_tam)^2, t(G-1) ile %95 GA ve p. Dar, geniş, yalnız yolcu, NG/ceo.
- op_grp tanımı tam örnekte sabitlenir. Yakınsamayan tekrar sayısı yazılır; herhangi biri başarısızsa sonuç EKSIK diye işaretlenir.
- "Geniş gövde farkı ayakta": jackknife GA 1'i dışlıyor.
## D. İşletmeci atamasının doğruluğu
- SDR'den işletmecisi bilinen uçak-yıllarda o yılın işletmecisini gizle; (i) aynı tescil dönemindeki en yakın başka SDR yılı, (ii) tescil sahibi adı yöntemleriyle tahmin et. Kapsama ve doğruluk: gövde x üretici. Yıl uzaklığına göre de ver.
- Sağlam M3: yalnız işletmecisi o yılın SDR'sinden ya da sahip adından gelen satırlar.
## E. Saat tabanlı yaş
- Kullanım yoğunluğu uçağın kendi verisinden ölçülen ve medyanla doldurulan satırların payı (gövde x üretici). Yalnız ölçülenlerde, aynı satırlarda saat yaşı ve takvim yaşı M3'ü.
- "Yaş duyarlılığı ayakta": geniş gövde n_fail'de takvim yaşı IRR'si saat yaşı IRR'sinden en az %5 düşük.
