# BTS uçuş maruziyeti analizi: sonuç raporu

Plan: `is/bts_plani.md`. Betikler: `yeni/src/b_1..b_5`; tablolar: `yeni/results/tables/b_*.csv`; panel (uçak x ay, UST ve MERKEZ): `yeni/data/processed/b_panel.parquet`.
Birincil: UST paneli, n_disr. Destek: n_fail. Duyarlılık: MERKEZ. IRR = Airbus/Boeing. Hiçbir sonuç üretici emniyet üstünlüğü anlamına gelmez.

## 0. Genel hüküm (plan 9.1)

- n_disr (birincil): **AYAKTA** (A2 AYAKTA, A3 AYAKTA).
- n_fail (destek): **ZAYIFLADI** (A2 ZAYIFLADI, A3 ZAYIFLADI).

## 1. Tüm kararlar

| senaryo | analiz | sonuc | deger | karar | not_ |
|---|---|---|---|---|---|
| UST | A1 | n_disr | 11.571 | ZAYIFLADI | IRR_W=0.980, IRR_D=0.866 |
| UST | A2 | n_disr | 8.23e-36 | AYAKTA | Delta 1.535 [1.368-1.723]; United 0.514 [0.455-0.581]; American 0.721 [0.646-0.804] |
| UST | A3 | n_disr | 2.29e-24 | AYAKTA | Delta 1.572 [1.356-1.823]; United 0.656 [0.583-0.739]; American 0.743 [0.662-0.835] |
| UST | A4 | n_disr | 0.464 | ZAYIFLADI | GA [0.464-1.618], cikarma 0.700-0.998 |
| UST | A1 | n_fail | 12.963 | ZAYIFLADI | IRR_W=0.984, IRR_D=0.857 |
| UST | A2 | n_fail | 3.13e-22 | ZAYIFLADI | Delta 0.901 [0.830-0.978]; United 0.649 [0.595-0.707]; American 1.019 [0.967-1.073] |
| UST | A3 | n_fail | 1.55e-20 | ZAYIFLADI | Delta 1.054 [0.968-1.148]; United 0.730 [0.666-0.799]; American 1.072 [1.015-1.132] |
| UST | A4 | n_fail | 0.582 | ZAYIFLADI | GA [0.582-1.261], cikarma 0.745-0.921 |
| MERKEZ | A1 | n_disr | 11.532 | ZAYIFLADI | IRR_W=0.981, IRR_D=0.868 |
| MERKEZ | A2 | n_disr | 3.11e-36 | AYAKTA | Delta 1.538 [1.371-1.725]; United 0.514 [0.455-0.581]; American 0.721 [0.646-0.804] |
| MERKEZ | A3 | n_disr | 1.15e-24 | AYAKTA | Delta 1.577 [1.360-1.827]; United 0.656 [0.582-0.739]; American 0.743 [0.662-0.835] |
| MERKEZ | A4 | n_disr | 0.463 | ZAYIFLADI | GA [0.463-1.627], cikarma 0.700-1.000 |
| MERKEZ | A1 | n_fail | 12.918 | ZAYIFLADI | IRR_W=0.987, IRR_D=0.859 |
| MERKEZ | A2 | n_fail | 3.82e-22 | ZAYIFLADI | Delta 0.905 [0.834-0.982]; United 0.648 [0.595-0.706]; American 1.019 [0.967-1.073] |
| MERKEZ | A3 | n_fail | 6.92e-21 | ZAYIFLADI | Delta 1.063 [0.977-1.157]; United 0.729 [0.665-0.798]; American 1.072 [1.015-1.132] |
| MERKEZ | A4 | n_fail | 0.587 | ZAYIFLADI | GA [0.587-1.258], cikarma 0.749-0.921 |
| UST | A5 genis (ek) | n_disr | 4.820 | ZAYIFLADI | genis, B-43 isletmeci: tum 1.247 [1.086-1.433], Delta'siz 1.308 [1.057-1.618] |
| UST | A5 genis (birincil, n_fail karar) | n_fail | 11.670 | ZAYIFLADI | genis, B-43 isletmeci: tum 1.610 [1.464-1.772], Delta'siz 1.423 [1.232-1.643] |
| UST | A5 genis (ek) | n_disr | 3.950 | CURUDU | genis, panel isletmeci (duyarlilik): tum 1.246 [1.085-1.430], Delta'siz 1.295 [1.047-1.601] |
| UST | A5 genis (ek) | n_fail | 11.373 | ZAYIFLADI | genis, panel isletmeci (duyarlilik): tum 1.620 [1.474-1.780], Delta'siz 1.435 [1.246-1.654] |
| UST | A5 kargo (tum govde) | n_disr | 7.910 | ZAYIFLADI | once 1.393 [1.162-1.670], sonra 1.283 [1.064-1.547] |
| UST | A5 kargo (tum govde) | n_fail | 0.051 | AYAKTA | once 1.431 [1.240-1.651], sonra 1.430 [1.234-1.657] |
| UST | A5 kargo genis govde | n_disr | 9.043 | ZAYIFLADI | once 1.176 [0.915-1.511], sonra 1.282 [0.995-1.652] |
| UST | A5 kargo genis govde | n_fail | 6.860 | ZAYIFLADI | once 1.369 [1.121-1.673], sonra 1.463 [1.208-1.772] |
| UST | Divert (KESIFSEL) | aksatan SDR kod A | 807.0 | AYAKTA | AA/WN SDR orani 14.313, BTS divert orani 1.578 |
| MERKEZ | Divert (KESIFSEL) | aksatan SDR kod A | 807.0 | AYAKTA | AA/WN SDR orani 14.313, BTS divert orani 1.578 |

`deger`: A1 ve A5 için % değişim; A2/A3 için etkileşim Wald p; A4 için jackknife alt sınır; Divert için % fazlalık.

## 2. A1: dar gövdede payda etkisi

