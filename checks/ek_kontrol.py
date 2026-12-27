
# Independent check of analyses A-D: Poisson GLM instead of NB2, separate code from z_*.py
import sys,warnings; import numpy as np,pandas as pd,statsmodels.api as sm,statsmodels.formula.api as smf
from scipy import stats
warnings.filterwarnings('ignore'); W=sys.argv[1]; D=W+'/yeni/data/processed/'
pr=lambda *a:print(*a,flush=True)
P=pd.read_parquet(D+'y_panel_MERKEZ.parquet'); Y=['n_disr','n_fail']
tot=P[P.op!='UNKNOWN'].groupby('op').w.sum(); P['og']=np.where(P.op.map(tot)>=30,P.op,'DIGER')
K=P[(P.op!='UNKNOWN')&P.age5.notna()].copy(); M3='airbus+C(year)+C(og)+C(age5)'
def fit(f,d):
    g=pd.factorize(d.aircraft_id)[0]; return smf.glm(f,d,offset=d.log_w,family=sm.families.Poisson()).fit(cov_type='cluster',cov_kwds={'groups':g})
def s(r,t='airbus'):
    b,e=r.params[t],r.bse[t]; return f'{np.exp(b):.3f} ({np.exp(b-1.96*e):.3f}-{np.exp(b+1.96*e):.3f})'
pr('== A NG/ceo'); N=K[K.gen.isin(['B737 NG','A320ceo ailesi'])]
parts=[]
for op in ['DALA','CALA','AALA','ASAA']:
    d=N[N.op==op]; e=d.groupby(['age5','airbus']).w.sum().unstack(fill_value=0)
    if e.shape[1]<2: pr(op,'tek uretici'); continue
    ok=e.index[(e[0]>=20)&(e[1]>=20)]; d=d[d.age5.isin(ok)]; pr(op,'ortak yas',list(ok),'uy',e.loc[ok].sum().round(0).to_dict())
    if d.airbus.nunique()<2: continue
    if op!='ASAA': parts.append(d)
    for y in Y: pr('  ',y,s(fit(y+'~airbus+C(year)+C(age5)',d)),'olay',d.groupby('airbus')[y].sum().to_dict())
J=pd.concat(parts)
for y in Y:
    r=fit(y+'~airbus*C(op)+C(year)+C(age5)',J); t=[c for c in r.params.index if c.startswith('airbus:')]
    w=r.wald_test(np.eye(len(r.params))[[list(r.params.index).index(c) for c in t]],scalar=True); pr('Wald',y,round(float(w.statistic),1),float(w.pvalue))
pr('== B payda'); sdr=P.groupby('aircraft_id').n_all.transform('sum'); yy=P.year.where(P.n_all>0); f=yy.groupby(P.aircraft_id).transform('min'); l=yy.groupby(P.aircraft_id).transform('max')
for nm,m in [('1 tam',sdr>=0),('2 sifirsiz',sdr>0),('3 ilk-son',(P.year>=f)&(P.year<=l))]:
    Q=P[m]; pr(nm,'uy',round(Q.w.sum(),1),'ham disr/100',(100*Q.groupby(['body','mfr']).n_disr.sum()/Q.groupby(['body','mfr']).w.sum()).round(1).to_dict())
    for b in ['Dar','Genis']:
        d=K[m.loc[K.index]&(K.body==b)]; pr('  ',b,{y:s(fit(y+'~'+M3,d)) for y in Y})
pr('== C jackknife')
def jk(nm,d,f):
    ops=sorted(d.op.unique()); G=len(ops)
    for y in Y:
        full=smf.glm(y+'~'+f,d,offset=d.log_w,family=sm.families.Poisson()).fit(); b=full.params['airbus']; B=[];bad=0
        for o in ops:
            x=d[d.op!=o]
            try:
                r=smf.glm(y+'~'+f,x,offset=x.log_w,family=sm.families.Poisson()).fit(); bad+=not r.converged; B.append(r.params['airbus'])
            except Exception: bad+=1
        B=np.array(B); se=np.sqrt((G-1)/G*((B-b)**2).sum()); t=stats.t.ppf(.975,G-1); pr(nm,y,'G',G,'basarisiz',bad,f'{np.exp(b):.3f} ({np.exp(b-t*se):.3f}-{np.exp(b+t*se):.3f}) p={2*stats.t.sf(abs(b/se),G-1):.3f}')
jk('Dar',K[K.body=='Dar'],M3); jk('Genis',K[K.body=='Genis'],M3); jk('Genis yolcu',K[(K.body=='Genis')&(K.role=='Yolcu')],M3)
k=N.groupby(['op','airbus']).w.sum().unstack(fill_value=0); o4=k.index[(k[0]>=30)&(k[1]>=30)]; jk('NG/ceo',N[N.op.isin(o4)],'airbus+C(year)+C(op)+C(age5)')
pr('== D atama'); pr(P.groupby(['body','mfr','op_kaynak']).w.sum().unstack().round(0).to_string())
q=P[P.op_kaynak=='sdr_yil'].sort_values(['aircraft_id','year'])[['aircraft_id','year','op','rid_dom','body','mfr','owner_op']]
m=q.merge(q[['aircraft_id','rid_dom','year','op']],on=['aircraft_id','rid_dom'],suffixes=('','_k')); m=m[m.year!=m.year_k]; m['u']=(m.year-m.year_k).abs()
m=m.sort_values(['aircraft_id','year','u','year_k']).drop_duplicates(['aircraft_id','year']); m['ok']=m.op==m.op_k
pr('yakin yil kapsama',round(len(m)/len(q),3)); pr(m.groupby(['body','mfr']).ok.agg(['mean','size']).round(4).to_string()); pr(m.groupby('u').ok.agg(['mean','size']).round(3).to_string())
o=q[q.owner_op.notna()]; pr('sahip kapsama',round(len(o)/len(q),3)); pr((o.owner_op==o.op).groupby([o.body,o.mfr]).agg(['mean','size']).round(4).to_string())
