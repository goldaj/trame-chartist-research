"""Simultaneous descriptive bounds on a fixed recent nine-arm panel."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="278cab6b49d28d72dbe155f10fc27be3d14d13e8"
CYCLES=(513,515,516,518,522,523,526,527,528)
def ba(v):
    assert (v[...,1]>0).all() and (v[...,3]>0).all()
    return .5*(v[...,0]/v[...,1]+v[...,2]/v[...,3])
def stats(y,d):
    return np.c_[y&d,y,~y&~d,~y].astype(int)
def check():
    y=np.array([0,0,1,1]).astype(bool);d=np.array([0,1,1,1]).astype(bool)
    assert ba(stats(y,d).sum(0))==.75
    x=np.arange(12.).reshape(4,3);q=.95
    assert np.quantile(x.max(1),q)>=max(np.quantile(x,q,axis=0))
def report():
    check();d,ref=tr.daily_record(Path("."),38)
    t,y,p,q=d["t"],d["y"].astype(bool),d["prior"],d["additive"]
    assert t.max()<tr.END and len(t)==1826
    mo=tr.month(t);_,im=np.unique(mo,return_inverse=True)
    bs=np.random.default_rng(20261208).integers(im.max()+1,size=(5000,im.max()+1))
    dec=[q>p];rows=[];pin=[]
    for k in CYCLES:
        root=Path(f"daily{k}/a");ar=root/"private_predictions.npz"
        data=np.load(ar);m=json.loads((root/"metrics.json").read_bytes())
        assert m["reference_sha256"]==ref
        for kn,v in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(data[kn],v)
        a=data["cross"];s=data["adjustable"]
        np.testing.assert_equal(a[~s],q[~s])
        dec.append(a>p)
        rows.append(dict(cycle=k,brier=float(np.mean((a-y)**2)),adjustable=int(s.sum())))
        pin.append(sha256(ar.read_bytes()).hexdigest())
    tabs=np.stack([stats(y,a) for a in dec],axis=1)
    month=np.stack([tabs[im==i].sum(0) for i in range(im.max()+1)])
    obs=ba(month.sum(0));delta=obs[1:]-obs[0]
    boot=ba(month[bs].sum(1));bd=boot[:,1:]-boot[:,:1]
    err=bd-delta[None,:]
    crit=float(np.quantile(err.max(1),.95))
    for k,row in enumerate(rows):
        row.update(ba=float(obs[k+1]),delta=float(delta[k]),
          marginal_lower_95=float(delta[k]-np.quantile(err[:,k],.95)),
          simultaneous_lower_95=float(delta[k]-crit))
    winner=int(delta.argmax());years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    loo={}
    for yr in np.unique(years):
        v=ba(tabs[years!=yr].sum(0))
        loo[str(yr)]=float(v[winner+1]-v[0])
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=dict(zip(map(str,CYCLES),pin)),reference_sha256=ref,
      distinct_candidates=len({np.packbits(v).tobytes() for v in dec[1:]}),
      n=len(t),twin=float(obs[0]),winning_cycle=CYCLES[winner],winner_leave_year_out_delta=loo,
      simultaneous_critical_margin=crit,panel=rows)
if __name__=="__main__":
    print(json.dumps(report(),sort_keys=True,indent=2))
