from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="6e2724679ba067690269edb2efb569466397ecbc"
def glyph(s,cont=False):
    arr=[]
    for a in (s,-s):
        v=np.ones_like(a,dtype=int)
        for k in range(1,a.shape[1]):
            if cont:v[:,k]=1+v[:,k-1]*(a[:,k-1]<a[:,k])
            else:v[:,k]=1+(v[:,:k]*(a[:,:k]<a[:,k,None])).max(1)
        arr.extend([v.max(1)/16,v[:,-1]/16])
    return np.column_stack(arr)
def encode(a):
    s=np.round(a[:,:,3],12)
    d=np.ptp(s,axis=1);r=np.diff(s,axis=1)
    m=np.c_[d,(s[:,-1]-s[:,0])/np.maximum(d,1e-14),np.sign(s[:,-1,None]-s[:,:-1]).mean(1),abs(r).sum(1)/np.maximum(d,1e-14)]
    w=np.c_[s[:,:1],np.roll(s[:,1:-1],3,axis=1),s[:,-1:]]
    np.testing.assert_equal(np.sort(s,axis=1),np.sort(w,axis=1))
    return m,glyph(s),glyph(w),glyph(s,True)
def fixture():
    x=np.arange(16)[None,:]
    y=np.c_[x[:,:1],x[:,1:-1][:,::-1],x[:,-1:]]
    assert glyph(x)[0,0]==1 and glyph(y)[0,0]<.25
    g=glyph(y);c=glyph(y,True)
    assert np.all(g>=c) and np.any(g>c)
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
    a,ok=source(ht,hx,end);m,z,w,h=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],contiguous=np.c_[m,h],margins=m)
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
      strictly_longer_than_contiguous=int((z[adj]>h[adj]).any(1).sum()),decisions_vs_contiguous=int(((pred["cross"]>p)!=(pred["contiguous"]>p)).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