| senaryo | sonuc | payda | n_satir | n_ucak | olay | maruziyet | IRR | lo | hi | p | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UST | n_disr | W | 27566 | 4912 | 11135 | 23988.5 | 0.980 | 0.920 | 1.043 | 0.523 | TAMAM |
| UST | n_disr | D | 27566 | 4912 | 11135 | 28727206 | 0.866 | 0.809 | 0.928 | 4.21e-05 | TAMAM |
| UST | n_disr | M | 27566 | 4912 | 11135 | 287869 | 0.980 | 0.920 | 1.043 | 0.521 | TAMAM |
| UST | n_disr | H_ortak | 27566 | 4912 | 11133 | 72553732.8 | 0.869 | 0.814 | 0.927 | 2.22e-05 | TAMAM |
| UST | n_disr | D_H_ortak | 27566 | 4912 | 11133 | 28726979 | 0.866 | 0.809 | 0.928 | 4.19e-05 | TAMAM |
| UST | n_disr | W_H_ortak | 27566 | 4912 | 11133 | 23988.1 | 0.980 | 0.920 | 1.043 | 0.522 | TAMAM |
| UST | n_fail | W | 27566 | 4912 | 86082 | 23988.5 | 0.984 | 0.946 | 1.024 | 0.429 | TAMAM |
| UST | n_fail | D | 27566 | 4912 | 86082 | 28727206 | 0.857 | 0.817 | 0.898 | 1.09e-10 | TAMAM |
| UST | n_fail | M | 27566 | 4912 | 86082 | 287869 | 0.984 | 0.946 | 1.024 | 0.427 | TAMAM |
| UST | n_fail | H_ortak | 27566 | 4912 | 86078 | 72553732.8 | 0.868 | 0.833 | 0.904 | 1.24e-11 | TAMAM |
| UST | n_fail | D_H_ortak | 27566 | 4912 | 86078 | 28726979 | 0.857 | 0.817 | 0.898 | 1.09e-10 | TAMAM |
| UST | n_fail | W_H_ortak | 27566 | 4912 | 86078 | 23988.1 | 0.984 | 0.946 | 1.024 | 0.429 | TAMAM |
| MERKEZ | n_disr | W | 27552 | 4912 | 11135 | 23943.7 | 0.981 | 0.921 | 1.044 | 0.544 | TAMAM |
| MERKEZ | n_disr | D | 27552 | 4912 | 11135 | 28701986 | 0.868 | 0.810 | 0.929 | 5.05e-05 | TAMAM |
| MERKEZ | n_disr | M | 27552 | 4912 | 11135 | 287607 | 0.981 | 0.921 | 1.044 | 0.545 | TAMAM |
| MERKEZ | n_disr | H_ortak | 27552 | 4912 | 11133 | 72487237.2 | 0.870 | 0.815 | 0.928 | 2.62e-05 | TAMAM |
| MERKEZ | n_disr | D_H_ortak | 27552 | 4912 | 11133 | 28701759 | 0.868 | 0.810 | 0.929 | 5.03e-05 | TAMAM |
| MERKEZ | n_disr | W_H_ortak | 27552 | 4912 | 11133 | 23943.2 | 0.981 | 0.921 | 1.044 | 0.543 | TAMAM |
| MERKEZ | n_fail | W | 27552 | 4912 | 86082 | 23943.7 | 0.987 | 0.949 | 1.026 | 0.506 | TAMAM |
| MERKEZ | n_fail | D | 27552 | 4912 | 86082 | 28701986 | 0.859 | 0.820 | 0.900 | 2.25e-10 | TAMAM |
| MERKEZ | n_fail | M | 27552 | 4912 | 86082 | 287607 | 0.987 | 0.949 | 1.026 | 0.506 | TAMAM |
| MERKEZ | n_fail | H_ortak | 27552 | 4912 | 86078 | 72487237.2 | 0.870 | 0.835 | 0.906 | 2.75e-11 | TAMAM |
| MERKEZ | n_fail | D_H_ortak | 27552 | 4912 | 86078 | 28701759 | 0.859 | 0.820 | 0.900 | 2.25e-10 | TAMAM |
| MERKEZ | n_fail | W_H_ortak | 27552 | 4912 | 86078 | 23943.2 | 0.987 | 0.949 | 1.026 | 0.506 | TAMAM |

W = etkin aylardaki tescil süresi (uçak-yılı), D = kalkış, M = etkin ay, H = blok saat. `*_H_ortak`: blok toplamı boş/sıfır uçak-ayları atılıp satırlar yeniden kurulmuş örnek.

### Tam uygun aydan etkin aya örneklem geçişi (aynı uçak-yılları, W paydası; saf payda etkisine katılmaz)

| senaryo | sonuc | IRR_W_tum_uygun_ay | lo | hi | IRR_W_etkin | degisim_yuzde | n_tum | n_etkin | olay_tum | olay_etkin | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UST | n_disr | 0.980 | 0.922 | 1.043 | 0.980 | 0.078 | 27566 | 27566 | 11173 | 11135 | TAMAM |
| UST | n_fail | 0.990 | 0.951 | 1.030 | 0.984 | 0.566 | 27566 | 27566 | 89106 | 86082 | TAMAM |
| MERKEZ | n_disr | 0.980 | 0.921 | 1.042 | 0.981 | 0.081 | 27552 | 27552 | 11173 | 11135 | TAMAM |
| MERKEZ | n_fail | 0.991 | 0.952 | 1.031 | 0.987 | 0.422 | 27552 | 27552 | 89106 | 86082 | TAMAM |

## 3. A2: işletmeci heterojenliği (dar gövde, D)

