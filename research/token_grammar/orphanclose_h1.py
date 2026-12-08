from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="28f26f9e1ed5d90408c1d49363eef56119f48222"
def glyph(p,c):
    hit=(c[:,:,None]>=p[:,None,:,2])&(c[:,:,None]<=p[:,None,:,1])
    n=hit.sum(2);age=(1+hit[:,:,::-1].argmax(2))*(n>0)/8
    return np.c_[(n==0).mean(1),(n==1).mean(1),age.mean(1),age[:,-1]]
def encode(a):
    p=a[:,:8];s=a[:,8:];c=s[:,:,3]
    op,hi,lo,cl=s.transpose(2,0,1);w=hi-lo
    b=np.divide(cl-op,w,out=np.zeros_like(w),where=w>0)
    d=np.divide(2*cl-hi-lo,w,out=np.zeros_like(w),where=w>0)
    return np.c_[b.mean(1),b[:,-1],d.mean(1),d[:,-1]],glyph(p,c),glyph(np.roll(p,3,axis=1),c)
def fixture():
    p=np.zeros((1,8,4));p[0,0,1]=1; c=np.full((1,8),.5)
    x=glyph(p,c);y=glyph(np.roll(p,3,axis=1),c)
    np.testing.assert_equal(x[:,:2],y[:,:2]);assert x[0,2]!=y[0,2]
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
    np.testing.assert_equal(z[:,:2],w[:,:2])
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],count=np.c_[m,z[:,:2]],margins=m)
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
      orphan_terminal=int((z[adj,3]==0).sum()),decisions_vs_count=int(((pred["cross"]>p)!=(pred["count"]>p)).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
