from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="e739720e8abed10bdb1c89d8a8d510984e047d3b"
def glyph(p):
    stack=np.lib.stride_tricks.sliding_window_view(p,3,axis=1)
    lo=np.lib.stride_tricks.sliding_window_view(stack.min(2),3,axis=1).max(2)
    hi=np.lib.stride_tricks.sliding_window_view(stack.max(2),3,axis=1).min(2)
    z=p[:,2:-2];md=np.median(stack[:,1:-1],axis=2)
    scale=np.maximum(abs(np.diff(p,axis=1)).sum(1),1e-14)
    def pack(a,b):
        return np.c_[a[:,:6].sum(1),b[:,:6].sum(1),a[:,6:].sum(1),b[:,6:].sum(1)]/scale[:,None]
    return pack(np.maximum(z-lo,0),np.maximum(hi-z,0)),pack(np.maximum(z-md,0),np.maximum(md-z,0))
def encode(a):
    p=a[:,:,3];r=np.round(np.diff(p,axis=1),12)
    out=[]
    for i,j in ((0,4),(4,8),(8,12),(12,15)):
        z=r[:,i:j];s=abs(z).sum(1)
        out.append(np.divide(z.sum(1),s,out=np.zeros(len(z)),where=s>0))
    x,y=glyph(p)
    return np.stack(out,axis=1),x,y
def fixture():
    x=np.zeros((1,16));x[0,6]=1;y=x.copy();y[0,7:9]=1
    assert glyph(x)[0][0,0]==.5 and not glyph(y)[0].any()
    assert not glyph(np.ones((1,16)))[0].any()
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
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],median=np.c_[m,w],margins=m)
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
      differing_word_vs_median=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_median=int(((pred["cross"]>p)!=(pred["median"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
