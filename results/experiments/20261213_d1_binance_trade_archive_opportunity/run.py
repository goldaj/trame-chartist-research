from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,re,hashlib,sys,numpy as np
def run(ref,folder):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=(z[k] for k in ("t","y","additive","prior"))
    assert len(t)==1826 and (t%86400==0).all() and (np.diff(t)==86400).all() and t.max()<1640995200
    files=sorted(Path(folder).glob("BTCUSDT-aggTrades-2019-??-??.zip"))
    days=[re.fullmatch(r"BTCUSDT-aggTrades-(2019-\d\d-\d\d)\.zip",f.name).group(1) for f in files]
    assert len(days)==len(set(days))==46 and all(f.stat().st_size>0 for f in files)
    d=[datetime.fromisoformat(x).replace(tzinfo=timezone.utc) for x in days]
    seconds=86400
    C=np.isin(t[:,None]-np.arange(3)[None,:]*seconds,[int(x.timestamp())+2*seconds for x in d])
    assert np.all(C.sum(0)==46)
    b=q>p;y=y.astype(bool);g=b==y
    w=100*np.where(y,.5/y.sum(),.5/(~y).sum());base=float(w@g)
    def score(a):
        e=a&~g
        fmt=lambda b: [int((b&(y==k)).sum()) for k in (0,1)]
        return dict(n=int(a.sum()),origins=fmt(a),errors=fmt(e),oracle_pct=base+float(w@e))
    print(json.dumps(dict(n=len(t),base=base,report_dates=len(days),
             manifest_sha256=hashlib.sha256(("\n".join(days)+"\n").encode()).hexdigest(),
             dows=dict(sorted(Counter(x.strftime("%a") for x in d).items())),
             months=dict(sorted(Counter(x[5:7] for x in days).items())),
             immediate=score(C[:,0]),plus1=score(C[:,1]),plus2=score(C[:,2]),union=score(C.any(1))),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
