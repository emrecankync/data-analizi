# Yeni payda: sonuc raporu

Kod: W/yeni/src/y1..y6 (olay tanimlari step1_prepare.py ile ayni; ata_group, disruptive, operational aynen). Tum CSV: W/yeni/results/tables. Senaryolar: ALT (CERT ISSUE ve ilk SDR'den erken), MERKEZ (CERT, uygun AIR WORTH, ilk SDR'nin en erkeni), UST (uretim yilinin 1 Ocak'i / onceki DEREG iptalinden sonrasi). Bitis: DEREG CANCEL-DATE (son gecerli gun olarak alindi, DOGRULANMADI) / MASTER 2026-09-15. Pencere 2020-01-01..2026-09-15 iki uc dahil; w = gun / yilin gun sayisi.

## (a) SDR esleme akisi (mukerrersiz Boeing+Airbus baslangic = 307.607)

| adim | kayit |
|---|---|
| Mukerrersiz Boeing+Airbus baslangic | 307,607 |
|   A_KABUL_TESCIL_SERI_DONEM | 303,983 |
|   C_TESCIL_DUZELTILDI | 1,472 |
|   Q_TESCIL_SERI_CELISKI | 516 |
|   X_GECERSIZ_TARIH_TESCIL | 439 |
|   X_SERI_DOGRULANAMADI | 346 |
|   X_KAPSAM_DISI_TIP | 218 |
|   X_YABANCI_BICIM | 211 |
|   X_HAYALET_TESCIL_SERI | 133 |
|   A_KABUL_SERI_TAMAMLANDI | 90 |
|   A_KABUL_SERI_BICIM | 76 |
|   X_UCAK_DONEM_DISI | 69 |
|   X_HAYALET_TESCIL_SERISIZ | 38 |
|   C_ESKI_TESCIL_DUZELTILDI | 13 |
|   Q_BELIRSIZ_SERI | 3 |
| KABUL (A_) | 304,149 |
| DUZELTILEN (C_) | 1,485 |
| KARANTINA (Q_) | 519 |
| DISLANAN (X_) | 1,454 |
| Toplam (uzlastirma) | 307,607 |

Ayri sayilan FAA kayitlari (pencereyle ortusen, bitisi bilinen):

| senaryo | kayit_pencereyle_ortusen | iptal_sertifikadan_once | iptal_sert_once_dislanan | sertifika_tarihi_yok | sertifika_yok_dislanan | iptal_tarihi_yok | uretim_yili_yok_kayit | dislanan_toplam |
|---|---|---|---|---|---|---|---|---|
| ALT | 9,228 | 0 | 0 | 249 | 220 | 18 | 1,531 | 386 |
| MERKEZ | 9,228 | 0 | 0 | 249 | 188 | 18 | 1,531 | 334 |
| UST | 9,228 | 0 | 0 | 249 | 0 | 18 | 1,531 | 0 |

Panelden dislanan kayit (neden):

| dislan | kayit | senaryo |
|---|---|---|
| baslangic_tarihi_eksik | 386 | ALT |
| iptal_tarihi_yok | 18 | ALT |
| baslangic_tarihi_eksik | 334 | MERKEZ |
| iptal_tarihi_yok | 18 | MERKEZ |
| iptal_tarihi_yok | 18 | UST |

Tescil duzeltilen 1.485 SDR (C_), karantina 519 (Q_). Duzeltme/karantina listesi: results/tables/y_esleme_duzeltme_karantina.csv; donem disi: y_esleme_donem_disi.csv. Her duzeltmede ham tescil (tail_raw), duzeltilmis tescil (tail_final) ve kod saklandi.

## (b) Eski ve yeni ucak / ucak-yili / ham oran

| senaryo | govde | uretici | ucak | ucak_yil | sifir_sdr_ucak | sdr | ariza_100ky | aksatan_100ky | sdr_100ky |
|---|---|---|---|---|---|---|---|---|---|
| ESKI | Dar | Airbus | 2,227 | 10,460.9 | 0 | 73,509 | 323.0 | 52.800 | 702.7 |
| ESKI | Dar | Boeing | 3,395 | 16,572.5 | 0 | 168,775 | 382.2 | 42.600 | 1,018.4 |
| ESKI | Genis | Airbus | 315 | 1,585.8 | 0 | 18,503 | 356.7 | 52.100 | 1,166.8 |
| ESKI | Genis | Boeing | 1,316 | 6,060.2 | 0 | 45,977 | 362.1 | 70.900 | 758.7 |
| ALT | Dar | Airbus | 2,656 | 12,749.2 | 520 | 73,270 | 263.8 | 43.200 | 574.7 |
| ALT | Dar | Boeing | 4,213 | 19,875.2 | 984 | 168,346 | 317.2 | 35.100 | 847.0 |
| ALT | Genis | Airbus | 380 | 1,864.7 | 79 | 18,356 | 300.0 | 43.900 | 984.4 |
| ALT | Genis | Boeing | 1,591 | 7,824.2 | 411 | 45,662 | 277.7 | 53.800 | 583.6 |
| MERKEZ | Dar | Airbus | 2,663 | 13,237.7 | 527 | 73,270 | 254.1 | 41.600 | 553.5 |
| MERKEZ | Dar | Boeing | 4,238 | 20,753.0 | 1,009 | 168,346 | 303.8 | 33.600 | 811.2 |
| MERKEZ | Genis | Airbus | 380 | 1,936.0 | 79 | 18,356 | 289.0 | 42.300 | 948.1 |
| MERKEZ | Genis | Boeing | 1,612 | 8,156.7 | 432 | 45,662 | 266.4 | 51.700 | 559.8 |
| UST | Dar | Airbus | 2,735 | 14,641.8 | 599 | 73,270 | 229.7 | 37.600 | 500.4 |
| UST | Dar | Boeing | 4,440 | 23,787.7 | 1,211 | 168,346 | 265.1 | 29.300 | 707.7 |
| UST | Genis | Airbus | 386 | 2,209.8 | 85 | 18,356 | 253.2 | 37.100 | 830.7 |
| UST | Genis | Boeing | 1,665 | 9,407.9 | 485 | 45,662 | 231.0 | 44.800 | 485.4 |

Toplam:

| senaryo | ucak | ucak_yil | sdr |
|---|---|---|---|
| ESKI | 7,253 | 34,679.4 | 306,764 |
| ALT | 8,840 | 42,313.3 | 305,634 |
| MERKEZ | 8,893 | 44,083.3 | 305,634 |
| UST | 9,226 | 50,047.2 | 305,634 |

UNKNOWN isletmeci (M3'ten cikarilan) ve takvim yasi eksik (M3'ten cikarilan) pay, uretici ve govde bazinda:

| senaryo | body | mfr | ucak_yil | sdr | unknown_ucak_yil | unknown_ucak_yil_pay | unknown_sdr | unknown_sdr_pay | yas_eksik_ucak_yil | yas_eksik_ucak_yil_pay | yas_eksik_sdr_pay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ALT | Dar | Airbus | 12,749.2 | 73,270 | 1,000.8 | 7.800 | 43 | 0.100 | 509.6 | 4.000 | 3.800 |
| ALT | Dar | Boeing | 19,875.2 | 168,346 | 1,654.7 | 8.300 | 57 | 0.000 | 551.7 | 2.800 | 2.300 |
| ALT | Genis | Airbus | 1,864.7 | 18,356 | 122.6 | 6.600 | 1 | 0.000 | 48.100 | 2.600 | 2.000 |
| ALT | Genis | Boeing | 7,824.2 | 45,662 | 953.1 | 12.200 | 165 | 0.400 | 222.6 | 2.800 | 3.800 |
| MERKEZ | Dar | Airbus | 13,237.7 | 73,270 | 1,134.0 | 8.600 | 43 | 0.100 | 513.2 | 3.900 | 3.800 |
| MERKEZ | Dar | Boeing | 20,753.0 | 168,346 | 2,083.9 | 10.000 | 57 | 0.000 | 587.4 | 2.800 | 2.300 |
| MERKEZ | Genis | Airbus | 1,936.0 | 18,356 | 153.7 | 7.900 | 1 | 0.000 | 48.200 | 2.500 | 2.000 |
| MERKEZ | Genis | Boeing | 8,156.7 | 45,662 | 1,130.8 | 13.900 | 165 | 0.400 | 233.8 | 2.900 | 3.800 |
| UST | Dar | Airbus | 14,641.8 | 73,270 | 1,922.5 | 13.100 | 43 | 0.100 | 651.0 | 4.400 | 3.800 |
| UST | Dar | Boeing | 23,787.8 | 168,346 | 4,336.0 | 18.200 | 57 | 0.000 | 773.2 | 3.200 | 2.300 |
| UST | Genis | Airbus | 2,209.8 | 18,356 | 338.5 | 15.300 | 1 | 0.000 | 54.600 | 2.500 | 2.000 |
| UST | Genis | Boeing | 9,407.9 | 45,662 | 2,090.4 | 22.200 | 165 | 0.400 | 254.5 | 2.700 | 3.800 |

Isletmeci kaynagi (ucak-yili):

| senaryo | op_kaynak | ucak_yil |
|---|---|---|
| ALT | bilinmiyor | 3,731.0 |
| ALT | sahip_adi | 629.0 |
| ALT | sdr_yakin_yil | 6,965.0 |
| ALT | sdr_yil | 30,988.0 |
| MERKEZ | bilinmiyor | 4,502.0 |
| MERKEZ | sahip_adi | 710.0 |
| MERKEZ | sdr_yakin_yil | 7,488.0 |
| MERKEZ | sdr_yil | 31,383.0 |
| UST | bilinmiyor | 8,687.0 |
| UST | sahip_adi | 1,007.0 |
| UST | sdr_yakin_yil | 8,670.0 |
| UST | sdr_yil | 31,682.0 |

Isletmeci esleme tablosu: results/tables/isletmeci_esleme.csv (sahip adi -> OperatorDesignator; SDR operatoruyle uyum son sutunlarda).

## (c) M3: eski ve ALT/MERKEZ/UST (IRR Airbus/Boeing, %95 GA, aircraft_id kumeli)

| govde | sonuc | ESKI_M3 | ALT_M3 | ALT_ARA | MERKEZ_M3 | MERKEZ_ARA | UST_M3 | UST_ARA |
|---|---|---|---|---|---|---|---|---|
| Dar | n_disr | 0.982 (0.924-1.043) | 1.012 (0.951-1.077) | 1.000 (0.939-1.064) | 1.018 (0.956-1.083) | 1.001 (0.941-1.066) | 1.018 (0.956-1.083) | 1.002 (0.941-1.066) |
| Dar | n_fail | 0.990 (0.953-1.029) | 0.990 (0.948-1.034) | 0.986 (0.945-1.029) | 0.996 (0.953-1.042) | 0.989 (0.946-1.033) | 0.996 (0.953-1.041) | 0.989 (0.947-1.033) |
| Genis | n_disr | 1.459 (1.286-1.656) | 1.279 (1.124-1.456) | 1.421 (1.235-1.635) | 1.276 (1.120-1.453) | 1.406 (1.222-1.617) | 1.274 (1.117-1.452) | 1.384 (1.202-1.594) |
| Genis | n_fail | 1.668 (1.541-1.805) | 1.413 (1.258-1.587) | 1.656 (1.471-1.863) | 1.413 (1.257-1.588) | 1.637 (1.455-1.842) | 1.420 (1.262-1.597) | 1.625 (1.441-1.833) |

M0 (ham, M3 ornegi) ve ornek etkisi (ARA ornegi, takvim yasi):

| govde | sonuc | ALT_M0_tum | ALT_M0_M3orn | ALT_ARA_orn_takvim | MERKEZ_M0_tum | MERKEZ_M0_M3orn | MERKEZ_ARA_orn_takvim | UST_M0_tum | UST_M0_M3orn | UST_ARA_orn_takvim |
|---|---|---|---|---|---|---|---|---|---|---|
| Dar | n_disr | 1.226 (1.154-1.303) | 1.231 (1.160-1.307) | 1.006 (0.945-1.071) | 1.231 (1.158-1.309) | 1.220 (1.149-1.295) | 1.008 (0.947-1.073) | 1.277 (1.199-1.361) | 1.212 (1.141-1.288) | 1.010 (0.949-1.075) |
| Dar | n_fail | 0.831 (0.793-0.871) | 0.818 (0.782-0.856) | 0.984 (0.942-1.028) | 0.835 (0.796-0.876) | 0.812 (0.775-0.850) | 0.987 (0.944-1.032) | 0.866 (0.823-0.911) | 0.807 (0.771-0.846) | 0.990 (0.947-1.035) |
| Genis | n_disr | 0.818 (0.713-0.939) | 0.798 (0.697-0.915) | 1.312 (1.155-1.489) | 0.818 (0.711-0.940) | 0.794 (0.692-0.909) | 1.299 (1.143-1.475) | 0.825 (0.712-0.955) | 0.787 (0.685-0.903) | 1.274 (1.120-1.449) |
| Genis | n_fail | 1.074 (0.941-1.225) | 1.021 (0.896-1.164) | 1.448 (1.291-1.624) | 1.080 (0.944-1.236) | 1.021 (0.894-1.167) | 1.437 (1.282-1.611) | 1.087 (0.942-1.254) | 1.008 (0.880-1.154) | 1.418 (1.262-1.594) |

Okuma: ESKI -> ARA farki paydadan (ayni saat-yasi, yeni payda), ARA -> M3 farki yastan (takvim yasi) ve ornek degisiminden gelir; 'ARA ornegi, takvim yasi' satiri ornek etkisini ayirir.

## (d) Yolcu, iki ureticiyi isleten, tek isletmeci, 07b

### Yolcu ve iki ureticiyi isleten (M3)

| senaryo | govde | sonuc | model | n_ucak | n_satir | IRR (GA) |
|---|---|---|---|---|---|---|
| ALT | Dar | n_disr | iki ureticiyi isleten (M3) | 3,154 | 18,870 | 1.018 (0.957-1.084) |
| MERKEZ | Dar | n_disr | iki ureticiyi isleten (M3) | 3,159 | 19,100 | 1.022 (0.960-1.088) |
| UST | Dar | n_disr | iki ureticiyi isleten (M3) | 3,185 | 19,214 | 1.021 (0.959-1.086) |
| ALT | Dar | n_disr | yalniz yolcu (M3) | 4,958 | 29,097 | 1.012 (0.951-1.077) |
| MERKEZ | Dar | n_disr | yalniz yolcu (M3) | 4,964 | 29,446 | 1.017 (0.955-1.082) |
| UST | Dar | n_disr | yalniz yolcu (M3) | 5,008 | 29,641 | 1.015 (0.954-1.081) |
| ALT | Dar | n_fail | iki ureticiyi isleten (M3) | 3,154 | 18,870 | 0.994 (0.952-1.039) |
| MERKEZ | Dar | n_fail | iki ureticiyi isleten (M3) | 3,159 | 19,100 | 1.000 (0.956-1.046) |
| UST | Dar | n_fail | iki ureticiyi isleten (M3) | 3,185 | 19,214 | 0.998 (0.954-1.044) |
| ALT | Dar | n_fail | yalniz yolcu (M3) | 4,958 | 29,097 | 0.992 (0.950-1.036) |
| MERKEZ | Dar | n_fail | yalniz yolcu (M3) | 4,964 | 29,446 | 0.998 (0.955-1.044) |
| UST | Dar | n_fail | yalniz yolcu (M3) | 5,008 | 29,641 | 0.996 (0.953-1.041) |
| ALT | Genis | n_disr | iki ureticiyi isleten (M3) | 901 | 5,494 | 1.297 (1.137-1.478) |
| MERKEZ | Genis | n_disr | iki ureticiyi isleten (M3) | 905 | 5,537 | 1.289 (1.130-1.471) |
| UST | Genis | n_disr | iki ureticiyi isleten (M3) | 909 | 5,610 | 1.274 (1.116-1.455) |
| ALT | Genis | n_disr | yalniz yolcu (M3) | 657 | 3,974 | 1.088 (0.876-1.350) |
| MERKEZ | Genis | n_disr | yalniz yolcu (M3) | 657 | 4,002 | 1.100 (0.885-1.367) |
| UST | Genis | n_disr | yalniz yolcu (M3) | 666 | 4,057 | 1.084 (0.871-1.349) |
| ALT | Genis | n_fail | iki ureticiyi isleten (M3) | 901 | 5,494 | 1.349 (1.199-1.518) |
| MERKEZ | Genis | n_fail | iki ureticiyi isleten (M3) | 905 | 5,537 | 1.348 (1.197-1.518) |
| UST | Genis | n_fail | iki ureticiyi isleten (M3) | 909 | 5,610 | 1.341 (1.190-1.510) |
| ALT | Genis | n_fail | yalniz yolcu (M3) | 657 | 3,974 | 1.230 (0.963-1.571) |
| MERKEZ | Genis | n_fail | yalniz yolcu (M3) | 657 | 4,002 | 1.245 (0.974-1.591) |
| UST | Genis | n_fail | yalniz yolcu (M3) | 666 | 4,057 | 1.231 (0.962-1.576) |

### Tek isletmeci (Delta/United/American; ham ve yil+takvim yasi)

| senaryo | govde | sonuc | model | n_ucak | n_satir | IRR (GA) |
|---|---|---|---|---|---|---|
| ALT | Dar | n_disr | AALA ham | 931 | 5,973 | 0.914 (0.820-1.018) |
| MERKEZ | Dar | n_disr | AALA ham | 932 | 5,982 | 0.915 (0.821-1.019) |
| UST | Dar | n_disr | AALA ham | 943 | 6,015 | 0.910 (0.816-1.014) |
| ALT | Dar | n_disr | AALA yil+takvim yasi | 912 | 5,841 | 0.941 (0.847-1.046) |
| MERKEZ | Dar | n_disr | AALA yil+takvim yasi | 913 | 5,850 | 0.943 (0.849-1.048) |
| UST | Dar | n_disr | AALA yil+takvim yasi | 921 | 5,861 | 0.944 (0.850-1.048) |
| ALT | Dar | n_disr | CALA ham | 929 | 5,139 | 0.805 (0.723-0.896) |
| MERKEZ | Dar | n_disr | CALA ham | 932 | 5,231 | 0.799 (0.717-0.889) |
| UST | Dar | n_disr | CALA ham | 943 | 5,286 | 0.794 (0.712-0.887) |
| ALT | Dar | n_disr | CALA yil+takvim yasi | 904 | 5,023 | 0.655 (0.588-0.730) |
| MERKEZ | Dar | n_disr | CALA yil+takvim yasi | 907 | 5,114 | 0.658 (0.591-0.734) |
| UST | Dar | n_disr | CALA yil+takvim yasi | 916 | 5,132 | 0.648 (0.582-0.721) |
| ALT | Dar | n_disr | DALA ham | 921 | 5,581 | 1.426 (1.274-1.597) |
| MERKEZ | Dar | n_disr | DALA ham | 921 | 5,688 | 1.494 (1.334-1.674) |
| UST | Dar | n_disr | DALA ham | 933 | 5,827 | 1.437 (1.280-1.613) |
| ALT | Dar | n_disr | DALA yil+takvim yasi | 865 | 5,293 | 1.748 (1.564-1.955) |
| MERKEZ | Dar | n_disr | DALA yil+takvim yasi | 865 | 5,382 | 1.799 (1.609-2.011) |
| UST | Dar | n_disr | DALA yil+takvim yasi | 874 | 5,427 | 1.794 (1.604-2.008) |
| ALT | Dar | n_fail | AALA ham | 931 | 5,973 | 1.322 (1.256-1.391) |
| MERKEZ | Dar | n_fail | AALA ham | 932 | 5,982 | 1.325 (1.259-1.395) |
| UST | Dar | n_fail | AALA ham | 943 | 6,015 | 1.318 (1.251-1.389) |
| ALT | Dar | n_fail | AALA yil+takvim yasi | 912 | 5,841 | 1.317 (1.252-1.385) |
| MERKEZ | Dar | n_fail | AALA yil+takvim yasi | 913 | 5,850 | 1.323 (1.258-1.392) |
| UST | Dar | n_fail | AALA yil+takvim yasi | 921 | 5,861 | 1.322 (1.257-1.390) |
| ALT | Dar | n_fail | CALA ham | 929 | 5,139 | 0.863 (0.807-0.923) |
| MERKEZ | Dar | n_fail | CALA ham | 932 | 5,231 | 0.857 (0.802-0.915) |
| UST | Dar | n_fail | CALA ham | 943 | 5,286 | 0.848 (0.792-0.909) |
| ALT | Dar | n_fail | CALA yil+takvim yasi | 904 | 5,023 | 0.815 (0.760-0.873) |
| MERKEZ | Dar | n_fail | CALA yil+takvim yasi | 907 | 5,114 | 0.819 (0.765-0.877) |
| UST | Dar | n_fail | CALA yil+takvim yasi | 916 | 5,132 | 0.801 (0.748-0.858) |
| ALT | Dar | n_fail | DALA ham | 921 | 5,581 | 0.807 (0.733-0.889) |
| MERKEZ | Dar | n_fail | DALA ham | 921 | 5,688 | 0.849 (0.769-0.937) |
| UST | Dar | n_fail | DALA ham | 933 | 5,827 | 0.820 (0.740-0.909) |
| ALT | Dar | n_fail | DALA yil+takvim yasi | 865 | 5,293 | 1.062 (0.986-1.144) |
| MERKEZ | Dar | n_fail | DALA yil+takvim yasi | 865 | 5,382 | 1.104 (1.023-1.192) |
| UST | Dar | n_fail | DALA yil+takvim yasi | 874 | 5,427 | 1.098 (1.017-1.185) |
| ALT | Genis | n_disr | DALA ham | 214 | 1,248 | 0.953 (0.783-1.159) |
| MERKEZ | Genis | n_disr | DALA ham | 214 | 1,258 | 0.967 (0.792-1.179) |
| UST | Genis | n_disr | DALA ham | 216 | 1,277 | 0.892 (0.726-1.095) |
| ALT | Genis | n_disr | DALA yil+takvim yasi | 208 | 1,211 | 1.860 (1.319-2.624) |
| MERKEZ | Genis | n_disr | DALA yil+takvim yasi | 208 | 1,221 | 1.898 (1.342-2.684) |
| UST | Genis | n_disr | DALA yil+takvim yasi | 210 | 1,235 | 1.869 (1.319-2.649) |
| ALT | Genis | n_fail | DALA ham | 214 | 1,248 | 1.336 (1.160-1.538) |
| MERKEZ | Genis | n_fail | DALA ham | 214 | 1,258 | 1.352 (1.170-1.563) |
| UST | Genis | n_fail | DALA ham | 216 | 1,277 | 1.261 (1.081-1.471) |
| ALT | Genis | n_fail | DALA yil+takvim yasi | 208 | 1,211 | 2.753 (2.131-3.555) |
| MERKEZ | Genis | n_fail | DALA yil+takvim yasi | 208 | 1,221 | 2.830 (2.175-3.681) |
| UST | Genis | n_fail | DALA yil+takvim yasi | 210 | 1,235 | 2.785 (2.119-3.659) |

### 07b kati eslestirme (NG/ceo ve MAX/neo; her nesilde >=30 ucak-yili olan isletmeciler)

| senaryo | govde | sonuc | model | n_ucak | n_satir | IRR (GA) |
|---|---|---|---|---|---|---|
| ALT | Dar | n_disr | MAX/neo kati (3 isletmeci) | 628 | 2,420 | 0.804 (0.645-1.003) |
| MERKEZ | Dar | n_disr | MAX/neo kati (3 isletmeci) | 632 | 2,453 | 0.803 (0.644-1.002) |
| UST | Dar | n_disr | MAX/neo kati (3 isletmeci) | 649 | 2,480 | 0.773 (0.621-0.964) |
| ALT | Dar | n_disr | NG/ceo kati (4 isletmeci) | 1,874 | 12,719 | 0.938 (0.873-1.008) |
| MERKEZ | Dar | n_disr | NG/ceo kati (4 isletmeci) | 1,874 | 12,822 | 0.935 (0.870-1.004) |
| UST | Dar | n_disr | NG/ceo kati (4 isletmeci) | 1,874 | 12,864 | 0.933 (0.869-1.003) |
| ALT | Dar | n_fail | MAX/neo kati (3 isletmeci) | 628 | 2,420 | 1.120 (0.995-1.261) |
| MERKEZ | Dar | n_fail | MAX/neo kati (3 isletmeci) | 632 | 2,453 | 1.110 (0.986-1.251) |
| UST | Dar | n_fail | MAX/neo kati (3 isletmeci) | 649 | 2,480 | 1.067 (0.953-1.196) |
| ALT | Dar | n_fail | NG/ceo kati (4 isletmeci) | 1,874 | 12,719 | 1.040 (0.991-1.092) |
| MERKEZ | Dar | n_fail | NG/ceo kati (4 isletmeci) | 1,874 | 12,822 | 1.035 (0.986-1.088) |
| UST | Dar | n_fail | NG/ceo kati (4 isletmeci) | 1,874 | 12,864 | 1.033 (0.983-1.085) |

Eski 07b (karsilastirma icin):

| boeing | sonuc | isletmeciler | IRR_Airbus_vs_Boeing | ga_alt | ga_ust |
|---|---|---|---|---|---|
| B737 NG | Sistem+motor arızası (yapı hariç) | AALA,ASAA,CALA,DALA | 1.088 | 1.045 | 1.133 |
| B737 NG | Aksatan olay (tedbir uygulanan) | AALA,ASAA,CALA,DALA | 0.941 | 0.877 | 1.009 |
| B737 MAX | Sistem+motor arızası (yapı hariç) | AALA,ASAA,CALA | 0.910 | 0.793 | 1.044 |
| B737 MAX | Aksatan olay (tedbir uygulanan) | AALA,ASAA,CALA | 0.663 | 0.517 | 0.851 |

## (e) Leave-one-operator-out (M3; her seferinde bir isletmeci cikarilir)

| senaryo | govde | sonuc | n_cikarma | basarisiz | IRR_min | IRR_max | GA_alt_min | GA_ust_max | hepsi_GA_1i_icerir | hepsi_GA_alt_gt1 |
|---|---|---|---|---|---|---|---|---|---|---|
| ALT | Dar | n_disr | 27 | 0 | 0.840 (-DALA) | 1.130 (-CALA) | 0.779 | 1.219 | 0 | 0 |
| ALT | Dar | n_fail | 27 | 1 | 0.803 (-AALA) | 1.069 (-ASAA) | 0.754 | 1.112 | 0 | 0 |
| ALT | Genis | n_disr | 23 | 0 | 1.073 (-FDEA) | 1.464 (-AALA) | 0.910 | 1.662 | 0 | 0 |
| ALT | Genis | n_fail | 23 | 0 | 1.023 (-DALA) | 1.668 (-AALA) | 0.857 | 1.828 | 0 | 0 |
| MERKEZ | Dar | n_disr | 27 | 0 | 0.835 (-DALA) | 1.140 (-CALA) | 0.775 | 1.230 | 0 | 0 |
| MERKEZ | Dar | n_fail | 27 | 0 | 0.811 (-AALA) | 1.084 (-ASAA) | 0.760 | 1.128 | 0 | 0 |
| MERKEZ | Genis | n_disr | 23 | 0 | 1.076 (-DALA) | 1.461 (-AALA) | 0.890 | 1.660 | 0 | 0 |
| MERKEZ | Genis | n_fail | 23 | 0 | 1.010 (-DALA) | 1.663 (-AALA) | 0.847 | 1.825 | 0 | 0 |
| UST | Dar | n_disr | 28 | 0 | 0.835 (-DALA) | 1.145 (-CALA) | 0.775 | 1.235 | 0 | 0 |
| UST | Dar | n_fail | 28 | 0 | 0.812 (-AALA) | 1.083 (-ASAA) | 0.761 | 1.127 | 0 | 0 |
| UST | Genis | n_disr | 24 | 0 | 1.072 (-DALA) | 1.456 (-AALA) | 0.886 | 1.657 | 0 | 0 |
| UST | Genis | n_fail | 24 | 0 | 1.017 (-DALA) | 1.664 (-AALA) | 0.852 | 1.833 | 0 | 0 |

Yalniz yolcu alt orneginde LOOO (karar F4 icin):

| senaryo | govde | sonuc | n_cikarma | basarisiz | IRR_min | IRR_max | GA_alt_min | GA_ust_max |
|---|---|---|---|---|---|---|---|---|
| ALT | Dar | n_disr | 11 | 0 | 0.838 | 1.129 | 0.778 | 1.219 |
| ALT | Dar | n_fail | 11 | 0 | 0.804 | 1.072 | 0.754 | 1.121 |
| ALT | Genis | n_disr | 5 | 0 | 0.327 | 1.621 | 0.176 | 2.019 |
| ALT | Genis | n_fail | 5 | 0 | 0.106 | 2.022 | 0.066 | 2.387 |
| MERKEZ | Dar | n_disr | 11 | 0 | 0.834 | 1.139 | 0.774 | 1.229 |
| MERKEZ | Dar | n_fail | 11 | 0 | 0.812 | 1.087 | 0.761 | 1.131 |
| MERKEZ | Genis | n_disr | 5 | 0 | 0.334 | 1.644 | 0.181 | 2.050 |
| MERKEZ | Genis | n_fail | 5 | 0 | 0.108 | 2.041 | 0.067 | 2.414 |
| UST | Dar | n_disr | 11 | 0 | 0.831 | 1.142 | 0.771 | 1.232 |
| UST | Dar | n_fail | 11 | 0 | 0.811 | 1.084 | 0.760 | 1.127 |
| UST | Genis | n_disr | 5 | 0 | 0.344 | 1.612 | 0.189 | 2.018 |
| UST | Genis | n_fail | 5 | 0 | 0.111 | 2.007 | 0.069 | 2.388 |

## (f) Karar tablosu (esikler sartname 8'deki gibi, degistirilmeden; 'iki senaryoda da' = uc senaryoda da)

Kural (sonuc gorulmeden kodlandi): AYAKTA = kosul ALT, MERKEZ ve UST'te saglanir ve LOOO'da (tum isletmeci cikarmalari) IRR ayni esik bandinda kalir (F3 icin tum LOOO IRR>1 ve GA alt>1). DEGISTI = uc senaryoda da kosul saglanmaz ve sapma yonu ayni (bant disi ust/alt; banttaysa GA kosulu). Aksi halde ya da model tahmin edilemediyse BELIRSIZ.

- **F1 Dar govde aksatan olay (M3)** (IRR 0.97-1.03; GA 1'i icerir): **BELIRSIZ**
  - ALT: 1.012 (0.951-1.077) -> SAGLANDI; LOOO IRR 0.840 (-DALA) .. 1.130 (-CALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI) | MERKEZ: 1.018 (0.956-1.083) -> SAGLANDI; LOOO IRR 0.835 (-DALA) .. 1.140 (-CALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI) | UST: 1.018 (0.956-1.083) -> SAGLANDI; LOOO IRR 0.835 (-DALA) .. 1.145 (-CALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI)
- **F2 Dar govde sistem+motor (M3)** (IRR 0.98-1.09; GA 1'i icerir): **BELIRSIZ**
  - ALT: 0.990 (0.948-1.034) -> SAGLANDI; LOOO IRR 0.803 (-AALA) .. 1.069 (-ASAA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI) | MERKEZ: 0.996 (0.953-1.042) -> SAGLANDI; LOOO IRR 0.811 (-AALA) .. 1.084 (-ASAA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI) | UST: 0.996 (0.953-1.041) -> SAGLANDI; LOOO IRR 0.812 (-AALA) .. 1.083 (-ASAA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI)
- **F3 Genis govde sistem+motor (M3)** (IRR 1.54-1.81; GA alt sinir > 1): **DEGISTI**
  - ALT: 1.413 (1.258-1.587) -> SAGLANMADI; LOOO IRR 1.023 (-DALA) .. 1.668 (-AALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'in ustunde]: KORUNMADI) | MERKEZ: 1.413 (1.257-1.588) -> SAGLANMADI; LOOO IRR 1.010 (-DALA) .. 1.663 (-AALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'in ustunde]: KORUNMADI) | UST: 1.420 (1.262-1.597) -> SAGLANMADI; LOOO IRR 1.017 (-DALA) .. 1.664 (-AALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'in ustunde]: KORUNMADI)
- **F4 Genis govde yolcu aksatan olay (M3 yolcu)** (IRR 0.92-1.32; GA 1'i icerir): **BELIRSIZ**
  - ALT: 1.088 (0.876-1.350) -> SAGLANDI; LOOO IRR 0.327 (-DALA) .. 1.621 (-AALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI) | MERKEZ: 1.100 (0.885-1.367) -> SAGLANDI; LOOO IRR 0.334 (-DALA) .. 1.644 (-AALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI) | UST: 1.084 (0.871-1.349) -> SAGLANDI; LOOO IRR 0.344 (-DALA) .. 1.612 (-AALA) (bant icinde kalma: KORUNMADI; yalniz-yon okumasi [tum GA'lar 1'i iceriyor]: KORUNMADI)

## (g) Kabul testleri

Test 2 ayrinti (ham = model kodundan 767/787 ayrilan kayitlarin farkli tescilleri, bos tescil haric):

| aile | ham_tescil | beklenen | bicim_sorunlu | beklenen_supheli | FAA_gen_listesinde_yok | hic_kabul_edilmeyen | eski_sdr_ba_tescil | ham_ama_eskide_yok | eski_ama_hamda_yok |
|---|---|---|---|---|---|---|---|---|---|
| B767 | 646 | 647 | 2 | 36 | 72 | 8 | 642 | 4 | 0 |
| B787 | 223 | 223 | 27 | 27 | 39 | 32 | 218 | 5 | 0 |
- B767 ham ama eski analizde yok: 302KH (69 kayit; tarih/tescil gecerli=True; modeller ['737300', '737330', '767323']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B767 ham ama eski analizde yok: 303KH (102 kayit; tarih/tescil gecerli=True; modeller ['737300', '737319', '737330']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B767 ham ama eski analizde yok: 33266 (27 kayit; tarih/tescil gecerli=True; modeller ['737', '737824', '767424ER']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B767 ham ama eski analizde yok: 360WA (77 kayit; tarih/tescil gecerli=True; modeller ['737300', '737301', '737330']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B787 ham ama eski analizde yok: 105JS (10 kayit; tarih/tescil gecerli=True; modeller ['7378', '7878']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B787 ham ama eski analizde yok: 303RE (24 kayit; tarih/tescil gecerli=True; modeller ['737', '737*', '7378']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B787 ham ama eski analizde yok: 310RF (32 kayit; tarih/tescil gecerli=True; modeller ['737', '737*', '7378']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B787 ham ama eski analizde yok: 8764Q (8 kayit; tarih/tescil gecerli=True; modeller ['7378', '7878']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)
- B787 ham ama eski analizde yok: 9VSFK (2 kayit; tarih/tescil gecerli=True; modeller ['747412F', '7879']; tescilin SDR kayitlari karisik modelli; eski kod tescil basina baskin modeli (baska aile) atayip bu tescili o aileye yazdi)

Not: 767 icin bicim kuraliyla bulunan sorunlu tescil sayisi 36 degil; 36'nin tanimi sartnamede verilmemis (DOGRULANMADI), bu yuzden test KALDI olarak birakildi.


Test 9 ayrinti: {'eski_n_fail_olay': 124008, 'makale_tanimi_n_fail': 123911, 'eski_olup_makalede_degil': 97, 'makalede_olup_eskide_degil': 0, 'Sistemler_etiketli_ATA_21_49_disi': 96, 'Motor_etiketli_ATA61': 1, 'ATA47_48_Sistemler': 0}
Eski n_fail icinde ama makale tanimi (ATA 21-49 ve 71-80) disindaki en sik ATA kodlari: {11: 74, 83: 16, 14: 3, 63: 2, 61: 1, 12: 1}

BASARISIZ modeller:

| senaryo | grup | govde | sonuc | model | disarida | yontem |
|---|---|---|---|---|---|---|
| ALT |  | Dar | n_fail |  | DALA | nm: yakinsama=False, se=0.02564799887135883 |


| test | ad | sonuc | ayrinti |
|---|---|---|---|
| 1 | Eski kodla 306.764 SDR, 7.253 ucak, 34.679 ucak-yili | GECTI | SDR 306,764; ucak (uretici,tescil) 7,253; ucak-yili 34,679.4 (W/base, kod degistirilmeden) |
| 2 | Ham 767/787: 647/36 ve 223/27; makaledeki 642/218 farki | KALDI | ham tescil sayilari ve bicim sorunlari asagidaki tabloda; 787 sayilari tutuyor, 767 tutmuyor |
| 3 | Kabul+duzeltilen+dislanan toplami = mukerrersiz baslangic | GECTI | A 304,149 + C 1,485 + Q 519 + X 1,454 = 307,607 (baslangic 307.607) |
| 4 | Her kabul edilen SDR tam bir ucak ve gecerli doneme bagli | GECTI | 305,634 SDR; aircraft_id/rid dolu ve tekil kontrol no: True; tarih donem icinde ve kayit ayni ucaga ait: True |
| 5 | Ayni aircraft_id ve gun icin mukerrer exposure sifir | GECTI | bagimsiz gun-bitmap toplami vs panel gunleri: ALT 15,456,168 / 15,456,168; MERKEZ 16,103,138 / 16,103,138; UST 18,282,060 / 18,282,060 |
| 6 | Tam yil w=1, tam 2026 w=258/365 | GECTI | ALT: max w 2020-2025 = 1-1, 2026 = 0.706849 (258/365 = 0.706849); MERKEZ: max w 2020-2025 = 1-1, 2026 = 0.706849 (258/365 = 0.706849); UST: max w 2020-2025 = 1-1, 2026 = 0.706849 (258/365 = 0.706849) |
| 7 | SDR tablosu bosaltilinca panel ucak-yili degismemeli | KALDI | ALT: SDR bos 38,258.6 vs SDR'li 42,313.3 ucak-yili (FARKLI); MERKEZ: SDR bos 43,798.7 vs SDR'li 44,083.3 ucak-yili (FARKLI); UST: SDR bos 50,047.2 vs SDR'li 50,047.2 ucak-yili (ayni) | ALT ve MERKEZ baslangici ilk SDR tarihini kullandigi icin (karar 3, sartnamenin 7. maddesiyle celisir) fark BEKLENEN; UST degismez |
| 8 | Her ureticide ALT exposure <= UST | GECTI | Boeing: ALT 27,699.4 <= MERKEZ 28,909.6 <= UST 33,195.6; Airbus: ALT 14,613.9 <= MERKEZ 15,173.7 <= UST 16,851.6 |
| 9 | ata_group ile makaledeki ATA 21-49 ve 71-80 tanimi uyusmazligini raporla | GECTI | raporlandi: eski n_fail 124,008 vs makale tanimi 123,911; uyusmayan 97 (eski fazla) / 0 (eski eksik). Olay tanimi degistirilmedi (karar 1). UYUSMAZLIK VAR |
| 10 | Yakinsamayan/gecersiz GA veren model BASARISIZ isaretlenir | GECTI | toplam 544 model; BASARISIZ isaretli 1; TAMAM ama gecersiz GA 0 |
