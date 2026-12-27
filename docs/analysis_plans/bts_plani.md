# BTS uçuş verisi analiz planı (26.12.2026, Astra; SDR sonuçlarıyla birleştirilmeden önce sabitlendi)

# BTS maruziyet doğrulaması — Ön-kayıtlı analiz şartnamesi

## 1. Araştırma hipotezi ve karar sınırları

1.1. Ana hipotez, gerçekleşen uçuş maruziyeti kontrol edildiğinde de Airbus/Boeing SDR oranlarının işletmeciler arasında farklı yönlerde kalması ve tek havuz katsayısının bu farklılığı gizlemesidir.

1.2. Aşağıdaki karar eşikleri yeni BTS–SDR sonuçları görülmeden sabitlenmiştir. Payda duyarlılığında MAKALE_v4.md bölüm 4.3’teki önceki %4,1 ve %13,0 değişimleri referans alınacaktır. Bunlar yöntemsel karar sınırlarıdır. Bilimsel olarak doğrulanmış eşdeğerlik marjları değildir.

1.3. Birincil sonuç n_disr, destekleyici sonuç n_fail olacaktır. İki sonuç ayrı raporlanacak, sonuçlar görüldükten sonra öncelikleri değiştirilmeyecektir.

## 2. Dönem, eşleştirme ve etkinlik

2.1. On-Time analiz dönemi Ocak 2020–Ağustos 2026 olacaktır. Eylül 2026’nın tamamı hem SDR hem BTS tarafından çıkarılacaktır. Aylık uçuşları yarıya bölmek yasaktır.

2.2. SDR’den bağımsız FAA UST paneli kullanılacaktır. MERKEZ paneli duyarlılık kontrolüdür.

2.3. Eşleştirme anahtarı geçerli tescil dönemi, normalize edilmiş tescil ve takvim ayıdır. Tescil değişiklikleri aircraft_id üzerinden izlenecektir. Birden fazla uçakla eşleşen aylar karantinaya alınacaktır.

2.4. İşletmeci On-Time Reporting_Airline alanından atanacaktır. Eski SDR işletmeci ataması örnekleme koşulu olmayacaktır.

2.5. **Etkin ay**, en az bir gerçekleşen kalkış bulunan aydır. İptal edilen uçuşlar dışlanacak, kalkış gerçekleştiren divert uçuşları bir kez sayılacaktır. Gerçekleşen uçuş alanının divert kapsamı [DOGRULANMADI]. Çift sayım kontrol edilmeden analiz başlatılmayacaktır.

2.6. Birincil maruziyet gerçekleşen kalkıştır. İkincil maruziyetler blok saat ve etkin ay sayısıdır. Kalkış, uçuş döngüsüne bağlı operasyonel maruziyeti temsil eder. Blok saat kullanım süresine duyarlılığı sınar.

2.7. Geniş gövdede BTS eşleşme payları Airbus için %39,9, Boeing için %32,8’dir. Eşleşenlerde bile uluslararası kullanım eksiktir. Geniş gövde ve kargoda On-Time üzerinden toplam uçuş başına üretici karşılaştırması yapılmayacaktır (kapsam_cikti.txt).

## 3. Numeratör ve payda uyumu

3.1. SDR’ler olay tarihine göre aya atanacaktır. Yalnız etkin aylardaki olaylar uçuş modellerine alınacaktır. SDR bulunmayan etkin aylar sıfır olayla korunacaktır.

3.2. Model satırı aircraft_id × yıl × Reporting_Airline olacaktır. Yalnız uygun aylardan aşağıdaki toplamlar üretilecektir.

- D = gerçekleşen kalkış toplamı
- H = blok dakika toplamı / 60
- M = etkin ay sayısı
- W = etkin aylardaki geçerli tescil günleri / ilgili yılın gün sayısı
- Y = ilgili etkin aylardaki SDR sayısı

3.3. Tamamen veya kısmen eksik blok dakikaları sıfır kabul edilmeyecektir. H karşılaştırması, eksiksiz blok verisi bulunan ortak satırlarda D modeli yeniden kurularak yapılacaktır.

3.4. En az bir etkin ayı bulunan uçak-yıllarında aşağıdaki oran üretici, işletmeci ve sonuç bazında yayımlanacaktır.

