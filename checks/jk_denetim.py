# Guarded re-fit of every leave-one-operator-out NB2 model (main scenario), in parallel
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,warnings; import numpy as np,pandas as pd,statsmodels.formula.api as smf
from scipy import stats; from concurrent.futures import ProcessPoolExecutor
warnings.filterwarnings("ignore")
def load(W):
    P=pd.read_parquet(W+"/yeni/data/processed/y_panel_MERKEZ.parquet"); t=P[P.op!="UNKNOWN"].groupby("op").w.sum()
    K=P[(P.op!="UNKNOWN")&P.age5.notna()].copy(); t=K.groupby("op").w.sum(); K["og"]=np.where(K.op.map(t)>=30,K.op,"DIGER"); return K
def one(a):
    W,s,y,o=a; K=load(W); F="airbus+C(year)+C(og)+C(age5)"
    if s=="NG_ceo":
        d=K[K.gen.isin(["B737 NG","A320ceo ailesi"])]; k=d.groupby(["op","airbus"]).w.sum().unstack(fill_value=0); d=d[d.op.isin(k.index[(k[0]>=30)&(k[1]>=30)])]; F=F.replace("C(og)","C(op)")
    else:
        d=K[K.body==s.split("_")[0]]; d=d[d.role=="Yolcu"] if "yolcu" in s else d
    if o: d=d[d.op!=o]
    p=smf.poisson(y+"~"+F,d,offset=d.log_w).fit(disp=0,maxiter=200); M=smf.negativebinomial(y+"~"+F,d,offset=d.log_w); b=None
    for m in ("newton","bfgs"):
        for al in (.5,2.):
            try:
                r=M.fit(start_params=np.r_[p.params,al],method=m,maxiter=800,disp=0); sc=np.abs(M.score(np.asarray(r.params))).max()/len(d)
                if r.params["alpha"]>1e-6 and sc<1e-3 and (b is None or r.llf>b[0]): b=(r.llf,r.params["airbus"])
            except Exception: pass
        if b: break
    return s,y,o,(b[1] if b else np.nan)
if __name__=="__main__":
    W=sys.argv[1]; K=load(W); J=[]
    for s,d in [("Dar",K[K.body=="Dar"]),("Genis",K[K.body=="Genis"]),("Genis_yolcu",K[(K.body=="Genis")&(K.role=="Yolcu")]),("Dar_yolcu",K[(K.body=="Dar")&(K.role=="Yolcu")]),("NG_ceo",None)]:
        ops=["AALA","ASAA","CALA","DALA"] if d is None else sorted(d.op.unique()); J+=[(W,s,y,o) for y in("n_disr","n_fail") for o in [None]+ops]
    with ProcessPoolExecutor(16) as ex: R=pd.DataFrame(list(ex.map(one,J)),columns=["set","y","o","b"])
    old=pd.read_csv(W+"/yeni/results/tables/z_C_jackknife_MERKEZ.csv")
    for (s,y),g in R.groupby(["set","y"]):
        b=g[g.o.isna()].b.iat[0]; v=g[g.o.notna()].b; G=len(v); se=np.sqrt((G-1)/G*((v-b)**2).sum(skipna=False)); q=stats.t.ppf(.975,G-1); e=old[(old.iloc[:,1]==s)&(old.sonuc==y)].iloc[0]
        print(s,y,"G",G,"cozumsuz",int(v.isna().sum()),f"{np.exp(b):.3f} ({np.exp(b-q*se):.3f}-{np.exp(b+q*se):.3f}) uc {np.exp(v.min()):.3f}-{np.exp(v.max()):.3f} | makale {e.IRR:.3f} ({e.lo:.3f}-{e.hi:.3f})",flush=True)
