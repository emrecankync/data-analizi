# Coverage only: no SDR outcome column is read here
import sys,glob,pandas as pd; W=sys.argv[1]
d=pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(W+"/bts/ay/*.parquet"))]); d["tl"]=d.Tail_Number.str.strip().str.upper().str.replace(r"^N","",regex=True)
d.to_parquet(W+"/bts/ontime_ay.parquet",index=False); print(len(d),d.groupby("Reporting_Airline").agg(ucak=("tl","nunique"),ucus=("flights","sum")).to_string())
R=pd.read_parquet(W+"/yeni/data/processed/y_faa_rec.parquet",columns=["tl","aircraft_id","rid"]); P=pd.read_parquet(W+"/yeni/data/processed/y_panel_MERKEZ.parquet",columns=["aircraft_id","year","w","rid_dom","op","op_kaynak","mfr","gen","body","role"])
P=P.merge(R[["rid","tl"]],left_on="rid_dom",right_on="rid",how="left")
y=d.groupby(["tl","Year"]).agg(fl=("flights","sum"),ay=("Month","nunique"),hv=("Reporting_Airline",lambda s:s.mode().iat[0]),nhv=("Reporting_Airline","nunique")).reset_index()
P=P.merge(y,left_on=["tl","year"],right_on=["tl","Year"],how="left"); P["var"]=P.fl.fillna(0)>0; P["wv"]=P.w*P["var"]
g=P.groupby(["body","mfr","op"]).agg(w=("w","sum"),wv=("wv","sum")).reset_index(); g["pay"]=(g.wv/g.w).round(3); print(g[g.w>=100].to_string())
print(P.groupby(["body","mfr"]).apply(lambda x:pd.Series(dict(w=x.w.sum(),btsli=x.wv.sum()/x.w.sum(),medyan_ucus=x[x["var"]].fl.median())),include_groups=False).round(3).to_string())
print("iki tasiyicili uçak-yil",int((P.nhv>1).sum())); print(pd.crosstab(P.op,P.hv).loc[lambda t:t.sum(axis=1)>50].to_string())
