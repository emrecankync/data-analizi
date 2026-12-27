import sys, pandas as pd
src, out = sys.argv[1], sys.argv[2]
def rd(n):
    import csv
    with open(f"{src}/{n}.txt", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    hdr = rows[0]; k = len(hdr); fixed = 0; out = []
    for r in rows[1:]:
        if len(r) == k + 1 and n == "DEREG":   # tek satirda tirnaksiz virgul (CITY-PHYSICAL 'NASSAU, NP')
            r = r[:25] + [r[25] + "," + r[26]] + r[27:]; fixed += 1
        assert len(r) == k, (n, len(r), r[:2])
        out.append(r)
    print(n, "satir", len(out), "onarilan", fixed)
    d = pd.DataFrame(out, columns=hdr)
    d.columns = [c.strip() for c in d.columns]
    d = d.loc[:, [c for c in d.columns if c != "" and not c.startswith("Unnamed")]]
    for c in d.columns: d[c] = d[c].str.strip()
    return d
ref = rd("ACFTREF").rename(columns={"CODE": "MFR MDL CODE"})
ref = ref[["MFR MDL CODE","MFR","MODEL","TYPE-ACFT","TYPE-ENG","NO-ENG","NO-SEATS","AC-WEIGHT"]].rename(columns={"MFR":"MFR_NAME","MODEL":"MODEL_NAME"})
for n, key in (("MASTER","MFR MDL CODE"),("DEREG","MFR-MDL-CODE")):
    d = rd(n)
    print(n, d.shape, list(d.columns))
    r = ref.rename(columns={"MFR MDL CODE": key})
    m = d.merge(r, on=key, how="left", validate="m:1")
    print(" unmatched ref:", m.MFR_NAME.isna().sum())
    for c in m.columns:
        if "DATE" in c and c != "EXPIRATION DATE" or c in ("EXPIRATION DATE",):
            m[c+"_dt"] = pd.to_datetime(m[c].replace("", None), format="%Y%m%d", errors="coerce")
    m.to_parquet(f"{out}/{n.lower()}.parquet", index=False)
