"""D1-543: exact four-clause topological-order ensemble."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="4469b8b294953036134127b36aa37f4f3673a105"
from itertools import permutations
ORD=np.array(list(permutations(range(4))),int)
POS=np.argsort(ORD,axis=1)
BROKEN=POS[:,:,None]>POS[:,None,:]
def grammar(e,w):
    a=abs(e)
    rel=(a[:,:,None]<a[:,None,:])&(w[:,:,None]<w[:,None,:])
    admissible=~(rel[:,None]&BROKEN[None]).any(axis=(2,3))
    n=admissible.sum(1);assert (n>0).all()
    s=np.sign(e)
    def frame(g,j,ss):
        count=g.sum(1)
        w=g/count[:,None]
        ranks=(w@POS)/3
        return np.c_[n/24,w@(POS[:,j]==0),w@(POS[:,j]==3),
                     (ss*(ranks-.5)).mean(1)]
    single=np.arange(24)[None]==admissible.argmax(axis=1)[:,None]
    return np.c_[e,w],frame(admissible,3,s),frame(admissible,2,np.roll(s,1,1)),frame(single,3,s),n
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    v=np.round(cl-op,12).reshape(-1,4,4)
    e=np.round(v.sum(2)/np.maximum(abs(v).sum(2),1e-14),12)
    w=np.round(hi.reshape(-1,4,4).max(2)-lo.reshape(-1,4,4).min(2),12)
    w=np.round(w/np.maximum(w.sum(1,keepdims=True),1e-14),12)
    return grammar(e,w)
def check():
    e=np.array([[.1,.2,.3,.4],[-.1,.2,.3,-.4]])
    w=np.array([[.1,.2,.3,.4],[.4,.3,.2,.1]])
    m,a,b,c,n=grammar(e,w)
    assert n.tolist()==[1,24] and np.isclose(a[1,1],a[1,2]) and a[0,2]==1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,r,n=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,fixed=np.c_[m,r])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      origins_with_ambiguity=int((n[adj]>1).sum()),median_valid_orders=float(np.median(n[adj])),different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
