from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from hashlib import sha1,sha256
import json,sys,numpy as np
H=3600
INDEX_BLOB="eb271b2d98a362b2dc926fca1e9a49cea618aed3"
CUT_SHA="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
def ep(s):
    return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def encode(d):
    x=d["fields"]
    rel=datetime.fromisoformat(x["AuctionDate"]+"T"+x["ReleaseTime"]).replace(tzinfo=ZoneInfo("America/New_York"))
    prev=int(rel.timestamp())//H*H
    assert prev < rel.timestamp() < prev+H
    return prev+H
def main():
    raw=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==INDEX_BLOB
    ev=np.sort([encode(d) for d in json.loads(raw).values()])
    assert len(ev)==12 and np.min(np.diff(ev))>14*24*H
    p=Path(sys.argv[2]); assert sha256(p.read_bytes()).hexdigest()==CUT_SHA
    with np.load(p) as z:
        raw_t=z["t"]; m=(raw_t>=ep("2021-01-01")+H)&(raw_t<ep("2022-01-01"));t=raw_t[m];y=z["y"][m].astype(bool)
        q=z["cut"][m]; prior=z["prior"][m]
    assert np.isfinite(q).all() and np.isfinite(prior).all()
    assert len(t)==8759 and np.all(np.diff(t)==H)
    origin=t-H; err=(q>prior)!=y
    mo=origin.astype('datetime64[s]').astype('datetime64[M]')
    m=np.asarray([mo==i for i in np.unique(mo)])
    cm=np.c_[m&y,m&~y].reshape(12,2,-1)
    weights=cm.sum(-1); den=weights.sum(0)
    rng=np.random.default_rng(20261215);j=rng.integers(12,size=(2000,12));bd=weights[j].sum(1)
    base=1-float(.5*np.sum((cm&err).sum(axis=(0,2))/den))
    out={"n":len(t),"class_n":den.tolist(),"cut_ba_pct":100*base,"index_blob":INDEX_BLOB,"pin":CUT_SHA,"seed":20261215,"event_count":len(ev),"windows":{}}
    for hours in (1,3,6,24):
        masks=[np.any((origin[:,None]>=e)&(origin[:,None]<e+hours*H),axis=1) for e in (ev,ev+7*24*H)]
        assert not np.any(masks[0]&masks[1]) and all(sum(k)==12*hours for k in masks)
        vals=[]
        for k in masks:
            n=(cm&k).sum(-1);c=(cm&k&err).sum(-1)
            p0=50*np.sum(c.sum(0)/den);bdl=50*np.sum(c[j].sum(1)/bd,axis=1)
            vals.append(dict(hours=int(k.sum()),errors=int(c.sum()),optimistic_gain_points=float(50*np.sum(n.sum(0)/den)),perfect_repair_gain_points=float(p0),perfect_ba_pct=100*base+float(p0),bootstrap_p05_p95_points=np.quantile(bdl,[.05,.95]).tolist()))
        out["windows"][hours]={"release":vals[0],"calendar_plus_7d":vals[1]}
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
