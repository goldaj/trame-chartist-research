"""H1-627: calendar interactions in weeks of transatlantic DST disagreement."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1dff71a3960f3468b9cd2572e37bfbbed9c2fdcb"
def gate(o):
    from datetime import datetime,timezone
    from zoneinfo import ZoneInfo
    a,b=ZoneInfo("Europe/Paris"),ZoneInfo("America/New_York")
    z=[]
    for h in o:
        d=datetime.fromtimestamp(int(h),timezone.utc)
        k=(d.astimezone(a).utcoffset()-d.astimezone(b).utcoffset()).total_seconds()
        z.append(d.weekday()<5 and k!=6*3600)
    return np.array(z,dtype=bool)
def encode(x,o):
    body=np.round(x[:,:,3]-x[:,:,0],12)
    a=abs(body)
    rate=body.sum(1)/np.maximum(a.sum(1),1e-14)
    rank=np.sign(a[:,-1,None]-a[:,:-1]).mean(1)
    sg=np.sign(body[:,-4:]).mean(1)
    phase=2*np.pi*(o%tr.DAY)/tr.DAY
    z=np.c_[np.sin(phase),np.cos(phase),rate,rank,sg]
    g=gate(o);r=gate(o-7*tr.DAY)
    m=np.c_[z,g,r]
    return m,z*g[:,None],z*r[:,None],g,r
def check():
    from datetime import datetime,timezone
    o=np.array([int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
       for d in ("2019-02-11","2019-03-11","2019-04-01","2019-03-16")])
    assert gate(o).tolist()==[False,True,False,False]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f,o),encode(g,o)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,g,s=encode(x,t-tr.H1)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      active=int((g&adj).sum()),stale_active=int((s&adj).sum()),mask_disagree=int(((g!=s)&adj).sum()),
      zoneinfo_pins={k:sha256((Path('/usr/share/zoneinfo')/k).read_bytes()).hexdigest() for k in ('Europe/Paris','America/New_York')},
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
