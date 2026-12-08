from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="dccf8944dd482b7ecdef4bafee57464a85e744af"
def emit(x):
    h=x[:,1:]&x[:,:-1]
    return np.where(h.any(1),h.argmax(1)+2,0)
def chord(u,v):
    both=(u>0)&(v>0)
    return np.c_[both,(v-u)*both/10,(abs(u-v)<=1)&both]
def encode(a):
    op,hi,lo,cl=np.round(a[:,:,:4],12).transpose(2,0,1)
    body=np.round(abs(cl-op),12);rng=np.round(hi-lo,12)
    b,r=(z[:,6:]>np.median(z[:,:6],axis=1)[:,None] for z in (body,rng))
    u,v,w=emit(b),emit(r),emit(np.roll(r,3,axis=1))
    s=np.sign(np.round(cl[:,-1]-op[:,-1],12))
    x=np.c_[u/10,b.mean(1),s];y=np.c_[v/10,r.mean(1),s]
    return np.c_[x,y[:,:2]],chord(u,v),chord(u,w),x,y
def fixture():
    x=np.array([[0,1,1,0,0,0,0,0,0,0]],bool)
    y=np.roll(x,3,axis=1)
    assert x.sum()==y.sum() and emit(x)[0]==3 and emit(y)[0]==6
    np.testing.assert_equal(chord(emit(x),emit(y)),[[1,.3,0]])
    assert emit(np.zeros_like(x))[0]==0
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,x,y0=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,body=x,range=y0)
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
      both_closed=int((z[adj,0]>0).sum()),nearby=int((z[adj,2]>0).sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
