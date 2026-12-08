"""D1-446: cross-asset prefix chooses an internal boundary."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="01d17ec0c29f7abb9e41eec1e1f2ac6c341dbb6e"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def clauses(b,phase,fixed=False):
    first,u=b[:,:8],b[:,8:]
    found=(first!=0).any(1);j=7-(first[:,::-1]!=0).argmax(1)
    k=first[np.arange(len(b)),j]*np.where(np.asarray(phase)>0,-1,1)*found
    hits=(u==k[:,None])&found[:,None]
    n=np.where(hits.any(1),hits.argmax(1)+1,0) if not fixed else np.full(len(b),4)
    last=u[np.arange(len(b)),(n-1).clip(0,7)]*(n>0)
    tail=(u*(np.arange(8)[None,:]>=n[:,None])).sum(1)/np.maximum(8-n,1)
    return np.c_[n/8,last,tail]
def check():
    x=np.array([[1]*8+[1,1,-1,0,1,-1,1,-1]])
    assert clauses(x,[1])[0,0]==3/8 and clauses(x,[-1])[0,0]==1/8
    x[:,:8]=0;assert clauses(x,[-1])[0,0]==0
    t=np.arange(100)*tr.H1;v=np.arange(100);o=t[[90]]
    a,ok=gather(t,v,o-2*tr.H1,17);v[89:]*=30
    b,g=gather(t,v,o-2*tr.H1,17)
    assert a[0,-1]==88 and ok.all() and g.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");root=Path(".")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    tape={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(pins)==MONTHS
    for m in MONTHS:
        info,v=load_month(root/"ethphase_sources",m,False)
        assert info["sha256"]==pins[m] and not tape.keys()&v.keys()
        tape.update(v)
    et=np.array(sorted(tape));ep=np.array([tape[k] for k in et])
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-tr.DAY-2*tr.H1
    e,ek=gather(et,ep,o-8*tr.H1,9);lag,lk=gather(et,ep,o-8*tr.H1-tr.DAY,9)
    c,ck=gather(ht,hx,o,16)
    ok=ek&ck&lk
    r=np.sign(np.round(np.log(e[:,-1]/e[:,0]),12));lr=np.sign(np.round(np.log(lag[:,-1]/lag[:,0]),12))
    b=np.sign(np.round(np.log(c[:,:,3]/c[:,:,0]),12))
    z,w,f=clauses(b,r),clauses(b,lr),clauses(b,r,True)
    m=np.c_[b[:,:8].mean(1),b[:,8:].mean(1),b[:,-1],r]
    obs=dict(cross=np.c_[m,z],fixed=np.c_[m,f],lag=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,features in obs.items(): pred[kn][ev]=tr.fit(features,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,eth_evidence_sha256=pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),
      boundary_different_vs_lag=int((z[adj,0]!=w[adj,0]).sum()),
      fraction_closed={k:float((v[adj,0]>0).mean()) for k,v in (("current",z),("lag",w))},
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