| senaryo | sonuc | ad | n_satir | n_ucak | airbus_W | boeing_W | IRR | lo | hi | p | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UST | n_disr | Delta | 5053 | 843 | 1995.3 | 2412.4 | 1.535 | 1.368 | 1.723 | 3.11e-13 | TAMAM |
| UST | n_disr | United | 4967 | 939 | 1067.4 | 3087.7 | 0.514 | 0.455 | 0.581 | 1.97e-26 | TAMAM |
| UST | n_disr | American | 5619 | 907 | 2871.6 | 2185.4 | 0.721 | 0.646 | 0.804 | 4.39e-09 | TAMAM |
| UST | n_fail | Delta | 5053 | 843 | 1995.3 | 2412.4 | 0.901 | 0.830 | 0.978 | 0.013 | TAMAM |
| UST | n_fail | United | 4967 | 939 | 1067.4 | 3087.7 | 0.649 | 0.595 | 0.707 | 5.65e-23 | TAMAM |
| UST | n_fail | American | 5619 | 907 | 2871.6 | 2185.4 | 1.019 | 0.967 | 1.073 | 0.484 | TAMAM |
| MERKEZ | n_disr | Delta | 5040 | 843 | 1972.4 | 2412.1 | 1.538 | 1.371 | 1.725 | 2.38e-13 | TAMAM |
| MERKEZ | n_disr | United | 4966 | 939 | 1066.2 | 3081.9 | 0.514 | 0.455 | 0.581 | 1.80e-26 | TAMAM |
| MERKEZ | n_disr | American | 5619 | 907 | 2871.5 | 2184.7 | 0.721 | 0.646 | 0.804 | 4.39e-09 | TAMAM |
| MERKEZ | n_fail | Delta | 5040 | 843 | 1972.4 | 2412.1 | 0.905 | 0.834 | 0.982 | 0.017 | TAMAM |
| MERKEZ | n_fail | United | 4966 | 939 | 1066.2 | 3081.9 | 0.648 | 0.595 | 0.706 | 4.79e-23 | TAMAM |
| MERKEZ | n_fail | American | 5619 | 907 | 2871.5 | 2184.7 | 1.019 | 0.967 | 1.073 | 0.484 | TAMAM |

| senaryo | sonuc | isletmeciler | n_satir | chi2 | df | wald_p | durum |
|---|---|---|---|---|---|---|---|
| UST | n_disr | AALA,CALA,DALA | 15639 | 161.6 | 2 | 8.23e-36 | TAMAM |
| UST | n_fail | AALA,CALA,DALA | 15639 | 99.032 | 2 | 3.13e-22 | TAMAM |
| MERKEZ | n_disr | AALA,CALA,DALA | 15625 | 163.5 | 2 | 3.11e-36 | TAMAM |
| MERKEZ | n_fail | AALA,CALA,DALA | 15625 | 98.633 | 2 | 3.82e-22 | TAMAM |

## 4. A3: 737 NG / A320ceo, ortak yaş (D)

| senaryo | sonuc | ad | yas | n_satir | airbus_W | boeing_W | IRR | lo | hi | p | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UST | n_disr | Delta | 0-4,15-19,20-24,25+,5-9 | 2861 | 1443.4 | 1142.6 | 1.572 | 1.356 | 1.823 | 1.94e-09 | TAMAM |
| UST | n_disr | United | 15-19,20-24,25+ | 2383 | 953.1 | 1091.3 | 0.656 | 0.583 | 0.739 | 4.13e-12 | TAMAM |
| UST | n_disr | American | 0-4,10-14,15-19,20-24,25+,5-9 | 4733 | 2476.3 | 1851.6 | 0.743 | 0.662 | 0.835 | 5.36e-07 | TAMAM |
| UST | n_fail | Delta | 0-4,15-19,20-24,25+,5-9 | 2861 | 1443.4 | 1142.6 | 1.054 | 0.968 | 1.148 | 0.229 | TAMAM |
| UST | n_fail | United | 15-19,20-24,25+ | 2383 | 953.1 | 1091.3 | 0.730 | 0.666 | 0.799 | 1.11e-11 | TAMAM |
| UST | n_fail | American | 0-4,10-14,15-19,20-24,25+,5-9 | 4733 | 2476.3 | 1851.6 | 1.072 | 1.015 | 1.132 | 0.013 | TAMAM |
| MERKEZ | n_disr | Delta | 0-4,15-19,20-24,25+,5-9 | 2849 | 1421.7 | 1142.6 | 1.577 | 1.360 | 1.827 | 1.49e-09 | TAMAM |
| MERKEZ | n_disr | United | 15-19,20-24,25+ | 2382 | 953.1 | 1089.7 | 0.656 | 0.582 | 0.739 | 3.92e-12 | TAMAM |
| MERKEZ | n_disr | American | 0-4,10-14,15-19,20-24,25+,5-9 | 4733 | 2476.3 | 1851.6 | 0.743 | 0.662 | 0.835 | 5.36e-07 | TAMAM |
| MERKEZ | n_fail | Delta | 0-4,15-19,20-24,25+,5-9 | 2849 | 1421.7 | 1142.6 | 1.063 | 0.977 | 1.157 | 0.156 | TAMAM |
| MERKEZ | n_fail | United | 15-19,20-24,25+ | 2382 | 953.1 | 1089.7 | 0.729 | 0.665 | 0.798 | 9.62e-12 | TAMAM |
| MERKEZ | n_fail | American | 0-4,10-14,15-19,20-24,25+,5-9 | 4733 | 2476.3 | 1851.6 | 1.072 | 1.015 | 1.132 | 0.013 | TAMAM |

| senaryo | sonuc | isletmeciler | n_satir | chi2 | df | wald_p | durum |
|---|---|---|---|---|---|---|---|
| UST | n_disr | AALA,CALA,DALA | 9977 | 108.9 | 2 | 2.29e-24 | TAMAM |
| UST | n_fail | AALA,CALA,DALA | 9977 | 91.230 | 2 | 1.55e-20 | TAMAM |
| MERKEZ | n_disr | AALA,CALA,DALA | 9964 | 110.2 | 2 | 1.15e-24 | TAMAM |
| MERKEZ | n_fail | AALA,CALA,DALA | 9964 | 92.839 | 2 | 6.92e-21 | TAMAM |

## 5. A4: işletmeci jackknife (A1 D modeli)

