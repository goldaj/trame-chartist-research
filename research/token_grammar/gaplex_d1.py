"""D1-447: gap accents at joins versus within-candle movement."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="7c3bf8796c0de51d75d8d52f9e00c054dc871348"
def clauses(g,s,b):
    e=np.sign(g)*(abs(g)>s)
    return np.c_[(e!=0).mean(1),e.mean(1),(np.sign(b)*(e*b>0)).mean(1),
                 (np.sign(b)*(e*b<0)).mean(1),e[:,-4:].mean(1)]
def fit_token(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    body=np.round(cl-op,12);s=body.reshape(-1,4,4);d=abs(s).sum(2)
    m=np.divide(s.sum(2),d,out=np.zeros_like(d),where=d>0)
    span=np.round(hi-lo,12)
    limit=np.median(np.lib.stride_tricks.sliding_window_view(span,4,axis=1)[:,:12],axis=2)/4
    g=np.round(op[:,4:]-cl[:,3:-1],12);b=body[:,4:]
    return m,clauses(g,limit,b),clauses(np.roll(g,3,axis=1),np.roll(limit,3,axis=1),b),clauses(b,limit,b)
def check():
    a=np.tile([0.,2.,-2.,1.],(1,16,1));b=a.copy();b[:,7:]+=3
    m,z,*_=fit_token(a);n,w,*_=fit_token(b)
    np.testing.assert_equal(m,n);assert np.any(z!=w)
    for x,y in zip(fit_token(a),fit_token(a+11)):np.testing.assert_equal(x,y)
    g=np.ones((1,12));assert not clauses(g,g,g).any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,l=fit_token(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],body=np.c_[m,l],margins=m)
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
      rotate_change=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      mean_gap_accents=float(z[adj,0].mean()),mean_body_accents=float(l[adj,0].mean()),
      days_with_gap_accents=int((z[adj,0]>0).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