Etkinlik dışı SDR payı = 100 × etkin olmayan aylardaki SDR / bütün uygun aylardaki SDR

Sıfır kalkış bildirilen aylar ile BTS kaydı bulunmayan aylar ayrı gösterilecektir. Payda sıfırsa sonuç tanımsızdır. Hiç BTS eşleşmesi olmayan uçaklar ayrıca raporlanacaktır.

3.5. Etkin ay içindeki uluslararası ve bakım kaynaklı SDR’ler ayrıştırılamıyorsa tahmin, iç hat kalkışına normalize edilmiş SDR yoğunluğu olarak adlandırılacaktır.

## 4. Ortak model

4.1. y5_models.py ve z_ortak.py temel alınacaktır.

NB2 modeli = airbus + C(year) + C(op_grp) + C(age5)

Offset = log(maruziyet)

IRR = exp(airbus katsayısı)

4.2. Takvim yaşı eksik satırlar çıkarılacaktır. İşletmeci grupları W üzerinden 30 uçak-yılı sınırıyla bir kez oluşturulup paydalar arasında sabit tutulacaktır. Standart hatalar aircraft_id düzeyinde kümelenecektir.

## 5. Birincil analizler

### 5.1. A1 — Dar gövdede saf payda etkisi

Aynı etkin satırlar, olaylar, yaş grupları ve işletmecilerle önce W, ardından D kullanılacaktır.

Değişim = 100 × abs(IRR_D / IRR_W − 1)

- **AYAKTA:** değişim ≤ %4,1.
- **ZAYIFLADI:** %4,1 < değişim ≤ %13,0.
- **ÇÜRÜDÜ:** değişim > %13,0.

Bu karar düzeltilmiş tahminin payda kararlılığına aittir. Tam tescil panelinden etkin örnekleme geçiş ayrıca raporlanacak, saf payda etkisine katılmayacaktır. H ve M destekleyici kontrollerdir.

### 5.2. A2 — İşletmeci heterojenliği

DL, UA ve AA için ayrı D modellerinde yıl ve takvim yaşı kontrol edilecektir. Birleşik modele airbus × işletmeci etkileşimi eklenecek, ortak Wald testi uygulanacaktır.

- **AYAKTA:** Etkileşim p < 0,001 ve en az iki işletmecinin %95 GA’ları 1’in karşı taraflarında.
- **ÇÜRÜDÜ:** Üç işletmecinin %95 GA’ları tamamen aynı tarafta ve etkileşim p ≥ 0,05.
- **ZAYIFLADI:** Diğer geçerli sonuçlar.

### 5.3. A3 — 737 NG/A320ceo ortak yaş

A2, yalnız B737 NG ve A320ceo ailesinde tekrarlanacaktır. Her işletmecide her nesil için toplam W ≥ 30, her korunacak age5 grubunda iki nesil için ayrı ayrı W ≥ 20 şarttır. Ortak yaş desteği işletmeci içinde yeniden hesaplanacaktır.

- **AYAKTA:** Delta alt GA > 1, United üst GA < 1 ve etkileşim p < 0,001.
- **ÇÜRÜDÜ:** Delta ve United GA’ları tamamen aynı tarafta veya iki yön de anlamlı biçimde tersine dönmüş.
- **ZAYIFLADI:** Diğer geçerli sonuçlar.

Tersine dönüş özgün yön hipotezini çürütür, heterojenliği desteklemeye devam edebilir.

### 5.4. A4 — İşletmeci düzeyinde belirsizlik

A1’in D modelinde DIGER dahil her gerçek taşıyıcı ayrı ayrı çıkarılacaktır. Gruplama yeniden hesaplanmayacaktır.

Jackknife varyansı = (G−1)/G × toplam (b_g − b_tam)^2

b, log(IRR) katsayısıdır. %95 GA için t(G−1) kullanılacaktır (MAKALE_v4.md, Tablo 2).

- **AYAKTA:** Jackknife GA 1’i içeriyor ve çıkarma tahminleri 1’in iki tarafına düşüyor.
- **ÇÜRÜDÜ:** Jackknife GA 1’i dışlıyor ve bütün çıkarma tahminleri aynı tarafta.
- **ZAYIFLADI:** Diğer geçerli sonuçlar.

