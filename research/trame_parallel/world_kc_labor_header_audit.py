from datetime import datetime
from io import BytesIO
from pathlib import Path
from openpyxl import load_workbook
import re,json,collections,sys
def tag(s):return re.sub(r"\s+"," ",s.strip().lower()) if isinstance(s,str) else ""
def read(path):
    w=load_workbook(BytesIO(path.read_bytes()),read_only=True,data_only=True)
    s=w.worksheets[0]; found=None; maxrow=None; top=""
    for r in s.values:
        t=[tag(v) for v in r]
        if found is None:
            if not t or t[0]!="date":continue
            lev=[i for i,v in enumerate(t) if v in ("level of activity","level of activity indicator")]
            mom=[i for i,v in enumerate(t) if v in ("momentum","momentum indicator")]
            if len(lev)!=1 or len(mom)!=1: return dict(date=path.name,issue="unresolved header",header=t[:10])
            found=(lev[0],mom[0]);continue
        d=r[0]
        if isinstance(d,str) and re.fullmatch(r"\d{4}:\d{2}",d):d=datetime.strptime(d,"%Y:%m")
        if not isinstance(d,datetime):continue
        if not all(isinstance(r[i],(int,float)) for i in found):continue
        day=d.strftime("%Y-%m")
        if day>top:top=day;maxrow=r
    if not top:return dict(date=path.name,issue="no matching first worksheet header")
    a,b=found
    return dict(date=path.name,latest=top,activity_column=a+1,momentum_column=b+1,
        positional_activity=maxrow[1],positional_momentum=maxrow[2],activity=maxrow[a],momentum=maxrow[b])
if __name__=="__main__":
    root=Path(sys.argv[1])
    paths=sorted(p for p in root.glob("world_kc_labor_*_vintages/sources/*") if "2015-01"<=p.name<"2017-07")
    assert len(paths)==30
    rows=[read(p) for p in paths]
    flagged=[z for z in rows if "issue" in z or z["activity"]!=z["positional_activity"] or z["momentum"]!=z["positional_momentum"]]
    print(json.dumps(dict(files=len(rows),columns=dict(collections.Counter(str((z.get("activity_column"),z.get("momentum_column"))) for z in rows)),flagged=flagged),sort_keys=True,indent=2))
