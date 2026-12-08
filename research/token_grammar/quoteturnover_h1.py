from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar import triplequote_d1 as tri
from research.token_grammar.stretchgap_h1 import join
PROTOCOL="368bfcb0daad111555a45ee405c9ab4156477fc1"
def glyph(x,fixed=False):
    a=x!=0
    f=x[np.arange(len(x)),a.argmax(1)]*a.any(1)
    h=(x==-f[:,None])&(f[:,None]!=0)
    n=np.where(h.any(1),h.argmax(1)+1,0)
    sign=f*(n>0)
    if fixed:n=np.full(len(x),4);sign=f
    tail=np.arange(8)[None,:]>=n[:,None]
    return np.c_[n/8,sign,(x*tail).sum(1)/np.maximum(tail.sum(1),1)]
def encode(a):
    s,w=np.sign(a).transpose(2,0,1)
    x=s*(s==w)
    m=np.c_[a.mean(1),abs(a).mean(1),(x>0).mean(1),(x<0).mean(1)]
    j=np.r_[0,np.roll(np.arange(1,7),3),7]
    return m,glyph(x),glyph(x[:,j]),glyph(x,True)
def check():
    x=np.array([[1,1,1,0,-1,0,0,0]])
    v=x[:,np.r_[0,np.roll(np.arange(1,7),3),7]]
    np.testing.assert_equal(np.sort(x,axis=1),np.sort(v,axis=1))
    assert glyph(x)[0,0]==5/8 and glyph(v)[0,0]!=5/8
    t=np.array([10*tr.H1]); g={h*tr.H1:(.1,.2) for h in range(8)}
    a,x=join(t,g);g[8*tr.H1]=(.3,.4);b,y=join(t,g)
    assert x.all() and y.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    g,pins=tri.extract();a,ok=join(t,g);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,fixed=np.c_[m,f])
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
      archive_loader_sha256=sha256(Path(tri.__file__).read_bytes()).hexdigest(),archives=pins,common_hours=len(g),first_adjusted=str(np.datetime64(int(t[adj].min()),"s")),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),closed=int((z[adj,0]>0).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred), support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
