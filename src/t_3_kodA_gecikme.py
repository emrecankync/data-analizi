"""Plansiz inis kodu (A): SDR olayini BTS On-Time gunluk yon degistirme kaydiyla ayni tescil/gunde sinama (KESIFSEL). cwd=yeni/"""
import os,sys,glob
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b_1_panel import *
PP=[f"PrecautionaryProcedure{x}" for x in "ABCD"]
raw=pd.concat([pd.read_csv(f,dtype=str,usecols=["OperatorControlNumber","Discrepancy"]+PP,encoding="latin-1") for f in sorted(glob.glob("data/raw/SDR-*.csv"))]).drop_duplicates("OperatorControlNumber")
raw["kodA"]=(raw[PP].apply(lambda s:s.str.strip().str.upper())=="A").any(axis=1)
K=sdr_events(); K=K.drop(columns=[c for c in PP+["Discrepancy"] if c in K]); A=pd.read_parquet(f"{OUT}/y_faa_air.parquet",columns=["aircraft_id","gen"])
N=K.merge(A,on="aircraft_id").merge(raw,on="OperatorControlNumber",how="left"); G=r"DIVERT|DIVERSION|RETURNED|AIR ?TURN ?BACK|UNSCHEDULED LANDING|UNSCHEDULED LDG|\bATB\b|\bRTB\b|LANDED"
N["uy"]=N.Discrepancy.fillna("").str.upper().str.contains(G,regex=True); N["tl"]=norm_tl(N.tail_final)
V=pd.read_parquet(f"{BTS}/divert_gun.parquet"); V["tl"]=norm_tl(V.Tail_Number); V["g"]=pd.to_datetime(V.FlightDate); V["geri"]=V.Div1Airport==V.Origin
S=set(zip(V.tl,V.g)); D=pd.Timedelta
O=load_bts(); O=O[O.flights>0]; akt=set(zip(O.tl,O.ym.astype(str)))
def var(tl,d,k): return np.array([any((a,b+D(days=j)) in S for j in k) for a,b in zip(tl,d)])

x=N[(N.gen=="B737 NG")&N.kodA].drop_duplicates(["tl","date"]).copy(); x=x[[ (t,str(d.to_period("M"))) in akt for t,d in zip(x.tl,x.date)]]; x["date"]=x.date.dt.normalize()
P=N[(N.gen=="B737 NG")&N.kodA]
for o in ["AALA","CALA","DALA","ASAA","SWAA"]:
    q=x[x.operator==o]; print(o,len(q),"gecikme% (SDR tarihi - ucus)",{j:round(100*var(q.tl,q.date,[-j]).mean(),1) for j in range(-3,8)},"-1..+7",round(100*var(q.tl,q.date,list(range(-7,2))).mean(),1),"plasebo",round(100*var(q.tl,q.date,list(range(-37,-28))).mean(),1))
q=x; print("TUM -1..+7",round(100*var(q.tl,q.date,list(range(-7,2))).mean(),1),"plasebo",round(100*var(q.tl,q.date,list(range(-37,-28))).mean(),1))

# ters yon: kalkis meydanina donen BTS ucuslari icin ucus gunu..+7 gun icinde SDR var mi
sa=set(P.aircraft_id); T=panel("UST"); T=T[(T.gen=="B737 NG")&(T.durum=="etkin")]; ids=set(T.aircraft_id); r=pd.read_parquet(f"{OUT}/y_rec_int.parquet"); tl=set(norm_tl(r[r.aircraft_id.isin(ids)].tl))
v=V[V.tl.isin(tl)&V.geri].copy()
def kume(d): return set(zip(d.tl,d.date.dt.normalize()))
n=N[N.gen=="B737 NG"]; S1,S2,S3=kume(n[n.kodA]),kume(n[n.disruptive]),kume(n)
for ad,s in (("kodA",S1),("aksatan",S2),("herhangi",S3)): v[ad]=[any((t,g+D(days=j)) in s for j in range(0,8)) for t,g in zip(v.tl,v.g)]; v[ad+"_pl"]=[any((t,g-D(days=30)+D(days=j)) in s for j in range(0,8)) for t,g in zip(v.tl,v.g)]
q=v.groupby("Reporting_Airline")[["kodA","kodA_pl","aksatan","aksatan_pl","herhangi","herhangi_pl"]].mean()*100; q.insert(0,"n",v.groupby("Reporting_Airline").size()); print(q.round(1).to_string()); q.to_csv(f"{TAB}/t_kodA_ters7.csv")
