"""One-day simulated ECB publication pulse with weekday-matched delayed controls."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="caa021e128f68770f2200b06fbc83177e0db9d89"

def stamp(d):
    return int(np.datetime64(d[:10],"D").astype(np.int64))*tr.DAY

def pulses(origin,events,delay_days=0):
    return np.isin(origin,events+delay_days*tr.DAY)

def correction(a,week,r,train):
    active=np.flatnonzero(train&a)
    if len(active)<8: return 0.
    by_week={w:r[train&~a&(week==w)] for w in set(week[active])}
    if not all(len(v)>=8 for v in by_week.values()): return 0.
    a_week=np.array([by_week[w].mean() for w in week[active]])
    return float((r[active]-a_week).sum()/(len(active)+20))

def check():
    origins=np.arange(80)*tr.DAY
    e=np.arange(1,72,7)*tr.DAY
    a=pulses(origins,e)
    assert a.sum()==11 and not a[0] and a[1]
    assert np.array_equal(np.flatnonzero(pulses(origins,e,7))[:5]%7,np.flatnonzero(a)[:5]%7)
    train=np.arange(len(a))<70
    q=np.where(a,.2,0.)
    v=correction(a,np.arange(len(a))%7,q,train)
    assert v==0. # no eligible, weekday-matched controls in this fixture
    e=np.arange(1,141,14)*tr.DAY; origins=np.arange(160)*tr.DAY; a=pulses(origins,e)
    week=np.arange(len(a))%7; train=np.arange(len(a))<145; r=(week==1)*.1+a*.2
    v=correction(a,week,r,train)
    assert v>0
    r[~train]=1
    assert correction(a,week,r,train)==v
    assert stamp("2020-03-20T00:00Z")-stamp("2020-03-18")==2*tr.DAY

def run(register,out):
    check(); raw=register.read_bytes(); doc=json.loads(raw)
    ev=np.array([stamp(v["first_simulated_origin"]) for v in doc["events"] if v["kind"]=="regular"])
    assert len(ev)==len(set(ev))==40 and max(ev)<tr.END
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive")); origin=t-tr.DAY
    assert len(t)==1826 and t.max()<tr.END
    assert np.all(origin%tr.DAY==0)
    week=(origin//tr.DAY+3)%7
    registry=dict(cross=pulses(origin,ev),week1=pulses(origin,ev,7),week2=pulses(origin,ev,14))
    pred={k:q.copy() for k in ("base",*registry)}
    adj={k:np.zeros(len(t),bool) for k in registry}; mo=tr.month(t); r=y-q
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(np.int64))
        train=t<start-20*tr.DAY
        if train.sum()<90: continue
        for k,events in registry.items():
            delta=correction(events,week,r,train)
            on=events&(mo==m)
            if delta==0: continue
            adj[k]|=on
            pred[k][on]=np.clip(q[on]+delta,0,1)
    assert all(np.array_equal(v[~adj[k]],q[~adj[k]]) for k,v in pred.items() if k!="base")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      register_sha256=sha256(raw).hexdigest(),reference_sha256=ref,
      available={k:int(v.sum()) for k,v in registry.items()},
      adjusted={k:int(v.sum()) for k,v in adj.items()},
      overlap_with_real={k:int((v&registry["cross"]).sum()) for k,v in registry.items() if k!="cross"},
      implemented_weekdays={k:{str(i):int((v&(week==i)).sum()) for i in np.unique(week[v])} for k,v in registry.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]),Path(sys.argv[2]))
