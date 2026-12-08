from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="070bdc1e8464b290cbe9bee41fc588d989c09626"
C=np.arange(4)
GR=(C[:,None]^C[None,:]).ravel()
def gap(x):
    h=(x[:,:,None]==C).sum(1)
    possible=(h[:,:,None]>0)&(h[:,None,:]>0)
    possible[:,C,C]=h>=2
    z=x[:,:-1]*4+x[:,1:]
    seen=(z[:,:,None]==np.arange(16)).any(1)
    possible=possible.reshape(len(x),16)
    assert np.all(~seen|possible)
    counts=np.column_stack([possible[:,GR==v].sum(1) for v in C])
    absent=np.column_stack([(possible&~seen)[:,GR==v].sum(1) for v in C])
    return np.c_[h/16,counts/4],absent/np.maximum(counts,1)
def encode(a):
    op,hi,lo,cl=np.round(a[:,:,:4],12).transpose(2,0,1)
    body=np.round(cl-op,12);wick=np.round(hi-lo-abs(body),12)
    z=2*(body>0)+(wick>abs(body))
    w=np.c_[z[:,:1],np.roll(z[:,1:-1],5,axis=1),z[:,-1:]]
    m,g=gap(z);r,j=gap(w)
    np.testing.assert_equal(m,r)
    return m,g,j
def fixture():
    x=np.array([[0,1,1,2,2,0,0,0]])
    y=np.array([[0,1,2,1,2,0,0,0]])
    m,z=gap(x);n,w=gap(y)
    np.testing.assert_equal(m,n)
    assert not np.array_equal(z,w)
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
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
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      some_gaps=int((z[adj]>0).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
