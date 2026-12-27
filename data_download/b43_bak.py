import zipfile,glob,sys,pandas as pd
L=[]
for f in sorted(glob.glob(sys.argv[1]+"/bts/b43_20*.zip")):
    z=zipfile.ZipFile(f); d=pd.read_csv(z.open("T_F41SCHEDULE_B43.csv"),dtype=str,encoding="latin-1"); L.append(d); print(f[-8:-4],len(d))
d=pd.concat(L); d=d.loc[:,~d.columns.str.startswith("Unnamed")]; d.to_parquet(sys.argv[1]+"/bts/b43.parquet",index=False); print(d.head(3).T.to_string())
for c in ["AIRCRAFT_STATUS","OPERATING_STATUS"]: print(d.groupby(["YEAR",c]).size().unstack(0).to_string())
print(d.groupby(["CARRIER","YEAR"]).size().unstack(1).loc[lambda t:t.max(axis=1)>40].to_string())
P=pd.read_parquet(sys.argv[1]+"/yeni/data/processed/y_panel_MERKEZ.parquet",columns=["aircraft_id","year","w","rid_dom","op","body","mfr"]); R=pd.read_parquet(sys.argv[1]+"/yeni/data/processed/y_faa_rec.parquet",columns=["rid","tl"]); P=P.merge(R,left_on="rid_dom",right_on="rid")
d["tl"]=d.TAIL_NUMBER.str.strip().str.upper().str.replace("^N","",regex=True); d["year"]=d.YEAR.astype(int); k=d.drop_duplicates(["tl","year"])[["tl","year","CARRIER","OPERATING_STATUS"]]; P=P.merge(k,on=["tl","year"],how="left"); P=P[P.year<=2025]
P["wb"]=P.w*P.CARRIER.notna(); g=P.groupby(["body","mfr"])[["w","wb"]].sum(); g["pay"]=g.wb/g.w; print(g.to_string()); u=P[P.op=="UNKNOWN"]; print("UNKNOWN envanterde",round(u.wb.sum()/u.w.sum(),3))
g=P.groupby("op")[["w","wb"]].sum(); g["pay"]=(g.wb/g.w).round(3); print(g[g.w>=200].to_string())
