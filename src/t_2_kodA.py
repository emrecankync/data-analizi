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
def ozet(x,ad):
    # olay = ucak-gun; metin uyumu o gundeki herhangi bir kayitta
    e=x.groupby(["tl","date"]).agg(uy=("uy","max"),op=("operator","first")).reset_index(); e["date"]=e.date.dt.normalize()
    e=e[[ (t,str(d.to_period("M"))) in akt for t,d in zip(e.tl,e.date)]]
    e["ayni"]=var(e.tl,e.date,[0]); e["bir"]=var(e.tl,e.date,[-1,0,1]); e["pl"]=(var(e.tl,e.date,[-30])*1.+var(e.tl,e.date,[30]))/2
    f=lambda q:pd.Series(dict(olay=len(q),metin_uyum=100*q.uy.mean(),bts_ayni_gun=100*q.ayni.mean(),bts_1gun=100*q.bir.mean(),plasebo_30gun=100*q.pl.mean(),bts_uyumlu=100*q.ayni[q.uy].mean(),bts_uyumsuz=100*q.ayni[~q.uy].mean(),n_uyumsuz=int((~q.uy).sum())))
    r=pd.concat([f(e).to_frame("TUM").T,e.groupby("op").apply(f)]); r=r[r.olay>=30]; print("==",ad); print(r.round(1).to_string()); r.insert(0,"grup",ad); return r
ng=N.gen=="B737 NG"; dar=N.gen.isin(["B737 NG","B737 MAX","A320ceo ailesi","A320neo ailesi"])
L=[ozet(N[ng&N.kodA],"737 NG kod A"),ozet(N[dar&N.kodA],"dar govde kod A"),ozet(N[ng&~N.kodA&~N.disruptive],"737 NG tedbirsiz kayit"),ozet(N[ng&~N.kodA&N.disruptive],"737 NG diger tedbir")]
pd.concat(L).to_csv(f"{TAB}/t_kodA_bts.csv")
# ters yon: BTS yon degistirmelerinin kacinda kod A SDR var
T=panel("UST"); T=T[T.gen=="B737 NG"]; sa=set(T.loc[T.durum=="etkin","aircraft_id"]); tl=set(N[ng].tl)|set(pd.read_parquet(f"{OUT}/y_rec_int.parquet").query("aircraft_id in @sa").pipe(lambda d:norm_tl(d.tl)))
v=V[V.tl.isin(tl)].copy(); a=N[N.kodA]; Sa=set(zip(a.tl,a.date.dt.normalize())); v["sdrA"]=[(t,g) in Sa for t,g in zip(v.tl,v.g)]
q=v.groupby("Reporting_Airline").agg(yon=("sdrA","size"),sdrA_pct=("sdrA","mean"),geri_n=("geri","sum")); q["sdrA_geri_pct"]=v[v.geri].groupby("Reporting_Airline").sdrA.mean(); q[["sdrA_pct","sdrA_geri_pct"]]*=100
print("ters yon"); print(q[q.yon>=100].round(2).to_string()); q.to_csv(f"{TAB}/t_kodA_ters.csv")
u=N[ng&N.kodA].groupby("operator").agg(kayit=("tl","size"),ucak_gun=("date",lambda s:len(set(zip(N.loc[s.index,"tl"],s))))); print(u[u.kayit>=30].to_string())
