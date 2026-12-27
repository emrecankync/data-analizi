import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z_ortak import *
P = load("MERKEZ"); M3 = with_opgrp(m3_base(P))
beklenen = {("Dar","n_disr"):1.018,("Dar","n_fail"):0.996,("Genis","n_disr"):1.276,("Genis","n_fail"):1.413}
for b in BODYS:
    for oc in OUTC:
        res, r = run_nb(F3, M3[M3.body == b], oc)
        print(b, oc, fmt(res), res["durum"], "beklenen", beklenen[(b,oc)], "TUTTU" if abs(round(res["IRR"],3)-beklenen[(b,oc)])<=0.0011 else "TUTMADI")