### 5.5. A5 — B-43 envanter doğrulaması

2020–2025 UST panelinde aynı yıl ve tescille eşleşen, OPERATING_STATUS değeri büyük harfe çevrildiğinde Y olan uçaklar korunacaktır. Seri numarası ve üretici uyuşmazlıkları karantinaya alınacaktır. AIRCRAFT_STATUS faaliyet göstergesi olarak kullanılmayacaktır.

Geniş gövde ve kargo ayrı incelenecek, yıllık W kullanılacaktır. Geniş gövde n_fail modeli Delta çıkarılarak tekrarlanacaktır.

- **AYAKTA:** Delta çıkarılınca IRR değişimi > %13,0 ve GA 1’i içeriyor.
- **ÇÜRÜDÜ:** Değişim ≤ %4,1 ve iki GA tamamen aynı tarafta.
- **ZAYIFLADI:** Diğer geçerli sonuçlar.

Kargoda envanter kısıtının etkisi A1 eşikleriyle ayrıca sınıflandırılacaktır. B-43 yıllık faaliyet göstergesidir, aylık kullanım kanıtı sağlamaz.

## 6. Bağımsız işletmeci doğrulaması

6.1. Eski atama değiştirilmeden On-Time ve B-43 işletmecileriyle ayrı ayrı karşılaştırılacaktır. Kod eşleme tablosu SDR sonuçlarından önce dondurulacaktır.

6.2. Eşleşme kapsamı, doğru atama yüzdesi ve karışıklık matrisi atama kademesine ve SDR varlığına göre yayımlanacaktır. UNKNOWN kayıtlarının çözülebilen payı ayrıca gösterilecektir. Eşleşmemek yanlış atama sayılmayacaktır.

## 7. Divert geçerlilik kontrolü

7.1. 737 NG’de W ≥ 100 olan işletmecilerin aynı etkin aylarında BTS divert/D ile plansız iniş kodlu aksatan SDR/D karşılaştırılacaktır. Kesin SDR tedbir kodları [DOGRULANMADI]. Kod doğrulanamazsa analiz uygulanmayacaktır.

7.2. American/Southwest SDR oran oranının BTS divert oran oranına göre fazlalığı > %13 ise **AYAKTA**, %4,1–13 aralığında **ZAYIFLADI**, ≤ %4,1 ise **ÇÜRÜDÜ** olarak sınıflandırılacaktır. Bu karar yalnız göreli ayrışma hipotezine aittir.

7.3. Hava durumu, rota, meydan, teknik olmayan divertler ve tedbir kodlarının kapsam farkı nedeniyle bu karşılaştırma eksik bildirim oranını veya kurumsal raporlama nedenini belirleyemez.

## 8. Kabul ve yakınsama

8.1. Mükerrer uçak-gün, çoğaltılmış SDR, negatif maruziyet, divert > kalkış ve eşleştirme kaynaklı sayım farkı sıfır olmalıdır. A1 satır kimlikleri ve olay toplamları birebir eşleşmelidir.

8.2. İki üretici ve en az 100 satır gereklidir. Optimizasyon sırası BFGS 500, Newton 500, Nelder–Mead 3000 iterasyondur. Yakınsama, sonlu katsayılar ve pozitif sonlu standart hatalar zorunludur.

8.3. Başarısız model veya eksik jackknife tekrarı **DEĞERLENDİRİLEMEDİ** olarak kaydedilecektir. Poisson kontrolü başarısız NB2 kararının yerine geçirilmeyecektir.

## 9. Genel hüküm ve kalan açıklar

9.1. Ana tez A2 ve A3 birlikte AYAKTA ise AYAKTA, ikisi birlikte ÇÜRÜDÜ ve ters yönlü heterojenlik yoksa ÇÜRÜDÜ, diğer geçerli birleşimlerde ZAYIFLADI sayılacaktır.

9.2. Uluslararası kullanım, gerçek bakım maruziyeti, motor konfigürasyonu, aylık faaliyet içindeki yerde kalma süresi, olayın gerçekleştiği uçuş ve bildirim eğiliminin gerçek arıza sıklığından ayrıştırılması açık kalacaktır. Hiçbir karar üretici emniyet üstünlüğü anlamına gelmeyecektir.