| senaryo | sonuc | G | IRR | lo | hi | cikarma_min | cikarma_max | eksik_tekrar | durum |
|---|---|---|---|---|---|---|---|---|---|
| UST | n_disr | 10 | 0.866 | 0.464 | 1.618 | 0.700 | 0.998 | 0 | TAMAM |
| UST | n_fail | 10 | 0.857 | 0.582 | 1.261 | 0.745 | 0.921 | 0 | TAMAM |
| MERKEZ | n_disr | 10 | 0.868 | 0.463 | 1.627 | 0.700 | 1.000 | 0 | TAMAM |
| MERKEZ | n_fail | 10 | 0.859 | 0.587 | 1.258 | 0.749 | 0.921 | 0 | TAMAM |

| sonuc | cikarilan | op_W | IRR | durum |
|---|---|---|---|---|
| n_disr | AALA | 5057.0 | 0.998 | TAMAM |
| n_disr | ASAA | 1360.3 | 0.867 | TAMAM |
| n_disr | CALA | 4155.1 | 0.989 | TAMAM |
| n_disr | DALA | 4407.7 | 0.700 | TAMAM |
| n_disr | F3LA | 834.0 | 0.867 | TAMAM |
| n_disr | GTIA | 1028.1 | 0.867 | TAMAM |
| n_disr | HALA | 204.0 | 0.830 | TAMAM |
| n_disr | SWAA | 4903.6 | 0.864 | TAMAM |
| n_disr | WX0A | 556.1 | 0.866 | TAMAM |
| n_disr | YENA | 1482.8 | 0.869 | TAMAM |
| n_fail | AALA | 5057.0 | 0.745 | TAMAM |
| n_fail | ASAA | 1360.3 | 0.891 | TAMAM |
| n_fail | CALA | 4155.1 | 0.915 | TAMAM |
| n_fail | DALA | 4407.7 | 0.921 | TAMAM |
| n_fail | F3LA | 834.0 | 0.856 | TAMAM |
| n_fail | GTIA | 1028.1 | 0.859 | TAMAM |
| n_fail | HALA | 204.0 | 0.824 | TAMAM |
| n_fail | SWAA | 4903.6 | 0.845 | TAMAM |
| n_fail | WX0A | 556.1 | 0.852 | TAMAM |
| n_fail | YENA | 1482.8 | 0.865 | TAMAM |

## 6. A5: B-43 envanteri (2020-2025, yıllık W, UST)

| senaryo | eslesen_ucak_yil | karantina_ucak_yil | karantina_seri | karantina_uretici | cok_tasiyicili_ucak_yil |
|---|---|---|---|---|---|
| UST | 32164 | 441 | 28 | 414 | 69 |
| MERKEZ | 32124 | 437 | 26 | 412 | 69 |

| model | sonuc | n_satir | n_ucak | airbus_W | boeing_W | olay | IRR | lo | hi | p | durum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| genis, B-43 isletmeci - tum | n_disr | 6812 | 1325 | 1272 | 5538.2 | 3854 | 1.247 | 1.086 | 1.433 | 0.002 | TAMAM |
| genis, B-43 isletmeci - Delta cikarildi | n_disr | 5915 | 1142 | 741 | 5172.2 | 3336 | 1.308 | 1.057 | 1.618 | 0.014 | TAMAM |
| genis, B-43 isletmeci - tum | n_fail | 6812 | 1325 | 1272 | 5538.2 | 22222 | 1.610 | 1.464 | 1.772 | 1.23e-22 | TAMAM |
| genis, B-43 isletmeci - Delta cikarildi | n_fail | 5915 | 1142 | 741 | 5172.2 | 17783 | 1.423 | 1.232 | 1.643 | 1.66e-06 | TAMAM |
| genis, panel isletmeci (duyarlilik) - tum | n_disr | 6775 | 1314 | 1270 | 5503.2 | 3853 | 1.246 | 1.085 | 1.430 | 0.002 | TAMAM |
| genis, panel isletmeci (duyarlilik) - Delta cikarildi | n_disr | 5878 | 1131 | 739 | 5137.2 | 3335 | 1.295 | 1.047 | 1.601 | 0.017 | TAMAM |
| genis, panel isletmeci (duyarlilik) - tum | n_fail | 6775 | 1314 | 1270 | 5503.2 | 22219 | 1.620 | 1.474 | 1.780 | 1.25e-23 | TAMAM |
| genis, panel isletmeci (duyarlilik) - Delta cikarildi | n_fail | 5878 | 1131 | 739 | 5137.2 | 17780 | 1.435 | 1.246 | 1.654 | 5.47e-07 | TAMAM |
| kargo (tum govde) - tum UST | n_disr | 6875 | 1255 | 1372.8 | 5458.7 | 2969 | 1.393 | 1.162 | 1.670 | 3.33e-04 | TAMAM |
| kargo (tum govde) - B-43 kisitli | n_disr | 5142 | 1058 | 752.5 | 4386.3 | 2487 | 1.283 | 1.064 | 1.547 | 0.009 | TAMAM |
| kargo (tum govde) - tum UST | n_fail | 6875 | 1255 | 1372.8 | 5458.7 | 13380 | 1.431 | 1.240 | 1.651 | 9.42e-07 | TAMAM |
| kargo (tum govde) - B-43 kisitli | n_fail | 5142 | 1058 | 752.5 | 4386.3 | 11783 | 1.430 | 1.234 | 1.657 | 2.09e-06 | TAMAM |
| kargo genis govde - tum UST | n_disr | 4495 | 816 | 788.5 | 3682.6 | 2239 | 1.176 | 0.915 | 1.511 | 0.206 | TAMAM |
| kargo genis govde - B-43 kisitli | n_disr | 3742 | 745 | 629 | 3111.2 | 2007 | 1.282 | 0.995 | 1.652 | 0.055 | TAMAM |
| kargo genis govde - tum UST | n_fail | 4495 | 816 | 788.5 | 3682.6 | 10686 | 1.369 | 1.121 | 1.673 | 0.002 | TAMAM |
| kargo genis govde - B-43 kisitli | n_fail | 3742 | 745 | 629 | 3111.2 | 9614 | 1.463 | 1.208 | 1.772 | 9.91e-05 | TAMAM |

## 7. Etkinlik dışı SDR payı (plan 3.4; en az bir etkin ayı olan uçak-yılları, UST)

