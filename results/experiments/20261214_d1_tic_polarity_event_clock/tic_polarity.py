from datetime import datetime, timezone
from pathlib import Path
import hashlib,json,numpy as np,sys

SOURCE_SHA="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
DAY=86400
PUBLICATIONS=(("2020-04-16",1,-1),("2020-05-16",-1,1),("2020-06-16",-1,1))

def utc(d):
    return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())

def run(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==SOURCE_SHA
    with np.load(path,allow_pickle=False) as f:
        t=f["t"].astype("int64")
        assert len(t)==1826 and t.max()<utc("2022-01-01") and np.all(t%DAY==0)
        origin=t-DAY
        y=f["y"].astype(bool)
        q=f["additive"]>f["prior"]
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w@(q==y))
    out={"global_twin":base,"n_global":len(t),"cases":{}}
    for days in (1,7):
        for offset in (0,-7,7):
            arms=np.zeros((2,len(t)),dtype=np.int8)
            mask=np.zeros(len(t),dtype=bool)
            by_event=[]
            for d,ls,ts in PUBLICATIONS:
                a=utc(d)+DAY*offset
                m=(origin>=a)&(origin<a+days*DAY)
                assert m.sum()==days and not (mask&m).any()
                mask|=m
                arms[:,m]=np.array([ls,ts])[:,None]
                by_event.append(int((m & (q!=y)).sum()))
            assert (arms[0,mask]==-arms[1,mask]).all()
            row={"n":int(mask.sum()),"twin_errors":int(sum(by_event)),
                 "oracle":base+float(w@(mask&(q!=y)))}
            for k,v in zip(("long","total"),arms):
                p=np.where(mask,v>0,q)
                repair=(p==y)&(q!=y)
                harm=(p!=y)&(q==y)
                row[k]={"ba":float(w@(p==y)),
                        "repairs":int(repair.sum()),"harms":int(harm.sum())}
            out["cases"][f"{days}:{offset}"]=row
    return out

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
