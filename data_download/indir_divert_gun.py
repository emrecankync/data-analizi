# On-Time aylik dosyalarindan yalniz yon degistiren ucuslari gun ve tescille saklar
import sys,zipfile,subprocess,os; import pandas as pd
from concurrent.futures import ThreadPoolExecutor
OUT,TMP=sys.argv[1],sys.argv[2]; os.makedirs(TMP,exist_ok=True)
B="https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_"
C=["FlightDate","Reporting_Airline","Tail_Number","Origin","Dest","Diverted","DivReachedDest","Div1Airport"]
def one(ym):
    y,m=ym; z=f"{TMP}/{y}_{m}.zip"; err=""
    for k in range(3):
        subprocess.run(["curl","-sSLk","-m","600","-A","Mozilla/5.0","-o",z,f"{B}{y}_{m}.zip"])
        try:
            with zipfile.ZipFile(z) as f:
                n=[x for x in f.namelist() if x.endswith(".csv")][0]; d=pd.read_csv(f.open(n),usecols=C,dtype=str,encoding="latin-1")
            os.remove(z); return ym,d[pd.to_numeric(d.Diverted,errors="coerce").fillna(0)>0]
        except Exception as e: err=str(e)
    return ym,"HATA "+err
yms=[(y,m) for y in range(2020,2027) for m in range(1,13) if (y,m)<=(2026,8)]; L=[]
with ThreadPoolExecutor(8) as ex:
    for ym,r in ex.map(one,yms):
        if isinstance(r,str): print(ym,r,flush=True)
        else: L.append(r)
pd.concat(L).to_parquet(OUT+"/divert_gun.parquet",index=False); print("ay",len(L),"ucus",sum(map(len,L)))