İşletmeci satırlarında yalnız en az 30 SDR olanlar (tamamı CSV'de). Pay %.

| uretici | isletmeci | sonuc | sdr_uygun_ay | sdr_sifir_kalkis | sdr_bts_yok | pay_sifir_kalkis | pay_bts_yok | etkin_disi_pay | ay_etkin | ay_bts_yok |
|---|---|---|---|---|---|---|---|---|---|---|
| tum | tum | n_disr | 13541 | 3 | 402 | 0.022 | 2.969 | 2.991 | 328050 | 35699 |
| tum | tum | n_fail | 105652 | 40 | 6256 | 0.038 | 5.921 | 5.959 | 328050 | 35699 |
| Airbus | tum | n_disr | 5738 | 3 | 105 | 0.052 | 1.830 | 1.882 | 131636 | 14668 |
| Airbus | tum | n_fail | 37256 | 20 | 1841 | 0.054 | 4.941 | 4.995 | 131636 | 14668 |
| Boeing | tum | n_disr | 7803 | 0 | 297 | 0 | 3.806 | 3.806 | 196414 | 21031 |
| Boeing | tum | n_fail | 68396 | 20 | 4415 | 0.029 | 6.455 | 6.484 | 196414 | 21031 |
| Airbus | AALA | n_disr | 2102 | 1 | 1 | 0.048 | 0.048 | 0.095 | 35520 | 1839 |
| Airbus | AALA | n_fail | 15104 | 7 | 536 | 0.046 | 3.549 | 3.595 | 35520 | 1839 |
| Airbus | ASAA | n_fail | 61 | 0 | 18 | 0 | 29.508 | 29.508 | 1064 | 561 |
| Airbus | CALA | n_disr | 680 | 0 | 1 | 0 | 0.147 | 0.147 | 12925 | 1907 |
| Airbus | CALA | n_fail | 2303 | 0 | 99 | 0 | 4.299 | 4.299 | 12925 | 1907 |
| Airbus | DALA | n_disr | 1328 | 2 | 86 | 0.151 | 6.476 | 6.627 | 29721 | 4785 |
| Airbus | DALA | n_fail | 8028 | 5 | 855 | 0.062 | 10.650 | 10.713 | 29721 | 4785 |
| Airbus | F3LA | n_disr | 137 | 0 | 1 | 0 | 0.730 | 0.730 | 10137 | 1089 |
| Airbus | F3LA | n_fail | 582 | 0 | 10 | 0 | 1.718 | 1.718 | 10137 | 1089 |
| Airbus | GTIA | n_disr | 410 | 0 | 0 | 0 | 0 | 0 | 12581 | 2035 |
| Airbus | GTIA | n_fail | 3314 | 0 | 20 | 0 | 0.604 | 0.604 | 12581 | 2035 |
| Airbus | HALA | n_disr | 262 | 0 | 2 | 0 | 0.763 | 0.763 | 2798 | 214 |
| Airbus | HALA | n_fail | 1700 | 0 | 35 | 0 | 2.059 | 2.059 | 2798 | 214 |
| Airbus | WX0A | n_disr | 81 | 0 | 0 | 0 | 0 | 0 | 8872 | 525 |
| Airbus | WX0A | n_fail | 1845 | 0 | 20 | 0 | 1.084 | 1.084 | 8872 | 525 |
| Airbus | YENA | n_disr | 719 | 0 | 10 | 0 | 1.391 | 1.391 | 18018 | 1713 |
| Airbus | YENA | n_fail | 4319 | 8 | 248 | 0.185 | 5.742 | 5.927 | 18018 | 1713 |
| Boeing | AALA | n_disr | 2263 | 0 | 43 | 0 | 1.900 | 1.900 | 34921 | 3425 |
| Boeing | AALA | n_fail | 13274 | 4 | 1158 | 0.030 | 8.724 | 8.754 | 34921 | 3425 |
| Boeing | ASAA | n_disr | 466 | 0 | 5 | 0 | 1.073 | 1.073 | 15761 | 1416 |
| Boeing | ASAA | n_fail | 11063 | 11 | 185 | 0.099 | 1.672 | 1.772 | 15761 | 1416 |
| Boeing | CALA | n_disr | 3220 | 0 | 235 | 0 | 7.298 | 7.298 | 50082 | 8796 |
| Boeing | CALA | n_fail | 11324 | 0 | 1800 | 0 | 15.895 | 15.895 | 50082 | 8796 |
| Boeing | DALA | n_disr | 1214 | 0 | 14 | 0 | 1.153 | 1.153 | 34575 | 3292 |
| Boeing | DALA | n_fail | 9887 | 0 | 344 | 0 | 3.479 | 3.479 | 34575 | 3292 |
| Boeing | HALA | n_disr | 76 | 0 | 0 | 0 | 0 | 0 | 1321 | 105 |
| Boeing | HALA | n_fail | 195 | 0 | 3 | 0 | 1.538 | 1.538 | 1321 | 105 |
| Boeing | SWAA | n_disr | 562 | 0 | 0 | 0 | 0 | 0 | 59483 | 3860 |
| Boeing | SWAA | n_fail | 22628 | 5 | 924 | 0.022 | 4.083 | 4.106 | 59483 | 3860 |
| Airbus/Dar | tum | n_disr | 5254 | 1 | 15 | 0.019 | 0.285 | 0.305 | 125007 | 11926 |
| Airbus/Dar | tum | n_fail | 33088 | 15 | 1074 | 0.045 | 3.246 | 3.291 | 125007 | 11926 |
| Airbus/Genis | tum | n_disr | 484 | 2 | 90 | 0.413 | 18.595 | 19.008 | 6629 | 2742 |
| Airbus/Genis | tum | n_fail | 4168 | 5 | 767 | 0.120 | 18.402 | 18.522 | 6629 | 2742 |
| Boeing/Dar | tum | n_disr | 6148 | 0 | 22 | 0 | 0.358 | 0.358 | 171216 | 13901 |
| Boeing/Dar | tum | n_fail | 58187 | 18 | 1983 | 0.031 | 3.408 | 3.439 | 171216 | 13901 |
| Boeing/Genis | tum | n_disr | 1655 | 0 | 275 | 0 | 16.616 | 16.616 | 25198 | 7130 |
| Boeing/Genis | tum | n_fail | 10209 | 2 | 2432 | 0.020 | 23.822 | 23.842 | 25198 | 7130 |

### Hiç BTS eşleşmesi olmayan uçaklar

| senaryo | body | mfr | ucak | hic_eslesmeyen_ucak | W | hic_eslesmeyen_W | n_disr_eslesmeyen | n_fail_eslesmeyen |
|---|---|---|---|---|---|---|---|---|
| UST | Dar | Airbus | 2735 | 601 | 14545.8 | 2547.9 | 224 | 319 |
| UST | Dar | Boeing | 4440 | 1516 | 23643.0 | 7278.6 | 793 | 4507 |
| UST | Genis | Airbus | 386 | 217 | 2196.6 | 1254.4 | 329 | 1383 |
| UST | Genis | Boeing | 1665 | 1194 | 9351.9 | 6512.4 | 2501 | 11274 |
| MERKEZ | Dar | Airbus | 2656 | 522 | 13144.3 | 1626.1 | 224 | 319 |
| MERKEZ | Dar | Boeing | 4229 | 1306 | 20615.5 | 4788.0 | 793 | 4507 |
| MERKEZ | Genis | Airbus | 380 | 211 | 1923.0 | 1032.7 | 329 | 1383 |
| MERKEZ | Genis | Boeing | 1610 | 1141 | 8102.2 | 5313.6 | 2501 | 11276 |

### Uçuş eşleştirme özeti

| kalem | UST | MERKEZ |
|---|---|---|
| bts_ucus | 42113746 | 42113746 |
| karantina_ucus | 0 | 0 |
| eslesmeyen_ucus | 12072374 | 12110789 |
| eslesen_ucus | 30041372 | 30002957 |
| iki_tasiyicili_ucak_ay | 0 | 0 |
| sdr_kabul_pencerede | 304735 | 304735 |
| sdr_panelde | 304735 | 304735 |
| sdr_panel_disi | 0 | 0 |
| panel_ozelligi_eksik_ucak_ay | 0 | 0 |

## 8. Bağımsız işletmeci doğrulaması (plan 6)

Kod eşlemesi (koda sabit yazıldı): `b_isletmeci_kod_esleme.csv`. Eşlemesi olmayan dış kod yanlış sayılmadı. Karışıklık matrisi: `b_atama_karisiklik.csv`.

| senaryo | kaynak | kademe | sdr | ucak_yil | dis_kaynakta | kapsam_pct | esleme_kodu_yok | karsilastirilan | dogru | dogru_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| UST | On-Time | tum | tum | 53111 | 32034 | 60.315 | 0 | 31808 | 31773 | 99.890 |
| UST | On-Time | bilinmiyor | tum | 9537 | 226 | 2.370 | 0 | 0 | 0 | - |
| UST | On-Time | sahip_adi | tum | 1140 | 244 | 21.404 | 0 | 244 | 244 | 100 |
| UST | On-Time | sdr_yakin_yil | tum | 9279 | 4448 | 47.936 | 0 | 4448 | 4424 | 99.460 |
| UST | On-Time | sdr_yil | tum | 33155 | 27116 | 81.786 | 0 | 27116 | 27105 | 99.959 |
| UST | On-Time | tum | SDR var | 33322 | 27128 | 81.412 | 0 | 27128 | 27115 | 99.952 |
| UST | On-Time | tum | SDR yok | 19789 | 4906 | 24.792 | 0 | 4680 | 4658 | 99.530 |
| UST | On-Time | bilinmiyor | SDR var | 68 | 0 | 0 | 0 | 0 | 0 | - |
| UST | On-Time | bilinmiyor | SDR yok | 9469 | 226 | 2.387 | 0 | 0 | 0 | - |
| UST | On-Time | sahip_adi | SDR yok | 1140 | 244 | 21.404 | 0 | 244 | 244 | 100 |
| UST | On-Time | sdr_yakin_yil | SDR var | 99 | 12 | 12.121 | 0 | 12 | 10 | 83.333 |
| UST | On-Time | sdr_yakin_yil | SDR yok | 9180 | 4436 | 48.322 | 0 | 4436 | 4414 | 99.504 |
| UST | On-Time | sdr_yil | SDR var | 33155 | 27116 | 81.786 | 0 | 27116 | 27105 | 99.959 |
| UST | B-43 | tum | tum | 45426 | 32164 | 70.805 | 1137 | 30915 | 30845 | 99.774 |
| UST | B-43 | bilinmiyor | tum | 8525 | 215 | 2.522 | 103 | 0 | 0 | - |
| UST | B-43 | sahip_adi | tum | 832 | 124 | 14.904 | 0 | 124 | 124 | 100 |
| UST | B-43 | sdr_yakin_yil | tum | 7791 | 5270 | 67.642 | 385 | 4885 | 4874 | 99.775 |
| UST | B-43 | sdr_yil | tum | 28278 | 26555 | 93.907 | 649 | 25906 | 25847 | 99.772 |
| UST | B-43 | tum | SDR var | 28413 | 26588 | 93.577 | 679 | 25909 | 25850 | 99.772 |
| UST | B-43 | tum | SDR yok | 17013 | 5576 | 32.775 | 458 | 5006 | 4995 | 99.780 |
| UST | B-43 | bilinmiyor | SDR var | 54 | 6 | 11.111 | 6 | 0 | 0 | - |
| UST | B-43 | bilinmiyor | SDR yok | 8471 | 209 | 2.467 | 97 | 0 | 0 | - |
| UST | B-43 | sahip_adi | SDR yok | 832 | 124 | 14.904 | 0 | 124 | 124 | 100 |
| UST | B-43 | sdr_yakin_yil | SDR var | 81 | 27 | 33.333 | 24 | 3 | 3 | 100 |
| UST | B-43 | sdr_yakin_yil | SDR yok | 7710 | 5243 | 68.003 | 361 | 4882 | 4871 | 99.775 |
| UST | B-43 | sdr_yil | SDR var | 28278 | 26555 | 93.907 | 649 | 25906 | 25847 | 99.772 |
| MERKEZ | On-Time | tum | tum | 48628 | 32011 | 65.828 | 0 | 31787 | 31753 | 99.893 |
| MERKEZ | On-Time | bilinmiyor | tum | 5829 | 224 | 3.843 | 0 | 0 | 0 | - |
| MERKEZ | On-Time | sahip_adi | tum | 918 | 244 | 26.580 | 0 | 244 | 244 | 100 |
| MERKEZ | On-Time | sdr_yakin_yil | tum | 8726 | 4427 | 50.733 | 0 | 4427 | 4404 | 99.480 |
| MERKEZ | On-Time | sdr_yil | tum | 33155 | 27116 | 81.786 | 0 | 27116 | 27105 | 99.959 |
| MERKEZ | On-Time | tum | SDR var | 33322 | 27128 | 81.412 | 0 | 27128 | 27115 | 99.952 |
| MERKEZ | On-Time | tum | SDR yok | 15306 | 4883 | 31.903 | 0 | 4659 | 4638 | 99.549 |
| MERKEZ | On-Time | bilinmiyor | SDR var | 68 | 0 | 0 | 0 | 0 | 0 | - |
| MERKEZ | On-Time | bilinmiyor | SDR yok | 5761 | 224 | 3.888 | 0 | 0 | 0 | - |
| MERKEZ | On-Time | sahip_adi | SDR yok | 918 | 244 | 26.580 | 0 | 244 | 244 | 100 |
| MERKEZ | On-Time | sdr_yakin_yil | SDR var | 99 | 12 | 12.121 | 0 | 12 | 10 | 83.333 |
| MERKEZ | On-Time | sdr_yakin_yil | SDR yok | 8627 | 4415 | 51.177 | 0 | 4415 | 4394 | 99.524 |
| MERKEZ | On-Time | sdr_yil | SDR var | 33155 | 27116 | 81.786 | 0 | 27116 | 27105 | 99.959 |
| MERKEZ | B-43 | tum | tum | 41218 | 32124 | 77.937 | 1134 | 30880 | 30810 | 99.773 |
| MERKEZ | B-43 | bilinmiyor | tum | 5021 | 211 | 4.202 | 101 | 0 | 0 | - |
| MERKEZ | B-43 | sahip_adi | tum | 681 | 122 | 17.915 | 0 | 122 | 122 | 100 |
| MERKEZ | B-43 | sdr_yakin_yil | tum | 7238 | 5236 | 72.340 | 384 | 4852 | 4841 | 99.773 |
| MERKEZ | B-43 | sdr_yil | tum | 28278 | 26555 | 93.907 | 649 | 25906 | 25847 | 99.772 |
| MERKEZ | B-43 | tum | SDR var | 28413 | 26588 | 93.577 | 679 | 25909 | 25850 | 99.772 |
| MERKEZ | B-43 | tum | SDR yok | 12805 | 5536 | 43.233 | 455 | 4971 | 4960 | 99.779 |
| MERKEZ | B-43 | bilinmiyor | SDR var | 54 | 6 | 11.111 | 6 | 0 | 0 | - |
| MERKEZ | B-43 | bilinmiyor | SDR yok | 4967 | 205 | 4.127 | 95 | 0 | 0 | - |
| MERKEZ | B-43 | sahip_adi | SDR yok | 681 | 122 | 17.915 | 0 | 122 | 122 | 100 |
| MERKEZ | B-43 | sdr_yakin_yil | SDR var | 81 | 27 | 33.333 | 24 | 3 | 3 | 100 |
| MERKEZ | B-43 | sdr_yakin_yil | SDR yok | 7157 | 5209 | 72.782 | 360 | 4849 | 4838 | 99.773 |
| MERKEZ | B-43 | sdr_yil | SDR var | 28278 | 26555 | 93.907 | 649 | 25906 | 25847 | 99.772 |

### UNKNOWN kayıtlarının çözülebilen payı

| senaryo | kaynak | unknown_ucak_yil | cozulen | pay_pct | unknown_W | cozulen_W | pay_W_pct |
|---|---|---|---|---|---|---|---|
| UST | On-Time | 9537 | 226 | 2.370 | 8687.3 | 199.0 | 2.290 |
| UST | B-43 | 8525 | 215 | 2.522 | 7991.6 | 215 | 2.690 |
| MERKEZ | On-Time | 5829 | 224 | 3.843 | 4502.4 | 156.9 | 3.485 |
| MERKEZ | B-43 | 5021 | 211 | 4.202 | 3997.8 | 173.4 | 4.338 |

### En büyük uyuşmazlık hücreleri (UST; op = eski atama, dis = dış kaynak)

| kaynak | op | dis | ucak_yil |
|---|---|---|---|
| B-43 | IXXA | eslemesiz:8C | 258 |
| B-43 | BAGA | eslemesiz:MX | 95 |
| B-43 | I5EA | eslemesiz:09Q | 90 |
| B-43 | CNMA | eslemesiz:X9 | 73 |
| B-43 | U2RA | eslemesiz:N8 | 58 |
| B-43 | P5CA | eslemesiz:PO | 45 |
| B-43 | NACA | eslemesiz:NC | 41 |
| B-43 | 2DYA | eslemesiz:1BQ | 39 |
| B-43 | BJNA | eslemesiz:XP | 38 |
| B-43 | GCXA | eslemesiz:GCA | 26 |
| B-43 | 21GA | eslemesiz:2PQ | 25 |
| B-43 | P5CA | UIEA | 25 |
| B-43 | PCSA | eslemesiz:M6 | 24 |
| B-43 | I5PA | eslemesiz:PFQ | 23 |
| B-43 | 4TXA | eslemesiz:37Q | 21 |

## 9. Divert kontrolü (plan 7): KEŞİFSEL

SDR tedbir kodunun resmi listesi yok; PrecautionaryProcedureA-D içinde "A" plansız iniş varsayıldı. 737 NG metin uyumu:

| ifade | grup | kayit | metin_uyumlu | oran_pct |
|---|---|---|---|---|
| brief ifadeleri | kod A | 3272 | 1753 | 53.576 |
| brief ifadeleri | kod A degil | 127404 | 722 | 0.567 |
| brief ifadeleri | kod A & aksatan | 3272 | 1753 | 53.576 |
| brief ifadeleri | metni uyumlu kayitlarda kod A payi | 2475 | 1753 | 70.828 |
| dar (RETURNED TO SERVICE sayilmaz) | kod A | 3272 | 1752 | 53.545 |
| dar (RETURNED TO SERVICE sayilmaz) | kod A degil | 127404 | 512 | 0.402 |
| dar (RETURNED TO SERVICE sayilmaz) | kod A & aksatan | 3272 | 1752 | 53.545 |
| dar (RETURNED TO SERVICE sayilmaz) | metni uyumlu kayitlarda kod A payi | 2264 | 1752 | 77.385 |

| senaryo | carrier | W | D | diverted | sdr_A | n_disr | divert_1000D | sdrA_1000D | sdr_bts_orani |
|---|---|---|---|---|---|---|---|---|---|
| UST | AA | 1884.7 | 1914789 | 6425 | 1357 | 1628 | 3.355 | 0.709 | 0.211 |
| UST | AS | 1001.7 | 1053016 | 3178 | 152 | 394 | 3.018 | 0.144 | 0.048 |
| UST | DL | 1436.1 | 1602413 | 3318 | 268 | 367 | 2.071 | 0.167 | 0.081 |
| UST | UA | 2017.7 | 1853420 | 5231 | 1048 | 1477 | 2.822 | 0.565 | 0.200 |
| UST | WN | 3920.2 | 6604369 | 14042 | 327 | 501 | 2.126 | 0.050 | 0.023 |
| MERKEZ | AA | 1884.7 | 1914789 | 6425 | 1357 | 1628 | 3.355 | 0.709 | 0.211 |
| MERKEZ | AS | 1001.7 | 1053016 | 3178 | 152 | 394 | 3.018 | 0.144 | 0.048 |
| MERKEZ | DL | 1435.2 | 1601550 | 3314 | 268 | 367 | 2.069 | 0.167 | 0.081 |
| MERKEZ | UA | 2016.1 | 1852214 | 5230 | 1048 | 1477 | 2.824 | 0.566 | 0.200 |
| MERKEZ | WN | 3919.9 | 6603976 | 14042 | 327 | 501 | 2.126 | 0.050 | 0.023 |

| senaryo | deger | karar | not_ |
|---|---|---|---|
| UST | 807.0 | AYAKTA | AA/WN SDR orani 14.313, BTS divert orani 1.578 |
| MERKEZ | 807.0 | AYAKTA | AA/WN SDR orani 14.313, BTS divert orani 1.578 |

Bu fark eksik bildirim oranını ya da kurumsal raporlama nedenini belirlemez (plan 7.3). Kod kullanım alışkanlığı işletmeciler arasında farklı olabilir.

## 10. Kabul testleri (plan 8.1)

| senaryo | test | deger | gecti |
|---|---|---|---|
| UST | H ortak orneginde dislanan etkin ucak-ay (Dar, blok bos) | 5 | - |
| UST | mukerrer ucak-gun | 0 | evet |
| UST | ucak-yil W > 1 | 0 | evet |
| UST | cogaltilmis SDR (kimlik) | 0 | evet |
| UST | model satiri - etkin ay n_all farki | 0 | evet |
| UST | olay tablosu - panel n_all farki | 0 | evet |
| UST | model satiri - etkin ay n_disr farki | 0 | evet |
| UST | olay tablosu - panel n_disr farki | 0 | evet |
| UST | model satiri - etkin ay n_fail farki | 0 | evet |
| UST | olay tablosu - panel n_fail farki | 0 | evet |
| UST | negatif maruziyet | 0 | evet |
| UST | divert > kalkis (ucak-ay) | 0 | evet |
| UST | eslestirme kaynakli ucus sayim farki | 0 | evet |
| UST | ay paneli - model satiri ucus farki | 0 | evet |
| UST | A1 satirlarinda sifir maruziyet (W/D/M) | 0 | evet |
| UST | A1 W/D/M satir ve olay toplami birebir (farkli kombinasyon sayisi) | 1 | evet |
| MERKEZ | H ortak orneginde dislanan etkin ucak-ay (Dar, blok bos) | 5 | - |
| MERKEZ | mukerrer ucak-gun | 0 | evet |
| MERKEZ | ucak-yil W > 1 | 0 | evet |
| MERKEZ | cogaltilmis SDR (kimlik) | 0 | evet |
| MERKEZ | model satiri - etkin ay n_all farki | 0 | evet |
| MERKEZ | olay tablosu - panel n_all farki | 0 | evet |
| MERKEZ | model satiri - etkin ay n_disr farki | 0 | evet |
| MERKEZ | olay tablosu - panel n_disr farki | 0 | evet |
| MERKEZ | model satiri - etkin ay n_fail farki | 0 | evet |
| MERKEZ | olay tablosu - panel n_fail farki | 0 | evet |
| MERKEZ | negatif maruziyet | 0 | evet |
| MERKEZ | divert > kalkis (ucak-ay) | 0 | evet |
| MERKEZ | eslestirme kaynakli ucus sayim farki | 0 | evet |
| MERKEZ | ay paneli - model satiri ucus farki | 0 | evet |
| MERKEZ | A1 satirlarinda sifir maruziyet (W/D/M) | 0 | evet |
| MERKEZ | A1 W/D/M satir ve olay toplami birebir (farkli kombinasyon sayisi) | 1 | evet |

Başarısız test sayısı: 0.

## 11. Başarısız / yakınsamayan modeller (plan 8.3)

Yok: raporlanan tüm modeller ve tüm jackknife tekrarları yakınsadı (sonlu katsayı, pozitif sonlu SE).

## 12. Plandan sapmalar, varsayımlar, sınırlamalar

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
