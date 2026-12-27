# T-100 sınama planı (27 Aralık 2026, T-100 ile düzeltilmiş hiçbir IRR görülmeden yazıldı)
Bilinen: önceki bütün sonuçlar (0,866; SDR sayacıyla 0,944; A1–A4). Bu nedenle ek/keşifsel analizdir.
Veri: BTS T-100 Segment (US Carriers Only), 2020-01..2026-08; DEPARTURES_PERFORMED; iç hat = ORIGIN_COUNTRY ve DEST_COUNTRY US. Yabancı ülkeler arası uçuşlar T-100 tablosunda yok. T-100'de tescil no yok; düzeltme işletmeci x nesil x yıl düzeyindedir.
Birincil düzeltme: D* = D x (T100 toplam / T100 iç hat), işletmeci x nesil x yıl. Varsayım: grup içindeki uçaklar dış hatta benzer oranda uçar.
İkincil: D** = D x (T100 toplam / On-Time paneldeki kalkış), aynı hücreler. Yalnız iki kaynağın hücresi varsa.
Geçerlilik: On-Time kalkış / T-100 iç hat oranı işletmeci x nesil raporlanır; %90–110 dışı hücreler açıkça yazılır.
Modeller: A1 havuz modeli ve A3 (737 NG/A320ceo ortak yaş) aynen; yalnız payda değişir. Düzeltilen satırların örneklemi D ile aynı satırlara kısıtlanır.
Sonuçlar: n_disr birincil, n_fail destekleyici. Uçak kümeli GA ve havuzda işletmeci jackknife.
Yorum: |IRR_D*/IRR_D - 1| <= %4,1 küçük, %4,1–13,0 orta, > %13,0 büyük. A3 zıt yön ölçütü aynen uygulanır. Yön ne olursa olsun bütün sonuçlar raporlanır.
Belirsizlik: T-100 tam sayım olduğundan oranda örnekleme hatası yok sayılır; grup içi eşit dağılım varsayımının belirsizliği aralığa yansımaz.
