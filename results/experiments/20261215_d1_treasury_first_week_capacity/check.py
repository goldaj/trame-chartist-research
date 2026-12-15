from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from hashlib import sha256, sha1
import json, sys, math, numpy as np
D=86400
BLOB="eb271b2d98a362b2dc926fca1e9a49cea618aed3"
PIN="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
def ep(s):
    return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def encode(d):
    x=d["fields"]
    rel=int(datetime.fromisoformat(x["AuctionDate"]+"T"+x["ReleaseTime"]).replace(tzinfo=ZoneInfo("America/New_York")).timestamp())
    out=(rel//D+1)*D
    assert 0<out-rel<D
    return out
def main():
    raw=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==BLOB
    ev=np.sort([encode(d) for d in json.loads(raw).values()])
    assert len(ev)==12 and np.min(np.diff(ev))>=21*D
    p=Path(sys.argv[2]); assert sha256(p.read_bytes()).hexdigest()==PIN
    with np.load(p) as z:
        a=z["t"]; m=(a>=ep("2021-01-01"))&(a<ep("2022-01-01"))
        t=a[m];y=z["y"][m].astype(bool)
        q=z["additive"][m]; prior=z["prior"][m]
    assert len(t)==365 and np.all(t%D==0) and np.all(np.diff(t)==D)
    assert np.isfinite(q).all() and np.isfinite(prior).all()
    origin=t-D; err=(q>prior)!=y
    mo=t.astype("datetime64[s]").astype("datetime64[M]")
    m=np.asarray([mo==i for i in np.unique(mo)])
    cm=np.stack([m&y,m&~y],axis=1)
    weights=cm.sum(-1); den=weights.sum(0)
    j=np.random.default_rng(20261215).integers(12,size=(2000,12));bd=weights[j].sum(1)
    base=1-float(.5*np.sum((cm&err).sum(axis=(0,2))/den))
    out={"n":len(t),"class_n":den.tolist(),"twin_ba_pct":100*base,"index_blob":BLOB,"pin":PIN,"seed":20261215,"event_count":len(ev),"windows":{}}
    for days in (1,3,7):
        grid=np.arange(days)*D+ev[:,None]
        # Three equally sized supports, all available on this calendar.
        masks=[np.isin(origin,grid+offset*D) for offset in (0,-7,7)]
        assert all(sum(k)==12*days for k in masks)
        assert np.all(np.sum(masks,axis=0)<=1)
        vals=[]
        for k in masks:
            n=(cm&k).sum(-1);c=(cm&k&err).sum(-1)
            p0=50*np.sum(c.sum(0)/den);bdl=50*np.sum(c[j].sum(1)/bd,axis=1)
            ceiling=100*base+float(p0)
            vals.append(dict(days=int(k.sum()),errors=int(c.sum()),optimistic_gain_points=float(50*np.sum(n.sum(0)/den)),perfect_repair_gain_points=float(p0),perfect_ba_pct=ceiling,min_additional_errors_needed_for_60=max(0,math.ceil((60-ceiling)*den.min()/50)),bootstrap_p05_p95_points=np.quantile(bdl,[.05,.95]).tolist()))
        out["windows"][days]=dict(zip(("release","calendar_minus_7d","calendar_plus_7d"),vals))
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
