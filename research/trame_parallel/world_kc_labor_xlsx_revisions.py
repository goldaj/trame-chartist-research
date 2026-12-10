from datetime import datetime
from pathlib import Path
from hashlib import sha256
from io import BytesIO
from statistics import median
import json,sys,openpyxl

def parse(path):
    b=Path(path).read_bytes()
    w=openpyxl.load_workbook(BytesIO(b),read_only=True,data_only=True)
    s=w["Sheet1"]; out={}; nonfirst=[]
    for t,x,y in s.values:
        if not isinstance(t,datetime) or not all(isinstance(z,(int,float)) for z in (x,y)):continue
        k=t.strftime("%Y-%m")
        assert k not in out
        out[k]=(x,y)
        if t.day!=1 and "2013-01"<=k<="2016-11":nonfirst.append(t.date().isoformat())
    return out,sha256(b).hexdigest(),nonfirst
a,ha,da=parse(sys.argv[1]);b,hb,db=parse(sys.argv[2])
keys=sorted(k for k in a.keys()&b.keys() if "2013-01"<=k<="2016-11")
def summarize(i):
    y=[(k,a[k][i],b[k][i]) for k in keys]
    z=[abs(u-v) for k,u,v in y]
    return dict(n=len(y),median_abs_delta=median(z),max_abs_delta=max(z),sign_flip_months=[k for k,u,v in y if u*v<0])
print(json.dumps(dict(old_sha=ha,new_sha=hb,rows=[len(a),len(b)],last=[max(a),max(b)],nonfirst=[da,db],matched=len(keys),level=summarize(0),momentum=summarize(1)),sort_keys=True,indent=2))
