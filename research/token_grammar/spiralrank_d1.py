from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="040f91a14bac168f7a2caf64eb5277e42d5d491a"
def glyph(x,y):
    p=x*y
    z=x*(p<0)
    return np.c_[(p>0).mean(1),(p<0).mean(1),z[:,4:].mean(1)-z[:,:4].mean(1)]
def change(s,i,j):return np.sign(np.round(s[:,j]-s[:,i],12))
def encode(a):
    op,hi,lo,cl=np.round(a[:,:,:4],12).transpose(2,0,1)
    v=hi-lo;b=cl-op
    e=np.arange(8);l=np.arange(15,7,-1)
    x,y=change(cl,e,l),change(v,e,l)
    e=np.arange(0,16,2)
    s,w=change(cl,e,e+1),change(v,e,e+1)
    yy=np.c_[y[:,:4],np.roll(y[:,4:],3,axis=1)]
    np.testing.assert_equal(np.sort(yy,axis=1),np.sort(y,axis=1))
    m=np.c_[x.mean(1),y.mean(1),b.sum(1)/np.maximum(abs(b).sum(1),1e-14)]
    return m,glyph(x,y),glyph(x,yy),glyph(s,w)
def fixture():
    x=np.array([[1,-1,1,-1,1,1,-1,-1]])
    y=np.c_[x[:,:4],np.roll(x[:,4:],3,axis=1)]
    np.testing.assert_equal(np.sort(x,axis=1),np.sort(y,axis=1))
    assert glyph(x,x)[0,1]==0 and glyph(x,y)[0,1]>.2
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
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,adjacent=np.c_[m,f])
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
      some_agreement=int((z[adj,0]>0).sum()),some_opposition=int((z[adj,1]>0).sum()),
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
