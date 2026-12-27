# T-100, tekilleştirme ve plansız iniş kodu: ham çıktılar (27 Aralık 2026)

```
                         T_top       T_ic         OT  dis_hat_pay  OT_T100ic  OT_T100top
op   gen                                                                                
AALA A320ceo ailesi  3307900.0  2985963.0  2871408.0        9.732      0.962       0.868
     A320neo ailesi   413516.0   381362.0   381311.0        7.776      1.000       0.922
     B737 MAX         394595.0   244436.0   239424.0       38.054      0.979       0.607
     B737 NG         2336679.0  1922369.0  1882611.0       17.731      0.979       0.806
     B757               6376.0     5292.0     4616.0       17.001      0.872       0.724
ASAA A320ceo ailesi    80234.0    70745.0    62773.0       11.827      0.887       0.782
     A320neo ailesi    38564.0    36207.0     4871.0        6.112      0.135       0.126
     B717              32504.0    32504.0    17861.0        0.000      0.550       0.550
     B737 MAX         327047.0   303414.0   283459.0        7.226      0.934       0.867
     B737 NG         1164585.0  1100117.0  1040150.0        5.536      0.945       0.893
CALA A320ceo ailesi  1182470.0  1048788.0  1034200.0       11.305      0.986       0.875
     A320neo ailesi   103798.0   103019.0   102172.0        0.750      0.992       0.984
     B737 MAX         916699.0   766101.0   728150.0       16.428      0.950       0.794
     B737 NG         2229640.0  1862282.0  1847825.0       16.476      0.992       0.829
     B757             243579.0   213336.0   211515.0       12.416      0.991       0.868
DALA A220             469563.0   467669.0   396482.0        0.403      0.848       0.844
     A320ceo ailesi  2034871.0  1947148.0  1921685.0        4.311      0.987       0.944
     A320neo ailesi   240169.0   219718.0   211579.0        8.515      0.963       0.881
     B717             797560.0   793741.0   770870.0        0.479      0.971       0.967
     B737 NG         1832871.0  1608789.0  1451458.0       12.226      0.902       0.792
     B757             748947.0   671180.0   635748.0       10.384      0.947       0.849
F3LA A320ceo ailesi   263521.0   242113.0   239579.0        8.124      0.990       0.909
     A320neo ailesi   896565.0   847491.0   832946.0        5.474      0.983       0.929
GTIA A320ceo ailesi   928043.0   830012.0   804054.0       10.563      0.969       0.866
     A320neo ailesi   536297.0   467933.0   465238.0       12.747      0.994       0.868
HALA A320neo ailesi    66610.0    66336.0    66205.0        0.411      0.998       0.994
     B717             277874.0   277874.0   277806.0        0.000      1.000       1.000
SWAA B737 MAX        1749112.0  1709693.0  1677584.0        2.254      0.981       0.959
     B737 NG         6819451.0  6674947.0  6535079.0        2.119      0.979       0.958
WX0A A320ceo ailesi   735311.0   733537.0   527596.0        0.241      0.719       0.718
     B737 MAX          30027.0    30025.0    30009.0        0.007      0.999       0.999
YENA A220             188310.0   175204.0   170819.0        6.960      0.975       0.907
     A320ceo ailesi  1327453.0   969305.0   955094.0       26.980      0.985       0.719
     A320neo ailesi   120758.0    47713.0    45029.0       60.489      0.944       0.373
satir 27566 eslesen 27566 disarida Empty DataFrame
Columns: [size, sum]
Index: []
agirlikli f1                  D            D1          D2
mfr                                         
Airbus  11093041.0  1.235055e+07  12904815.0
Boeing  17634165.0  1.927046e+07  19907546.0
tekillestirme (kayit/ucak-gun)       n_disr  g_disr  n_fail  g_fail
op                                  
AALA    3861    2552   23022   16963
ASAA     464     454   10684    9411
CALA    2902    2836    8838    7985
DALA    1876    1858   12302   11373
F3LA     136     127     568     472
GTIA     398     395    3237    3097
HALA     178     171     734     705
SWAA     562     467   21447   17456
WX0A      56      54    1337    1250
YENA     702     667    3913    3329
g_disr D HAVUZ 0.900 (0.845-0.957) n=27566 olay=9581 | JK G=10 0.486-1.667 cikarma 0.730-1.059 | Delta 1.551 (1.339-1.797); United 0.668 (0.595-0.750); American 0.779 (0.709-0.855) {'TAMAM'}
g_disr D1 HAVUZ 0.975 (0.916-1.036) n=27566 olay=9581 | JK G=10 0.535-1.774 cikarma 0.799-1.161 | Delta 1.688 (1.457-1.956); United 0.706 (0.629-0.793); American 0.854 (0.777-0.939) {'TAMAM'}
g_disr D2 HAVUZ 0.979 (0.920-1.041) n=27566 olay=9581 | JK G=10 0.522-1.835 cikarma 0.791-1.167 | Delta 1.865 (1.610-2.160); United 0.702 (0.625-0.788); American 0.839 (0.763-0.922) {'TAMAM'}
g_fail D HAVUZ 0.840 (0.803-0.879) n=27566 olay=72041 | JK G=10 0.575-1.230 cikarma 0.739-0.925 | Delta 0.982 (0.907-1.062); United 0.803 (0.741-0.870); American 1.027 (0.977-1.081) {'TAMAM'}
g_fail D1 HAVUZ 0.924 (0.884-0.966) n=27566 olay=72041 | JK G=10 0.591-1.447 cikarma 0.788-1.028 | Delta 1.070 (0.988-1.157); United 0.845 (0.780-0.915); American 1.127 (1.072-1.185) {'TAMAM'}
g_fail D2 HAVUZ 0.927 (0.887-0.970) n=27566 olay=72041 | JK G=10 0.614-1.400 cikarma 0.800-1.014 | Delta 1.173 (1.084-1.269); United 0.840 (0.775-0.910); American 1.107 (1.052-1.164) {'TAMAM'}
n_disr D HAVUZ 0.866 (0.809-0.928) n=27566 olay=11135 | JK G=10 0.464-1.618 cikarma 0.700-0.998 | Delta 1.572 (1.356-1.823); United 0.656 (0.583-0.739); American 0.743 (0.662-0.835) {'TAMAM'}
n_disr D1 HAVUZ 0.947 (0.885-1.014) n=27566 olay=11135 | JK G=10 0.527-1.705 cikarma 0.773-1.096 | Delta 1.711 (1.476-1.983); United 0.694 (0.616-0.782); American 0.816 (0.726-0.916) {'TAMAM'}
n_disr D2 HAVUZ 0.950 (0.888-1.017) n=27566 olay=11135 | JK G=10 0.511-1.766 cikarma 0.766-1.100 | Delta 1.891 (1.631-2.191); United 0.690 (0.612-0.777); American 0.801 (0.713-0.899) {'TAMAM'}
n_fail D HAVUZ 0.857 (0.817-0.898) n=27566 olay=86082 | JK G=10 0.582-1.261 cikarma 0.745-0.921 | Delta 1.054 (0.968-1.148); United 0.730 (0.666-0.799); American 1.072 (1.015-1.132) {'TAMAM'}
n_fail D1 HAVUZ 0.946 (0.903-0.991) n=27566 olay=86082 | JK G=10 0.597-1.499 cikarma 0.796-1.027 | Delta 1.149 (1.055-1.251); United 0.769 (0.703-0.842); American 1.176 (1.113-1.242) {'TAMAM'}
n_fail D2 HAVUZ 0.949 (0.906-0.995) n=27566 olay=86082 | JK G=10 0.619-1.457 cikarma 0.809-1.027 | Delta 1.257 (1.154-1.369); United 0.765 (0.698-0.837); American 1.155 (1.093-1.219) {'TAMAM'}
WALD n_disr D 108.9 2 2.2948940476917446e-24 9977
WALD n_disr D1 112.8 2 3.1606266603138233e-25 9977
WALD n_disr D2 137.9 2 1.157144165480856e-30 9977
WALD n_fail D 91.2 2 1.547277594485325e-20 9977
WALD n_fail D1 105.8 2 1.0795697250120249e-23 9977
WALD n_fail D2 117.9 2 2.462508837140177e-26 9977
WALD g_disr D 109.1 2 2.0073372577973726e-24 9977
WALD g_disr D1 113.3 2 2.5301433750076424e-25 9977
WALD g_disr D2 138.9 2 6.7463421397940965e-31 9977
== 737 NG kod A
        olay  metin_uyum  bts_ayni_gun  bts_1gun  plasebo_30gun  bts_uyumlu  bts_uyumsuz  n_uyumsuz
TUM   2535.0        49.6          39.3      48.3            1.0        48.2         30.5     1277.0
AALA   834.0        90.3          56.0      58.4            1.3        57.5         42.0       81.0
ASAA   149.0        84.6          71.1      79.2            0.3        74.6         52.2       23.0
CALA  1022.0        10.5          30.8      41.2            0.8        39.3         29.8      915.0
DALA   268.0        83.6           7.8      25.4            1.7         8.5          4.5       44.0
SWAA   260.0        18.1          33.5      50.4            0.6        38.3         32.4      213.0
== dar govde kod A
        olay  metin_uyum  bts_ayni_gun  bts_1gun  plasebo_30gun  bts_uyumlu  bts_uyumsuz  n_uyumsuz
TUM   6020.0        53.9          41.6      51.8            1.0        49.2         32.8     2775.0
AALA  2003.0        91.7          61.4      64.1            1.1        63.0         43.4      166.0
ASAA   172.0        82.0          68.6      77.3            0.3        73.0         48.4       31.0
CALA  1716.0         9.6          33.7      43.9            0.8        42.7         32.7     1552.0
DALA   794.0        67.9          14.6      34.5            1.3        11.7         20.8      255.0
F3LA    76.0        26.3          30.3      31.6            1.3        40.0         26.8       56.0
GTIA   351.0        10.0          43.3      60.7            0.9        37.1         44.0      316.0
HALA    48.0        70.8          39.6      62.5            1.0        38.2         42.9       14.0
SWAA   294.0        18.4          32.7      50.7            0.7        38.9         31.2      240.0
WX0A    50.0         8.0          34.0      46.0            0.0         0.0         37.0       46.0
YENA   508.0        81.3          31.3      46.9            1.3        36.1         10.5       95.0
== 737 NG tedbirsiz kayit
         olay  metin_uyum  bts_ayni_gun  bts_1gun  plasebo_30gun  bts_uyumlu  bts_uyumsuz  n_uyumsuz
TUM   55068.0         0.9           0.7       1.9            0.9         6.2          0.7    54588.0
AALA   9661.0         1.1           0.8       2.2            1.0         7.6          0.7     9556.0
ASAA   8761.0         1.8           1.0       2.3            0.7         1.9          0.9     8599.0
CALA   4396.0         0.8           0.8       2.2            0.8         8.3          0.7     4360.0
DALA   4274.0         1.5           0.5       1.3            0.7         6.1          0.4     4208.0
SWAA  27972.0         0.4           0.7       1.7            0.9        10.9          0.6    27862.0
== 737 NG diger tedbir
        olay  metin_uyum  bts_ayni_gun  bts_1gun  plasebo_30gun  bts_uyumlu  bts_uyumsuz  n_uyumsuz
TUM   1117.0        10.7           2.8       4.4            0.8         9.2          2.0      997.0
AALA   212.0        23.6           3.8       6.1            1.4         8.0          2.5      162.0
ASAA   236.0         5.9           2.1       3.0            0.8        21.4          0.9      222.0
CALA   418.0         4.5           1.9       3.8            0.4         5.3          1.8      399.0
DALA    99.0        21.2           3.0       3.0            0.5         4.8          2.6       78.0
SWAA   152.0        10.5           4.6       6.6            1.0        12.5          3.7      136.0
ters yon
                     yon  sdrA_pct  geri_n  sdrA_geri_pct
Reporting_Airline                                        
AA                  6425      7.30     560          46.61
AS                  3178      3.34     329          20.06
DL                  3318      0.63     331           2.11
UA                  5231      6.04     523          34.80
WN                 14042      0.62    1025           0.29
          kayit  ucak_gun
operator                 
AALA       1358       835
ASAA        152       151
CALA       1052      1027
DALA        268       268
SCNA         74        65
SWAA        327       260
AALA 834 gecikme% (SDR tarihi - ucus) {-3: np.float64(1.2), -2: np.float64(0.6), -1: np.float64(1.0), 0: np.float64(56.0), 1: np.float64(3.1), 2: np.float64(1.0), 3: np.float64(0.8), 4: np.float64(1.0), 5: np.float64(1.6), 6: np.float64(1.8), 7: np.float64(1.6)} -1..+7 61.5 plasebo 10.3
CALA 1022 gecikme% (SDR tarihi - ucus) {-3: np.float64(1.0), -2: np.float64(0.9), -1: np.float64(0.8), 0: np.float64(30.8), 1: np.float64(10.3), 2: np.float64(9.6), 3: np.float64(8.3), 4: np.float64(5.1), 5: np.float64(2.2), 6: np.float64(2.1), 7: np.float64(1.0)} -1..+7 64.8 plasebo 6.2
DALA 268 gecikme% (SDR tarihi - ucus) {-3: np.float64(0.7), -2: np.float64(1.9), -1: np.float64(0.7), 0: np.float64(7.8), 1: np.float64(17.2), 2: np.float64(5.2), 3: np.float64(1.1), 4: np.float64(0.4), 5: np.float64(0.0), 6: np.float64(1.1), 7: np.float64(1.1)} -1..+7 32.5 plasebo 5.2
ASAA 149 gecikme% (SDR tarihi - ucus) {-3: np.float64(2.0), -2: np.float64(0.7), -1: np.float64(0.7), 0: np.float64(71.1), 1: np.float64(8.1), 2: np.float64(0.0), 3: np.float64(0.7), 4: np.float64(1.3), 5: np.float64(2.7), 6: np.float64(1.3), 7: np.float64(3.4)} -1..+7 81.9 plasebo 4.0
SWAA 260 gecikme% (SDR tarihi - ucus) {-3: np.float64(0.4), -2: np.float64(0.4), -1: np.float64(0.4), 0: np.float64(33.5), 1: np.float64(17.3), 2: np.float64(0.0), 3: np.float64(1.5), 4: np.float64(0.8), 5: np.float64(1.5), 6: np.float64(1.5), 7: np.float64(1.5)} -1..+7 52.7 plasebo 7.3
TUM -1..+7 60.0 plasebo 7.4
                      n  kodA  kodA_pl  aksatan  aksatan_pl  herhangi  herhangi_pl
Reporting_Airline                                                                 
AA                  560  48.8      0.5     49.3         0.7      55.2         11.8
AS                  329  22.5      0.6     22.5         0.9      28.9         16.1
DL                  331   3.9      1.8      4.2         1.8      10.3          5.7
UA                  523  67.1      1.7     68.3         2.3      72.1          5.9
WN                 1025   0.6      0.0      0.6         0.0      10.6         11.7
```

