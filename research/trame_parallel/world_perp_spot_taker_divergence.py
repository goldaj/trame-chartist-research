"""Matched spot versus perpetual taker-initiated imbalance, pinned calendar."""
import json,sys,numpy as np,csv,io,zipfile
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import URLError
from datetime import datetime,timezone
MONTHS=("2020-01","2021-11")
BASE="https://data.binance.vision/data/futures/um/monthly/klines/BTCUSDT/1h/"
def fetch(url,cap):
    req=Request(url,headers={"User-Agent":"TRAME research public data"})
    with urlopen(req,timeout=10) as r:
        assert r.status==200 and r.geturl()==url
        payload=r.read(cap+1);assert len(payload)<=cap
    return payload
def load(root,mo):
    p=root/f"BTCUSDT-1h-{mo}.zip"
    tag=p.with_suffix(".zip.CHECKSUM")
    b=p.read_bytes()
    sig=sha256(b).hexdigest()
    assert sig==tag.read_text().split()[0]
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        assert len(z.namelist())==1
        cr=csv.reader(z.read(z.namelist()[0]).decode().splitlines())
        a=[r for r in cr if r and r[0].isdigit()]
    q=np.array(a,float)
    assert q.shape[1]==12
    t=q[:,0].astype(np.int64)
    year,mon=map(int,mo.split("-")); first=int(datetime(year,mon,1,tzinfo=timezone.utc).timestamp())*1000
    last=int(datetime(year+(mon==12),mon%12+1,1,tzinfo=timezone.utc).timestamp())*1000
    assert (t>=first).all() and (t<last).all()
    g=(t%3600000==0)&(q[:,6]==t+3599999)&(q[:,5]>0)&(q[:,9]>=0)&(q[:,9]<=q[:,5])
    assert (np.diff(t)>0).all()
    v=2*q[g,9]/q[g,5]-1
    return dict(n=int(g.sum()),sha256=sig,rejected=int((~g).sum())),dict(zip(t[g],v))
def run(spot,perp,do_fetch):
    perp.mkdir(exist_ok=True)
    stats={}
    for mo in MONTHS:
        path=perp/f"BTCUSDT-1h-{mo}.zip"; tag=path.with_suffix(".zip.CHECKSUM")
        if do_fetch and not(path.exists() and tag.exists()):
            try:
                raw,sign=fetch(BASE+path.name,120000),fetch(BASE+tag.name,2000)
                assert sha256(raw).hexdigest()==sign.decode().split()[0]
                path.write_bytes(raw);tag.write_bytes(sign)
            except URLError as e:
                stats[mo]={"official_source_error":str(e.reason),"status":getattr(e,"code",None)};continue
        if not(path.exists() and tag.exists()):stats[mo]={"source_unavailable":True};continue
        a,A=load(spot,mo);b,B=load(perp,mo)
        T=sorted(set(A)&set(B))
        x=np.array([A[u] for u in T]);y=np.array([B[u] for u in T])
        g=lambda v:(v>.05).astype(int)-(v<-.05).astype(int)
        q,r=g(x),g(y)
        stats[mo]=dict(spot=a,perpetual=b,matched=len(T),symbol_diff=int((q!=r).sum()),opposite=int((q*r<0).sum()),
            pearson=float(np.corrcoef(x,y)[0,1]),abs_delta_median=float(np.median(np.abs(x-y))))
    return stats
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2]),"--fetch" in sys.argv),sort_keys=True,indent=2))
