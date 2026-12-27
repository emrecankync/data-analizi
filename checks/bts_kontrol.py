# Independent check (Poisson GLM + NB2), written separately from b_*.py
import sys,warnings; import numpy as np,pandas as pd,statsmodels.api as sm,statsmodels.formula.api as smf
from scipy import stats
warnings.filterwarnings("ignore"); W=sys.argv[1]; D=W+"/yeni/data/processed/"; pr=lambda *a:print(*a,flush=True)
R=pd.read_parquet(D+"y_rec_int.parquet")[["rid","tl","aircraft_id","ust_start","end"]]; A=pd.read_parquet(D+"y_faa_air.parquet"); S=pd.read_parquet(D+"y_sdr_match.parquet"); S=S[S.kabul].copy()
B=pd.read_parquet(W+"/bts/ontime_ay.parquet"); B=B[(B.flights>0)&(B.Year*100+B.Month<=202608)].copy()
B["m0"]=pd.to_datetime(dict(year=B.Year,month=B.Month,day=1)); B["m1"]=B.m0+pd.offsets.MonthEnd(0)
X=B.merge(R,on="tl"); X=X[(X.ust_start<=X.m1)&(X.end>=X.m0)]
n=X.groupby(["tl","Year","Month","Reporting_Airline"]).aircraft_id.transform("nunique"); pr("cok eslesen",int((n>1).sum()),"/",len(X)); X=X[n==1].drop_duplicates(["tl","Year","Month","Reporting_Airline"])
X["gun"]=((np.minimum(X.end,X.m1)-np.maximum(X.ust_start,X.m0)).dt.days+1); X["wm"]=X.gun/np.where(X.Year%4==0,366,365)
S["Year"]=S.date.dt.year; S["Month"]=S.date.dt.month; S["f"]=~S.ata_group.str.startswith("Yap")
e=S.groupby(["aircraft_id","Year","Month"]).agg(n_disr=("disruptive","sum"),n_fail=("f","sum"),n_all=("f","size")).reset_index()
X=X.sort_values("flights",ascending=False); X["bas"]=~X.duplicated(["aircraft_id","Year","Month"]); X=X.merge(e,on=["aircraft_id","Year","Month"],how="left")
for c in ["n_disr","n_fail","n_all"]: X[c]=np.where(X.bas,X[c].fillna(0),0)
P=X.groupby(["aircraft_id","Year","Reporting_Airline"]).agg(D=("flights","sum"),H=("block_min","sum"),W=("wm","sum"),M=("Month","nunique"),dv=("diverted","sum"),n_disr=("n_disr","sum"),n_fail=("n_fail","sum"),n_all=("n_all","sum")).reset_index().merge(A,on="aircraft_id")
P["airbus"]=(P.mfr=="Airbus").astype(int); P["op"]=P.Reporting_Airline; P["age"]=P.Year-P.ym; P=P[P.body=="Dar"]
pr("dar satir",len(P),"ucak",P.aircraft_id.nunique(),"ucus",P.D.sum(),"W",round(P.W.sum(),1))
K=P[P.age.notna()&(P.age>=-1)].copy(); K["age5"]=pd.cut(K.age.clip(lower=0),[-1,4,9,14,19,24,99],labels=list("abcdef")).astype(str); t=K.groupby("op").W.sum(); K["og"]=np.where(K.op.map(t)>=30,K.op,"DIGER")
Y=["n_disr","n_fail"]
def fit(f,d,off,nb=True):
    d=d.assign(o=np.log(d[off])); g=pd.factorize(d.aircraft_id)[0]
    r=smf.negativebinomial(f,d,offset=d.o).fit(disp=0,maxiter=500,method="bfgs",cov_type="cluster",cov_kwds={"groups":g}) if nb else smf.glm(f,d,offset=d.o,family=sm.families.Poisson()).fit(cov_type="cluster",cov_kwds={"groups":g})
    return r
def s(r): b,e=r.params["airbus"],r.bse["airbus"]; return f"{np.exp(b):.3f} ({np.exp(b-1.96*e):.3f}-{np.exp(b+1.96*e):.3f})"
F="airbus+C(Year)+C(og)+C(age5)"
pr("== A1")
for y in Y:
    for o in ["W","D","M"]: pr(y,o,"NB",s(fit(y+"~"+F,K,o)),"Poisson",s(fit(y+"~"+F,K,o,False)))
for nm,d0,mn in [("A2 tum dar",K,0),("A3 NG/ceo",K[K.gen.isin(["B737 NG","A320ceo ailesi"])],20)]:
    pr("==",nm); L=[]
    for op in ["DL","UA","AA"]:
        d=d0[d0.op==op]
        if mn: q=d.groupby(["age5","airbus"]).W.sum().unstack(fill_value=0); d=d[d.age5.isin(q.index[(q[0]>=mn)&(q[1]>=mn)])]
        L.append(d)
        for y in Y: pr(op,y,"D NB",s(fit(y+"~airbus+C(Year)+C(age5)",d,"D")),"| W NB",s(fit(y+"~airbus+C(Year)+C(age5)",d,"W")),"| olay",d.groupby("airbus")[y].sum().to_dict(),"ucus",d.groupby("airbus").D.sum().to_dict())
    J=pd.concat(L)
    for y in Y:
        r=fit(y+"~airbus*C(op)+C(Year)+C(age5)",J,"D",False); ix=[i for i,c in enumerate(r.params.index) if c.startswith("airbus:")]; w=r.wald_test(np.eye(len(r.params))[ix],scalar=True); pr("Wald",y,round(float(w.statistic),1),float(w.pvalue))
pr("== A4"); ops=sorted(K.op.unique()); G=len(ops); pr("G",G,ops)
for y in Y:
    b=fit(y+"~"+F,K,"D").params["airbus"]; v={o:fit(y+"~"+F,K[K.op!=o],"D").params["airbus"] for o in ops}; se=np.sqrt((G-1)/G*sum((x-b)**2 for x in v.values())); q=stats.t.ppf(.975,G-1); pr(y,f"{np.exp(b):.3f} ({np.exp(b-q*se):.3f}-{np.exp(b+q*se):.3f})",{k:round(float(np.exp(x)),3) for k,x in v.items()})
pr("== oranlar 737 NG, 10.000 ucus basina"); z=K[K.gen=="B737 NG"].groupby("op")[["D","W","n_all","n_disr","n_fail","dv"]].sum(); z=z[z.W>=100]
for c in ["n_all","n_disr","n_fail","dv"]: z[c+"_10k"]=(1e4*z[c]/z.D).round(2)
z["ucus_ucakyil"]=(z.D/z.W).round(0); pr(z.to_string())
P.to_parquet(W+"/bts/kontrol_panel.parquet",index=False)
