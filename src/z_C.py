"""C. Isletmeci duzeyi delete-one-cluster jackknife (M3). python -I src/z_C.py [isci_sayisi] (cwd = yeni/). Yalniz MERKEZ."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z_ortak import *
import multiprocessing as mp
SC = "MERKEZ"; DATA = {}

def init(data):
    global DATA; DATA = data

def work(job):
    name, oc, g = job; d, f, gc = DATA[name]
    sub = d[d[gc] != g]
    f = f.replace('{REF}', refof(sub, 'op_grp' if 'op_grp' in f else 'op'))
    if sub.airbus.nunique() < 2: return (name, oc, g, np.nan, "BASARISIZ", "tek uretici kaldi", len(sub))
    try: res, r = fit_nb(f, sub, oc, start=DATA[("start", name, oc)], keys=(), cluster=False)
    except Exception as ex: return (name, oc, g, np.nan, "BASARISIZ", str(ex)[:60], len(sub))
    if r is None: return (name, oc, g, np.nan, "BASARISIZ", res["yontem"], len(sub))
    return (name, oc, g, float(r.params["airbus"]), "TAMAM", res["yontem"], len(sub))

def refof(d, col):
    k = d.groupby(col).w.sum()
    if col == "op_grp" and "DIGER" in k.index and d[d.op_grp == "DIGER"].op.nunique() >= 2: return "DIGER"
    return k.idxmax()

if __name__ == "__main__":
    NP = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    P = load(SC); M3 = with_opgrp(m3_base(P))
    sets = {}   # ad -> (df, formul, grup kolonu)
    for body in BODYS:
        d = M3[M3.body == body]; f = "airbus + C(year) + C(op_grp, Treatment('{REF}')) + C(age5)"
        sets[f"{body}"] = (d, f, "op")
        dy = d[d.role == "Yolcu"]; sets[f"{body}_yolcu"] = (dy, f, "op")
    sub, ops, rhs = strict_pair(P, "B737 NG", "A320ceo ailesi")
    sets["NG_ceo"] = (sub, rhs.replace("C(op)", "C(op, Treatment('{REF}'))"), "op")
    # tam orneklem katsayilari (kume-dayanikli) ve start
    full = {}
    for name, (d, f, gc) in sets.items():
        for oc in OUTC:
            res, r = fit_nb(f.replace('{REF}', refof(d, 'op_grp' if 'op_grp' in f else 'op')), d, oc)
            full[(name, oc)] = (res, r)
            DATA[("start", name, oc)] = None if r is None else dict(r.params)
            print("TAM", name, oc, fmt(res), res["durum"], "G =", d[gc].nunique(), flush=True)
    DATA.update({k: v for k, v in sets.items()})
    jobs = [(name, oc, g) for name, (d, f, gc) in sets.items() for oc in OUTC if full[(name, oc)][1] is not None for g in sorted(d[gc].unique())]
    print("toplam tekrar", len(jobs), flush=True)
    out = []
    with mp.Pool(NP, initializer=init, initargs=(DATA,)) as pool:
        for i, x in enumerate(pool.imap_unordered(work, jobs, chunksize=1)):
            out.append(x)
            if i % 100 == 0: print("ilerleme", i, "/", len(jobs), flush=True)
    R = pd.DataFrame(out, columns=["set", "sonuc", "cikarilan", "b", "durum", "yontem", "n_satir"])
    R.to_csv(f"{TAB}/z_C_tekrarlar_{SC}.csv", index=False)
    rows = []
    for (name, oc), (res, r) in full.items():
        d = sets[name][0]; base = dict(senaryo=SC, set=name, sonuc=oc, n_satir=len(d), n_ucak=d.aircraft_id.nunique(), G=d.op.nunique())
        if r is None:
            rows.append(dict(base, durum="BASARISIZ (tam orneklem)", yontem=res["yontem"])); continue
        b0 = float(r.params["airbus"]); x = R[(R.set == name) & (R.sonuc == oc)]
        bad = x[x.durum != "TAMAM"]; G = len(x); 
        row = dict(base, IRR_kume_dayanikli=res["IRR"], lo_kume=res["lo"], hi_kume=res["hi"], p_kume=res["p"], yakinsamayan_tekrar=len(bad), yakinsamayan_gruplar=";".join(map(str, bad.cikarilan)))
        if len(bad) > 0:
            row.update(durum="EKSIK", yontem="yakinsamayan tekrar var")
        else:
            var = (G - 1) / G * float(((x.b - b0) ** 2).sum()); se = np.sqrt(var); t = stats.t.ppf(0.975, G - 1); p = 2 * stats.t.sf(abs(b0 / se), G - 1)
            row.update(durum="TAMAM", yontem="jackknife", b_tam=b0, se_jk=se, IRR=np.exp(b0), lo=np.exp(b0 - t * se), hi=np.exp(b0 + t * se), p=p,
                       GA_1i_dislar=bool(np.exp(b0 - t * se) > 1 or np.exp(b0 + t * se) < 1))
        rows.append(row)
    T = pd.DataFrame(rows); T.to_csv(f"{TAB}/z_C_jackknife_{SC}.csv", index=False)
    print(T[["set", "sonuc", "G", "IRR", "lo", "hi", "p", "durum", "yakinsamayan_tekrar", "GA_1i_dislar"]].to_string())
    print("BITTI C")
