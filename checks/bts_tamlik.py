# EXPLORATORY (added after results): are domestic BTS flights complete? Compare with airframe cycle counters in SDRs
import sys,warnings; import numpy as np,pandas as pd,statsmodels.api as sm,statsmodels.formula.api as smf
warnings.filterwarnings("ignore"); W=sys.argv[1]; pr=lambda *a:print(*a,flush=True)
S=pd.read_parquet(W+"/yeni/data/processed/y_sdr_match.parquet"); S=S[S.kabul&S.tc.notna()][["aircraft_id","date","tc"]]
R=pd.read_parquet(W+"/yeni/data/processed/y_rec_int.parquet")[["tl","aircraft_id","ust_start","end"]]; B=pd.read_parquet(W+"/bts/ontime_ay.parquet"); B=B[B.flights>0]
B["m0"]=pd.to_datetime(dict(year=B.Year,month=B.Month,day=1)); B=B.merge(R,on="tl"); B=B[(B.ust_start<=B.m0+pd.offsets.MonthEnd(0))&(B.end>=B.m0)].drop_duplicates(["tl","m0","Reporting_Airline"])
S["m"]=S.date.dt.to_period("M").dt.to_timestamp(); m=S.groupby(["aircraft_id","m"]).agg(tc=("tc","median"),t=("date","mean")).reset_index()
a=m.sort_values("m").groupby("aircraft_id").agg(m1=("m","first"),m2=("m","last"),c1=("tc","first"),c2=("tc","last")).reset_index(); a=a[(a.m2-a.m1).dt.days>=365]; a["cyc"]=a.c2-a.c1; yr=(a.m2-a.m1).dt.days/365.25; a=a[(a.cyc/yr).between(100,3500)]
x=B[["aircraft_id","m0","flights"]].merge(a,on="aircraft_id"); e=np.where((x.m0==x.m1)|(x.m0==x.m2),.5,1.); x=x[(x.m0>=x.m1)&(x.m0<=x.m2)]; x["f"]=x.flights*np.where((x.m0==x.m1)|(x.m0==x.m2),.5,1.)
f=x.groupby("aircraft_id").f.sum(); a["bts"]=a.aircraft_id.map(f); a=a[a.bts.notna()]
P=pd.read_parquet(W+"/bts/kontrol_panel.parquet"); q=P.sort_values("D").drop_duplicates("aircraft_id",keep="last")[["aircraft_id","op","gen","mfr"]]; a=a.merge(q,on="aircraft_id"); a["tam"]=a.bts/a.cyc
g=a.groupby(["op","mfr"]).agg(ucak=("tam","size"),medyan=("tam","median"),toplam_oran=("bts","sum"),c=("cyc","sum")); g["toplam_oran"]=g.toplam_oran/g.c; pr("BTS ucus / gercek dongu"); pr(g.drop(columns="c").round(3).to_string())
h=a[a.gen.isin(["B737 NG","A320ceo ailesi"])].groupby(["op","gen"]).agg(ucak=("tam","size"),b=("bts","sum"),c=("cyc","sum")); h["oran"]=h.b/h.c; pr(h.round(3).to_string())
K=P[P.age.notna()&(P.age>=-1)].copy(); K["age5"]=pd.cut(K.age.clip(lower=0),[-1,4,9,14,19,24,99],labels=list("abcdef")).astype(str); t=K.groupby("op").W.sum(); K["og"]=np.where(K.op.map(t)>=30,K.op,"DIGER")
cg=a.groupby(["op","gen"]).agg(n=("tam","size"),b=("bts","sum"),c=("cyc","sum")); cg["r"]=(cg.b/cg.c); cg=cg[cg.n>=5].r; K["r"]=[cg.get((o,g2),np.nan) for o,g2 in zip(K.op,K.gen)]; pr("duzeltme kapsami",round(K.r.notna().mean(),3)); K=K[K.r.notna()]; K["Dc"]=K.D/K.r
# aircraft whose own BTS coverage is near complete
ok=set(a[a.tam.between(.9,1.1)].aircraft_id)
def fit(y,d,off,f):
    d=d.assign(o=np.log(d[off])); gr=pd.factorize(d.aircraft_id)[0]; p=smf.poisson(y+"~"+f,d,offset=d.o).fit(disp=0,maxiter=200); M=smf.negativebinomial(y+"~"+f,d,offset=d.o); best=None
    for m0 in ("newton","bfgs"):
        for al in (.5,2.):
            try:
                r=M.fit(start_params=np.r_[p.params,al],method=m0,maxiter=800,disp=0,cov_type="cluster",cov_kwds={"groups":gr})
                if r.params["alpha"]>1e-6 and np.isfinite(r.bse["airbus"]) and (best is None or r.llf>best.llf): best=r
            except Exception: pass
    if best is None: return "COZUMSUZ"
    b,s=best.params["airbus"],best.bse["airbus"]; return f"{np.exp(b):.3f} ({np.exp(b-1.96*s):.3f}-{np.exp(b+1.96*s):.3f}) n={len(d)}"
F="airbus+C(Year)+C(og)+C(age5)"; z=K[K.aircraft_id.isin(ok)]
for y in ["n_disr","n_fail"]:
    pr(y,"HAVUZ W",fit(y,K,"W",F),"| D",fit(y,K,"D",F),"| D/tamlik",fit(y,K,"Dc",F)); pr(y,"  tamligi %90-110 ucaklar: W",fit(y,z,"W",F),"| D",fit(y,z,"D",F))
    for op in ["DL","UA","AA"]:
        d=K[(K.op==op)&K.gen.isin(["B737 NG","A320ceo ailesi"])]; q2=d.groupby(["age5","airbus"]).W.sum().unstack(fill_value=0); d=d[d.age5.isin(q2.index[(q2[0]>=20)&(q2[1]>=20)])]
        pr(y,"  NG/ceo",op,"D",fit(y,d,"D","airbus+C(Year)+C(age5)"),"| D/tamlik",fit(y,d,"Dc","airbus+C(Year)+C(age5)"))
