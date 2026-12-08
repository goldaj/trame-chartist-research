from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar import triplequote_d1 as tri
PROTOCOL="817c56a3cb1a7656a178c58e7696746660fb06fe"
def glyph(s,w):
    return np.c_[((s>0)&(w>0)).mean(1),((s<0)&(w<0)).mean(1),(s*w<0).mean(1)]
def encode(a):
    s,w=np.sign(np.diff(abs(a),axis=1)).transpose(2,0,1)
    m=np.c_[a.mean(1),abs(a).mean(1),(s>0).mean(1),(s<0).mean(1),(w>0).mean(1),(w<0).mean(1)]
    rot=np.roll(w,3,axis=1)
    np.testing.assert_equal(np.sort(w,axis=1),np.sort(rot,axis=1))
    return m,glyph(s,w),glyph(s,rot)
def join(t,g):
    hours=t[:,None]-np.arange(10,2,-1)[None,:]*tr.H1
    arr=np.array([[g.get(int(h),(np.nan,np.nan)) for h in row] for row in hours])
    ok=np.isfinite(arr).all(axis=(1,2))
    arr[~ok]=0
    return arr,ok
def check():
    s=np.array([[1]*3+[-1]*4]); w=s.copy()
    assert glyph(s,w)[0,2]==0 and glyph(s,np.roll(w,3,axis=1))[0,2]>0
    t=np.array([10*tr.H1]); g={h*tr.H1:(.1,.2) for h in range(8)}
    a,x=join(t,g);g[8*tr.H1]=(.3,.4);b,y=join(t,g)
    assert x.all() and y.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    g,pins=tri.extract();a,ok=join(t,g);m,z,w=encode(a)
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
      archive_loader_sha256=sha256(Path(tri.__file__).read_bytes()).hexdigest(),archives=pins,common_hours=len(g),first_adjusted=str(np.datetime64(int(t[adj].min()),"s")),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred), support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
