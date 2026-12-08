from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="f05f86274a9634a1c9f6d8054c55ed55b4309ae7"
def glyph(l,r):
    a=np.round(r[:,:,1]-l[:,:,0],12)>0
    b=np.round(r[:,:,0]-l[:,:,1],12)>0
    return np.c_[a.mean(1),b.mean(1),(a&b).mean(1),(a.astype(float)-b).mean(1)]
def encode(a):
    w=np.round(a[:,:,1]-a[:,:,2],12)
    z=np.stack([a[:,:,1]-np.maximum(a[:,:,0],a[:,:,3]),np.minimum(a[:,:,0],a[:,:,3])-a[:,:,2]],axis=2)
    z=np.divide(np.round(z,12),w[:,:,None],out=np.zeros_like(z),where=w[:,:,None]>0)
    l,r=z[:,:8],z[:,8:]
    return np.c_[l.mean(1),r.mean(1)],glyph(l,r),glyph(np.roll(l,4,axis=1),r)
def fixture():
    x=np.array([[[.25,.25]]*4+[[.75,.0]]*4])
    assert not np.array_equal(glyph(x,x),glyph(np.roll(x,4,axis=1),x))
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
    assert np.max(abs(z[:,3]-(z[:,0]-z[:,1])))<1e-14
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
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
