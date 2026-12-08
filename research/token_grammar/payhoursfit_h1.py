"""First guarded H1 pilot of hourly wages vs the wage-times-hours product."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.creditstate_d1 import apply,check as check_apply
PROTOCOL="6fb1fab80aa9ff521715085f049d1753bd4e31aa"
def design(o,events,z,m):
    i=np.searchsorted(events,o,"right")-1
    j=np.maximum(i,1);a=(o-events[j])/(48*tr.H1);ok=(i>=1)&(a>=0)&(a<1)
    margin=np.c_[a,m];w,h=z[j].T;old=z[j-1,1]
    obs=dict(cross=np.c_[margin,h,h*m],weekly=np.c_[margin,h],
        hourly_cross=np.c_[margin,w,w*m],hourly=np.c_[margin,w],stale=np.c_[margin,old,old*m],clock=margin)
    return {k:np.where(ok[:,None],v,0) for k,v in obs.items()},ok,i
def check():
    check_apply();h=tr.H1;events=np.array([14,94,174])*h;z=np.arange(6).reshape(3,2)
    o=np.array([94*h-1,94*h,142*h-1,142*h])
    a,ok,i=design(o,events,z,np.ones(4));np.testing.assert_equal(ok,[False,True,True,False])
    z[2]*=10;b,q,j=design(o,events,z,np.ones(4))
    np.testing.assert_equal(ok,q)
    for k in a:np.testing.assert_equal(a[k],b[k])
def run(out):
    check();root=Path(".");raw=(root/"exotic504/a/metrics.json").read_bytes()
    d=json.loads(raw);assert not d["btc_fit"] and len(d["rows"])==56
    pairs=[(datetime.fromisoformat(v["gate"]).timestamp(),v["wage_pct"],v["weekly_pct"])
           for k,v in sorted(d["rows"].items()) if k not in d["correction_markers"]]
    e=np.array(pairs);events=(e[:,0].astype(int)//tr.H1+2)*tr.H1
    assert np.all(np.diff(events)>48*tr.H1) and len(events)==54
    z=np.clip(e[:,1:],-2,2)/2
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    obs,ok,ix=design(t-tr.H1,events,z,10*(q-p))
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or np.unique(ix[train]).size<15 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=apply(v,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=sha256(raw).hexdigest(),reference_sha256=ref,
      source_editions=len(events),coverage=int(ok.sum()),adjustable=int(adj.sum()),
      adjusted_days=int(np.unique((t[adj]-tr.H1)//tr.DAY).size),adjusted_editions=int(np.unique(ix[adj]).size),
      wage_weekly_direction_diff_editions=int(((z[:,0]*z[:,1]<0)[np.unique(ix[adj])]).sum()),
      decisions_weekly_vs_hourly_cross=int(((pred["cross"]>p)!=(pred["hourly_cross"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
