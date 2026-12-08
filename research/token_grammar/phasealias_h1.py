"""H1-556: disagreement between two interlaced minute samplings."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="05214de1f7386e3072af404bd18ce050816b46c5"
def windows(t,c,o):
    wants=o[:,None]-60*np.arange(13,1,-1)
    j=np.minimum(np.searchsorted(t,wants),len(t)-1)
    a=np.log(c[j]);return a,(t[j]==wants).all(1)&np.isfinite(a).all(1)
def glyph(a,b):
    s=a*b
    return np.c_[s.mean(1),s[:,2:].mean(1)-s[:,:2].mean(1),(s<0).mean(1)]
def encode(x):
    r=np.round(np.diff(x,axis=1),12)
    d=np.maximum(abs(r).sum(1),1e-14)
    a=np.sign(np.round(np.diff(x[:,::2],axis=1),12))
    b=np.sign(np.round(np.diff(x[:,1::2],axis=1),12))
    m=np.c_[r.sum(1)/d,np.sign(r[:,-1]),a.mean(1),(a!=0).mean(1),b.mean(1),(b!=0).mean(1)]
    return m,glyph(a,b),glyph(a,np.roll(b,2,axis=1))
def check():
    a=np.array([[1.,-1.,1.,-1.,0.]])
    assert not np.array_equal(glyph(a,a),glyph(a,np.roll(a,2,axis=1)))
    t=np.arange(80)*60;x=np.exp(np.arange(80)/1000);o=t[[55]]
    f,a=windows(t,x,o);x[54:]*=2;y,b=windows(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);a,ok=windows(ht,hx[:,3],t-tr.H1)
    m,z,w=encode(a)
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
      h1_sha256=tr.SOURCE,reference_sha256=ref,m1_source_sha256=pins,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      any_disagreement=int((z[adj,2]>0).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
