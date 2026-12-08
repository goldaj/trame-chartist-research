"""H1-534: prediction from newly identifiable first-touch order."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="ab36cde2d2168fc12b3685f9d05739f619e0ccf5"
import csv
GRID=Path("exotic533/a/private_tokens.csv")
SGN={"up":1,"down":-1,"none":0,"ambiguous":0}
def suffix(rows):
    prev={};out={};last=-1
    for r in rows:
        t=int(r["hour_end"]);assert last<t;last=t
        coarse=r["coarse"];actual=SGN[r["minute_ohlc"]];age=int(r["first_minute"])
        mask=int(coarse=="ambiguous" and actual!=0)
        if mask:
            group=age//15
            out[t]=(SGN[coarse],1,1,(age+1)/60,actual,SGN[r["minute_close"]],prev.get(group,0))
            prev[group]=actual
        else:out[t]=(SGN[coarse],int(coarse=="ambiguous"),0,0,0,0,0)
    return out
def check():
    f=lambda t,d:dict(hour_end=str(t),coarse="ambiguous",minute_ohlc=d,first_minute="3",minute_close=d)
    a=[f(1,"up"),f(2,"down")]
    s=suffix(a);assert s[1][-1]==0 and s[2][-1]==1
    assert suffix(a+[f(3,"up")])[2]==s[2]
    assert suffix(a+[f(3,"up")])[3][-1]==-1
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    grid_sha=sha256(GRID.read_bytes()).hexdigest()
    assert grid_sha==json.loads(GRID.with_name("metrics.json").read_text())["private_tokens_sha256"]
    with GRID.open() as f:g=suffix(csv.DictReader(f))
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    j=np.minimum(np.searchsorted(ht,end),len(ht)-1)
    op,hi,lo,cl,_=np.log(np.maximum(hx[j],1e-14)).T
    span=np.maximum(hi-lo,1e-14)
    z=np.array([g.get(k,(0,)*7) for k in end]);ok=(ht[j]==end)&np.array([k in g for k in end])
    m=np.c_[(cl-op)/span,2*(cl-lo)/span-1,z[:,:2]]
    ma=np.c_[m,z[:,2:4]]
    obs=dict(cross=np.c_[ma,z[:,4]],close=np.c_[ma,z[:,5]],agewitness=np.c_[ma,z[:,6]],mask=ma,margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      grid_sha256=grid_sha,resolved_adjusted=int(z[adj,2].sum()),
      witness_opposite=int(((z[:,4]*z[:,6]<0)&adj).sum()),
      decisions_vs_mask={k:int((((pred["cross"]>p)!=(pred["mask"]>p))&k0).sum())
                         for k,k0 in (("inside",z[:,2]>0),("outside",z[:,2]==0))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
