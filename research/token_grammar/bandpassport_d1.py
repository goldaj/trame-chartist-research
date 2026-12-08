from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="10d716b6920a9f76a6717149ab51b3e7ccf5a7db"
def marker(x,l,h):
    a=x<l[:,None];b=x>h[:,None]
    return a,b
def glyph(a,b):
    i=np.where(a.any(1),a.argmax(1),8);j=np.where(b.any(1),b.argmax(1),8)
    ok=np.maximum(i,j)<8
    return np.c_[np.sign(i-j),(np.maximum(i,j)+1)*ok/8,abs(i-j)*ok/8]
def encode(a):
    s=np.round(a[:,:,3],12)
    l,h=np.quantile(s[:,:8],[.25,.75],axis=1)
    d=np.maximum(np.ptp(s,axis=1),1e-14);r=s[:,8:]
    x,y=marker(r,l,h);v,w=marker(np.c_[r[:,:1],np.roll(r[:,1:-1],2,axis=1),r[:,-1:]],l,h)
    np.testing.assert_equal(x.sum(1),v.sum(1));np.testing.assert_equal(y.sum(1),w.sum(1))
    m=np.c_[x.any(1),y.any(1),x.mean(1),y.mean(1),np.sign(s[:,-1,None]-s[:,:8]).mean(1),(h-l)/d]
    return m,glyph(x,y),glyph(v,w)
def fixture():
    x=np.array([[0,2,0,-2,0,0,0,0]]);y=np.array([[0,-2,0,0,2,0,0,0]])
    l=np.array([-1]);h=-l
    a=glyph(*marker(x,l,h));b=glyph(*marker(y,l,h))
    np.testing.assert_equal(np.sort(x,axis=1),np.sort(y,axis=1))
    assert a[0,0]==1 and b[0,0]==-1 and a[0,1]<b[0,1]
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
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],noorder=np.c_[m,z[:,1:]],margins=m)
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
      resolved=int((z[adj,1]>0).sum()),order_changed=int((z[adj,0]!=w[adj,0]).sum()),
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
