"""KESIFSEL: BTS'de kalkis meydanina donen ucuslar; isletmeci icinde uretici farki ve SDR'ye yansima. cwd=yeni/"""
import os,sys,glob
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b_1_panel import *
D=pd.Timedelta; PP=[f"PrecautionaryProcedure{x}" for x in "ABCD"]
raw=pd.concat([pd.read_csv(f,dtype=str,usecols=["OperatorControlNumber"]+PP,encoding="latin-1") for f in sorted(glob.glob("data/raw/SDR-*.csv"))]).drop_duplicates("OperatorControlNumber"); raw["kodA"]=(raw[PP].apply(lambda s:s.str.strip().str.upper())=="A").any(axis=1)
K=sdr_events().merge(raw[["OperatorControlNumber","kodA"]],on="OperatorControlNumber",how="left"); K["g"]=K.date.dt.normalize()
SA=set(zip(K.aircraft_id[K.kodA],K.g[K.kodA])); SD=set(zip(K.aircraft_id[K.disruptive],K.g[K.disruptive]))
V=pd.read_parquet(f"{BTS}/divert_gun.parquet"); V["tl"]=norm_tl(V.Tail_Number); V["g"]=pd.to_datetime(V.FlightDate); V["ym"]=V.g.dt.to_period("M").astype(str); V["geri"]=V.Div1Airport==V.Origin
_,pairs=month_frame("UST"); pairs["ym"]=pairs.ym.astype(str); pairs=pairs[pairs.groupby(["tl","ym"]).aircraft_id.transform("nunique")==1]
T=panel("UST"); T=T[(T.durum=="etkin")&T.gen.isin(["B737 NG","A320ceo ailesi"])].copy()
v=V.merge(pairs,on=["tl","ym"]).merge(T[["aircraft_id","ym","carrier","gen","airbus","age5","year"]],on=["aircraft_id","ym"]); v=v[v.carrier==v.Reporting_Airline]
f=lambda S,sh=0:[any((t,g+D(days=j+sh)) in S for j in range(0,8)) for t,g in zip(v.aircraft_id,v.g)]
v["A"]=f(SA); v["Apl"]=f(SA,-30); v["aks"]=f(SD)
q=v[v.geri].groupby(["carrier","gen"])[["A","Apl","aks"]].agg(["mean"]); q.columns=["A","Apl","aks"]; q=q*100; q.insert(0,"n",v[v.geri].groupby(["carrier","gen"]).size()); dep=T.groupby(["carrier","gen"]).D.sum(); q["geri_10bin"]=1e4*q.n/dep; print(q[q.n>=30].round(2).to_string()); q.to_csv(f"{TAB}/t_geri_donus.csv")
e=v[v.geri].groupby(["aircraft_id","ym"]).agg(n_geri=("geri","sum"),n_geriA=("A","sum")).reset_index(); T=T.merge(e,on=["aircraft_id","ym"],how="left"); T[["n_geri","n_geriA"]]=T[["n_geri","n_geriA"]].fillna(0)
R=T[T.age5.notna()].groupby(["aircraft_id","year","carrier","airbus","age5"],as_index=False).agg(D=("D","sum"),W=("w_ay","sum"),n_geri=("n_geri","sum"),n_geriA=("n_geriA","sum"),n_disr=("n_disr","sum"))
o=[]
for c in ("DL","UA","AA"):
    d=R[R.carrier==c]; k=d.groupby(["age5","airbus"]).W.sum().unstack().reindex(columns=[0,1]).fillna(0); d=d[d.age5.isin(k[(k[0]>=20)&(k[1]>=20)].index)]
    for oc in ("n_disr","n_geri","n_geriA"):
        r,_=fit("airbus + C(year) + C(age5)",d,oc,"D"); o.append(dict(c=c,oc=oc,n=len(d),olay=int(d[oc].sum()),**{x:r[x] for x in("IRR","lo","hi","p","durum","yontem")}))
    # NB2 alpha siniri 0'a gittiginden n_geri icin uc isletmecide Poisson + ucak kumeli SE de verilir
    for oc in ("n_geri","n_geriA"):
        m=smf.poisson(oc+" ~ airbus + C(year) + C(age5)",d,offset=np.log(d.D)).fit(disp=0,maxiter=200,cov_type="cluster",cov_kwds={"groups":pd.factorize(d.aircraft_id)[0]}); b,s=m.params["airbus"],m.bse["airbus"]
        o.append(dict(c=c,oc=oc+"_poisson",n=len(d),olay=int(d[oc].sum()),IRR=np.exp(b),lo=np.exp(b-1.96*s),hi=np.exp(b+1.96*s),p=m.pvalues["airbus"],durum="TAMAM" if m.mle_retvals["converged"] else "YAKINSAMADI",yontem="poisson"))
o=pd.DataFrame(o); print(o.round(3).to_string()); o.to_csv(f"{TAB}/t_geri_donus_irr.csv",index=False)
