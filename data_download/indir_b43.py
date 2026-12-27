# Try to download yearly Schedule B-43 aircraft inventory through the TranStats form
import sys,re,subprocess,html,os,urllib.parse as U,zipfile
OUT,TMP=sys.argv[1],sys.argv[2]; URL="https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=GEH&QO_fu146_anzr=Nv4%20Pn44vr4%20Sv0n0pvny"
J=TMP+"/cj.txt"; cu=["curl","-sSLk","-m","180","-A","Mozilla/5.0","-c",J,"-b",J]
s=subprocess.run(cu+[URL],capture_output=True).stdout.decode("utf-8","replace")
t=re.sub(r"<[^>]+>"," ",re.sub(r"<script.*?</script>"," ",s,flags=re.S)); i=t.find("Database"); print("BASLIK",re.findall(r"B-43[^<]{0,60}",s)[:3])
hid={k:html.unescape(v) for k,v in re.findall(r'<input type="hidden" name="([^"]+)"[^>]*value="([^"]*)"',s)}
box=re.findall(r'<input[^>]*type="checkbox"[^>]*name="([^"]+)"',s); print("kutular",box); print("yillar",re.findall(r'<option[^>]*value="(20\d\d)"',s))
print("secimler",re.findall(r'<select[^>]*name="([^"]+)"',s))
for y in range(2019,2027):
    f=dict(hid); f.update({b:"on" for b in box if not re.search("chkAll|Doc",b)}); f.update(chkshowNull="on",cboGeography="All",cboYear=str(y),cboPeriod="All",btnDownload="Download"); f["__EVENTTARGET"]="";f["__EVENTARGUMENT"]=""
    p=TMP+"/post.txt"; open(p,"w").write(U.urlencode(f)); o=f"{OUT}/b43_{y}.zip"
    subprocess.run(cu+["-e",URL,"-H","Content-Type: application/x-www-form-urlencoded","--data-binary","@"+p,"-o",o,URL])
    try:
        z=zipfile.ZipFile(o); n=z.namelist(); L=z.open([x for x in n if x.endswith(".csv")][0]).read().decode("latin-1").splitlines(); print(y,n,len(L)); print(L[0]); print(L[1] if len(L)>1 else "")
    except Exception as e: print(y,"HATA",e,open(o,"rb").read(200) if os.path.exists(o) else ""); os.path.exists(o) and os.remove(o)
