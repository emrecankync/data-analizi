# T-100 Segment (US Carriers Only) yillik indirme + ucak tipi sozlugu
import sys,re,subprocess,html,os,urllib.parse as U,zipfile
OUT,TMP=sys.argv[1],sys.argv[2]; URL="https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=GDM&QO_fu146_anzr=Nv4%20Pn44vr45"
J=TMP+"/cj3.txt"; cu=["curl","-sSLk","-m","280","-A","Mozilla/5.0","-c",J,"-b",J]
s=subprocess.run(cu+[URL],capture_output=True).stdout.decode("utf-8","replace")
hid={k:html.unescape(v) for k,v in re.findall(r'<input type="hidden" name="([^"]+)"[^>]*value="([^"]*)"',s)}
print(sorted(set(re.findall(r'Download_Lookup[^"]*',s)))[:60])
box="DEPARTURES_SCHEDULED DEPARTURES_PERFORMED RAMP_TO_RAMP AIR_TIME UNIQUE_CARRIER CARRIER ORIGIN_COUNTRY DEST_COUNTRY AIRCRAFT_GROUP AIRCRAFT_TYPE AIRCRAFT_CONFIG YEAR MONTH CLASS DATA_SOURCE".split()
for y in range(2020,2027):
    o=f"{OUT}/t100_{y}.zip"
    if os.path.exists(o): continue
    f=dict(hid); f.update({b:"on" for b in box}); f.update(chkDownloadZip="on",chkshowNull="on",cboGeography="All",cboYear=str(y),cboPeriod="All",btnDownload="Download",__EVENTTARGET="",__EVENTARGUMENT="")
    p=TMP+"/post3.txt"; open(p,"w").write(U.urlencode(f))
    subprocess.run(cu+["-e",URL,"-H","Content-Type: application/x-www-form-urlencoded","--data-binary","@"+p,"-o",o,URL])
    try:
        z=zipfile.ZipFile(o); n=[x for x in z.namelist() if x.endswith(".csv")][0]; L=z.open(n).read().decode("latin-1").splitlines(); print(y,n,len(L),L[0],L[1],flush=True)
    except Exception as e: print(y,"HATA",e,open(o,"rb").read(150)); os.remove(o)
for u in ["Y_NVePeNSg_glcR","Y_NVePeNSg_glcRf"]:
    q=subprocess.run(cu+[f"https://www.transtats.bts.gov/Download_Lookup.asp?Y11x72={u}"],capture_output=True).stdout
    if b"737" in q: open(OUT+"/t100_tip.csv","wb").write(q); print("sozluk",u,len(q)); break
