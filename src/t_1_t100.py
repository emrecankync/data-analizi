"""T-100 sinamasi + olay tekillestirme (is/t100_plani.md). cwd=yeni/: python -X utf8 src/t_1_t100.py"""
import os,sys,zipfile
sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b_1_panel import *
from scipy import stats
from concurrent.futures import ProcessPoolExecutor
F="airbus + C(year) + C(op_grp) + C(age5)"; TRIO={"DALA":"Delta","CALA":"United","AALA":"American"}
# T-100 tip kodu -> nesil. 699: BTS etiketi 'A321Neoxlr' ama 721 ayri A321-200n oldugundan A321ceo sayildi
GEN={"612":"B737 NG","614":"B737 NG","634":"B737 NG","888":"B737 NG","838":"B737 MAX","839":"B737 MAX","894":"B737 MAX","694":"A320ceo ailesi","698":"A320ceo ailesi","699":"A320ceo ailesi","721":"A320neo ailesi","722":"A320neo ailesi","608":"B717","622":"B757","623":"B757","720":"A220","723":"A220","724":"A220"}
def t100():
    L=[]
    for y in range(2020,2027):
        z=zipfile.ZipFile(f"{BTS}/t100_{y}.zip"); n=[x for x in z.namelist() if x.startswith("T_")][0]; L.append(pd.read_csv(z.open(n),dtype=str,encoding="latin-1"))
    d=pd.concat(L); d["dep"]=d.DEPARTURES_PERFORMED.astype(float); d["year"]=d.YEAR.astype(int); d["MONTH"]=d.MONTH.astype(int)
    d=d[(d.year<2026)|(d.MONTH<=8)]; d["gen"]=d.AIRCRAFT_TYPE.str.lstrip("0").map(GEN); d=d[d.gen.notna()&d.UNIQUE_CARRIER.isin(OT_MAP)]
    d["ic"]=((d.ORIGIN_COUNTRY=="US")&(d.DEST_COUNTRY=="US")); d["op"]=d.UNIQUE_CARRIER.map(OT_MAP)
    g=d.groupby(["op","gen","year"]).apply(lambda x:pd.Series(dict(T_top=x.dep.sum(),T_ic=x.dep[x.ic].sum()))).reset_index(); return g
def job(a):
    ad,d,oc,ex,f=a; r,_=fit(f,d,oc,ex); return ad,dict(sonuc=oc,payda=ex,n=len(d),olay=int(d[oc].sum()),**r)
def main():
    g=t100(); T=panel("UST")
    K=sdr_events(); 
    for v in ["disr","fail"]:
        k=K[K["n_"+v]==1].drop_duplicates(["aircraft_id","date"]).groupby(["aircraft_id","ym"]).size().rename("g_"+v).reset_index(); k["ym"]=k.ym.astype(str)
        T=T.merge(k,on=["aircraft_id","ym"],how="left"); T["g_"+v]=T["g_"+v].fillna(0).astype(int)
    R=model_rows(T); e=T[T.durum=="etkin"].groupby(["aircraft_id","year","carrier"],as_index=False)[["g_disr","g_fail"]].sum(); R=R.merge(e,on=["aircraft_id","year","carrier"]); dar=R[R.body=="Dar"].copy()
    c=dar.groupby(["op","gen","year"]).D.sum().rename("OT").reset_index(); g=g.merge(c,on=["op","gen","year"],how="outer")
    g["f1"]=g.T_top/g.T_ic; g["f2"]=g.T_top/g.OT; g.to_csv(f"{TAB}/t_t100_hucre.csv",index=False)
    s=g.groupby(["op","gen"])[["T_top","T_ic","OT"]].sum(); s["dis_hat_pay"]=100*(1-s.T_ic/s.T_top); s["OT_T100ic"]=s.OT/s.T_ic; s["OT_T100top"]=s.OT/s.T_top; print(s.round(3).to_string())
    n0=len(dar); dar=dar.merge(g[["op","gen","year","f1","f2"]],on=["op","gen","year"],how="left"); ok=np.isfinite(dar.f1)&np.isfinite(dar.f2)&(dar.f1>0)&(dar.f2>0)
    print("satir",n0,"eslesen",int(ok.sum()),"disarida",dar[~ok].groupby(["op","gen"]).D.agg(["size","sum"]).to_string()); z=dar[ok].copy(); z["D1"]=z.D*z.f1; z["D2"]=z.D*z.f2
    for q in("D1","D2"): SCALE[q]=1000.
    print("agirlikli f1",z.groupby("mfr")[["D","D1","D2"]].sum().to_string()); J=[]
    print("tekillestirme (kayit/ucak-gun)",z.groupby("op")[["n_disr","g_disr","n_fail","g_fail"]].sum().to_string())
    A={}
    for op in TRIO:
        d=z[(z.op==op)&z.gen.isin(["B737 NG","A320ceo ailesi"])]; kk=d.groupby(["age5","airbus"]).W.sum().unstack().reindex(columns=[0,1]).fillna(0); A[op]=d[d.age5.isin(kk[(kk[0]>=20)&(kk[1]>=20)].index)]
    tr=pd.concat(A.values())
    for oc in("n_disr","n_fail","g_disr","g_fail"):
        for ex in("D","D1","D2"):
            J.append((("havuz","tum"),z,oc,ex,F))
            for o in sorted(z.op.unique()): J.append((("jk",o),z[z.op!=o],oc,ex,F))
            for op in TRIO: J.append((("A3",op),A[op],oc,ex,"airbus + C(year) + C(age5)"))
    with ProcessPoolExecutor(14,initializer=init) as p: out=list(p.map(job,J))
    r=pd.DataFrame([dict(tur=a[0],kim=a[1],**b) for a,b in out]); r.to_csv(f"{TAB}/t_modeller.csv",index=False)
    for (oc,ex),d in r.groupby(["sonuc","payda"]):
        h=d[d.tur=="havuz"].iloc[0]; b=d[d.tur=="jk"].b.values; G=len(b); se=np.sqrt((G-1)/G*((b-h.b)**2).sum()); t=stats.t.ppf(.975,G-1)
        print(oc,ex,f"HAVUZ {h.IRR:.3f} ({h.lo:.3f}-{h.hi:.3f}) n={h.n} olay={h.olay} | JK G={G} {np.exp(h.b-t*se):.3f}-{np.exp(h.b+t*se):.3f} cikarma {np.exp(b.min()):.3f}-{np.exp(b.max()):.3f} | "+"; ".join(f"{TRIO[x.kim]} {x.IRR:.3f} ({x.lo:.3f}-{x.hi:.3f})" for x in d[d.tur=="A3"].itertuples()),set(d.durum))
    W=[]
    for oc in("n_disr","n_fail","g_disr"):
        for ex in("D","D1","D2"):
            _,m=fit("airbus * C(op) + C(year) + C(age5)",tr,oc,ex); i=[k for k,n in enumerate(m.params.index) if n.startswith("airbus:")]; b=np.asarray(m.params)[i]; V=np.asarray(m.cov_params())[np.ix_(i,i)]; c2=float(b@np.linalg.solve(V,b)); print("WALD",oc,ex,round(c2,1),len(i),stats.chi2.sf(c2,len(i)),len(tr))
def init(): SCALE.update(D1=1000.,D2=1000.)
if __name__=="__main__": main()
