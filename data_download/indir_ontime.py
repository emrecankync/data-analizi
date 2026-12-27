# Download BTS on-time files month by month; keep only an aircraft-month-carrier summary, delete the raw zip.
import sys,zipfile,subprocess,os; import pandas as pd
from concurrent.futures import ThreadPoolExecutor
OUT,TMP=sys.argv[1],sys.argv[2]
B="https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_"
C=["Year","Month","Reporting_Airline","Tail_Number","Cancelled","Diverted","AirTime","ActualElapsedTime","Distance"]
def one(ym):
    y,m=ym; o=f"{OUT}/{y}_{m:02d}.parquet"
    if os.path.exists(o): return ym,"var"
    z=f"{TMP}/{y}_{m}.zip"
    for k in range(3):
        subprocess.run(["curl","-sSLk","-m","600","-A","Mozilla/5.0","-o",z,f"{B}{y}_{m}.zip"])
        try:
            with zipfile.ZipFile(z) as f:
                n=[x for x in f.namelist() if x.endswith(".csv")][0]; d=pd.read_csv(f.open(n),usecols=C,low_memory=False,encoding="latin-1")
            break
        except Exception as e: err=str(e); d=None
    if d is None: return ym,"HATA "+err
    tot=len(d); bos=int(d.Tail_Number.isna().sum()); d["fl"]=1-d.Cancelled.fillna(0)
    g=d[d.Tail_Number.notna()].groupby(["Year","Month","Reporting_Airline","Tail_Number"]).agg(sched=("fl","size"),flights=("fl","sum"),diverted=("Diverted","sum"),air_min=("AirTime","sum"),block_min=("ActualElapsedTime","sum"),miles=("Distance","sum")).reset_index()
    g.to_parquet(o,index=False); os.remove(z); return ym,f"{tot} satir, tescilsiz {bos}"
yms=[(y,m) for y in range(2020,2027) for m in range(1,13) if (y,m)<=(2026,9)]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one,yms): print(*r,flush=True)