## Geri dönüş analizi
```
                           n      A   Apl    aks  geri_10bin
carrier gen                                                 
AA      A320ceo ailesi   902  41.57  1.33  41.80        3.03
        B737 NG          560  48.75  0.54  49.29        2.92
AS      B737 NG          329  22.49  0.61  22.49        3.12
B6      A320ceo ailesi   270  41.85  1.85  43.33        2.81
DL      A320ceo ailesi   339   9.44  0.29  10.32        1.75
        B737 NG          331   3.93  1.81   4.23        2.07
F9      A320ceo ailesi    60   3.33  0.00   3.33        2.50
G4      A320ceo ailesi   182   6.59  0.55   8.24        2.51
NK      A320ceo ailesi   182  57.14  1.10  58.24        2.20
UA      A320ceo ailesi   298  57.72  1.34  59.40        2.85
        B737 NG          523  67.11  1.72  68.26        2.82
WN      B737 NG         1025   0.59  0.00   0.59        1.55
     c               oc     n  olay    IRR     lo     hi      p               durum                                                                                                                                                                                                               yontem
0   DL           n_disr  2861   964  1.572  1.356  1.823  0.000               TAMAM                                                                                                                                                                                                                 bfgs
1   DL           n_geri  2861   563    NaN    NaN    NaN    NaN  DEGERLENDIRILEMEDI  bfgs: yakinsama=True, alpha=2.79e-05, skor=3.0e-03; bfgs+start: yakinsama=True, alpha=5.80e-07, skor=inf; newton+start: yakinsama=True, alpha=nan, skor=inf; nm+start: yakinsama=True, alpha=1.29e-06, skor=3.0e-03
2   DL          n_geriA  2861    43  1.758  0.943  3.278  0.076               TAMAM                                                                                                                                                                                                           bfgs+start
3   DL   n_geri_poisson  2861   563  0.895  0.754  1.064  0.210               TAMAM                                                                                                                                                                                                              poisson
4   DL  n_geriA_poisson  2861    43  1.755  0.914  3.370  0.091               TAMAM                                                                                                                                                                                                              poisson
5   UA           n_disr  2383  1598  0.656  0.583  0.739  0.000               TAMAM                                                                                                                                                                                                           bfgs+start
6   UA           n_geri  2383   628  0.857  0.732  1.004  0.056               TAMAM                                                                                                                                                                                                                 bfgs
7   UA          n_geriA  2383   394  0.739  0.603  0.905  0.003               TAMAM                                                                                                                                                                                                                 bfgs
8   UA   n_geri_poisson  2383   628  0.857  0.732  1.004  0.057               TAMAM                                                                                                                                                                                                              poisson
9   UA  n_geriA_poisson  2383   394  0.739  0.602  0.906  0.004               TAMAM                                                                                                                                                                                                              poisson
10  AA           n_disr  4733  3436  0.743  0.662  0.835  0.000               TAMAM                                                                                                                                                                                                                 bfgs
11  AA           n_geri  4733  1424  0.990  0.883  1.109  0.859               TAMAM                                                                                                                                                                                                                 bfgs
12  AA          n_geriA  4733   634  0.845  0.707  1.009  0.062               TAMAM                                                                                                                                                                                                                 bfgs
13  AA   n_geri_poisson  4733  1424  0.990  0.883  1.109  0.857               TAMAM                                                                                                                                                                                                              poisson
14  AA  n_geriA_poisson  4733   634  0.842  0.705  1.006  0.058               TAMAM                                                                                                                                                                                                              poisson
```

## Kod A metin uyumu, kayıt düzeyi (737 NG)
American 1358 %89,2; Alaska 152 %83,6; United 1052 %10,2; Delta 268 %83,6; Sun Country 74 %21,6; Southwest 327 %16,8; toplam 3272 %53,6
