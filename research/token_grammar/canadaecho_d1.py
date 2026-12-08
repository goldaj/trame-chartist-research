"""D1-442: explore a long-lived policy echo."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="eba58f448f99df295d184b8197e4de32194404db"
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo
CACHE=Path("daily434/private/rates.json")
def events():
    data=json.loads(CACHE.read_text())
    rows=[(date.fromisoformat(x["d"]),float(x["V39079"]["v"])) for x in data["observations"] if x.get("V39079",{}).get("v") is not None]
    assert all(x[0]<y[0] for x,y in zip(rows,rows[1:]))
    z=[(int(datetime.combine(d+timedelta(days=4),time(),ZoneInfo("America/Toronto")).timestamp()),q-k)
       for (_,k),(d,q) in zip(rows,rows[1:]) if q!=k]
    assert len(z)==8
    return np.array(z,float)
def encode(t,z):
    age=t[:,None]-z[None,:,0];valid=(age>=0)&(age<90*tr.DAY)
    return np.tanh((valid*z[None,:,1]).sum(1)/.25),valid
def check():
    t=np.array([9,10,10+90*tr.DAY-1,10+90*tr.DAY])
    z=np.array([[10,.25],[t[-1]+1,-.25]])
    a,v=encode(t,z)
    np.testing.assert_equal(v[:,0],[False,True,True,False])
    np.testing.assert_equal(a,encode(t,z[:1])[0])
    assert not v[:,1].any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);origin=t-tr.DAY
    a,ok=source(ht,hx,origin-2*tr.H1)
    m=np.sign(np.round(a[:,:,3]-a[:,:,0],12)).reshape(-1,4,4).mean(2)
    z=events();p0,g=encode(origin,z);p1,g1=encode(origin-30*tr.DAY,z)
    obs=dict(cross=np.c_[m,p0,m*p0[:,None]],lag=np.c_[m,p1,m*p1[:,None]],
             additive=np.c_[m,p0],macro=p0[:,None],price=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cache_sha256=sha256(CACHE.read_bytes()).hexdigest(),
      active_days=int((p0[adj]!=0).sum()),active_days_lag=int((p1[adj]!=0).sum()),
      active_event_count=int(g[adj].any(0).sum()),
      decisions_vs_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
