import sys,json,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
from decimal import Decimal
from datetime import date
H={"2013":"df848ea5300a3dc60a52807168200632c2d956d89f8d1a3d62367206b60dd131","2018":"c96dd5b47d4c8accdcf907fee9c95a2073e04966aa299f5e60bfe278347a7fe3"}
def read(root,y):
    raw=(Path(root)/(y+".xml")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[y]
    out={}
    for e in ET.fromstring(raw).iter():
        if not e.tag.endswith("}entry"):continue
        p=next(v for v in e.iter() if v.tag.endswith("}properties"));d={v.tag.split("}")[-1]:v.text for v in p};day=d["NEW_DATE"][:10];assert day[:4]==y and day not in out
        v=[Decimal(d[k])*100 for k in ("TC_5YEAR","TC_7YEAR","TC_10YEAR")];assert all(k==int(k) for k in v);out[day]=[int(k) for k in v]
    return out
def sign(x):return (x>0)-(x<0)
def run(root):
    a=read(root,"2013");b=read(root,"2018")
    d="2013-01-22";om="2018-09-17";assert d in a and om in b
    ds=sorted(a);i=ds.index(d);assert 0<i<len(ds)-1
    original=-103;corrected=-104 # official H.15 correction table; points of base
    archive=a[d][1];co=[a[ds[j]].copy() for j in (i-1,i,i+1)];old=[v.copy() for v in co];co[1][1]=corrected;old[1][1]=original
    def tokens(r):
        r7=[r[j+1][1]-r[j][1] for j in (0,1)];p=[v[2]-v[1] for v in r];dp=[p[j+1]-p[j] for j in (0,1)]
        return {"r7_ternary":[sign(x) for x in r7],"r7_binary":[int(x>0) for x in r7],"slope_ternary":[sign(p[1])],"slope_binary":[int(p[1]>0)],"delta_slope_ternary":[sign(x) for x in dp],"delta_slope_binary":[int(x>0) for x in dp]}
    t0=tokens(old);t1=tokens(co);diff={k:sum(v!=w for v,w in zip(t0[k],t1[k])) for k in t0};return {"fixtures":"PASS","source_sha256":H,"revision_date":d,"archive_matches_corrected":archive==corrected,"archive_matches_original":archive==original,"changes_compared":diff,"omission_date":om,"treasury_fields_present":len(b[om]),"first_release_proven":False,"btc_fit":False}
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
