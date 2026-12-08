"""H1-556: disagreement between two interlaced minute samplings."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="350eb962a4c0c0d74771bb8e7118d8eeec608e60"
def windows(t,x,o):
    wants=o[:,None]-60*np.arange(17,1,-1)
    j=np.minimum(np.searchsorted(t,wants),len(t)-1)
    r=np.round(np.log(x[j,3]/x[j,0]),12);v=x[j,4]
    ok=(t[j]==wants).all(1)&np.isfinite(r).all(1)&np.isfinite(v).all(1)
    ok&=(v>=0).all(1)&(v.sum(1)>0)&(abs(r).sum(1)>0)
    return r,v,ok
def places(a):
    s=np.cumsum(a,axis=1)
    return (s[:,:,None]>=s[:,-1,None,None]*np.array([.25,.5,.75])).argmax(1)
def glyph(a,b):
    d=a-b
    return np.c_[d.mean(1)/15,np.ptp(d,axis=1)/15,(abs(d)<=1).mean(1)]
def encode(r,v):
    a=abs(r);n=np.arange(16)/15;p=places(a);q=places(v)
    m=np.c_[np.sign(r).mean(1),r.sum(1)/np.maximum(a.sum(1),1e-14),
        v.std(1)/np.maximum(v.mean(1),1e-14),(v*n).sum(1)/np.maximum(v.sum(1),1e-14),
        (a*n).sum(1)/np.maximum(a.sum(1),1e-14)]
    return m,glyph(p,q),glyph(p,places(np.roll(v,5,axis=1)))
def check():
    x=np.arange(1.,17.)[None,:]
    np.testing.assert_equal(np.sort(np.roll(x,5,axis=1),axis=1),x)
    _,p,q=encode(x,x)
    assert p[0,2]==1 and q[0,2]<1
    t=np.arange(80)*60;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a,ok=windows(t,x,o);x[54,3]=8;y,b,yes=windows(t,x,o)
    assert ok.all() and yes.all();np.testing.assert_equal(encode(f,a),encode(y,b))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);a,v,ok=windows(ht,hx,t-tr.H1)
    m,z,w=encode(a,v)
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
      near_all_quartiles=int((z[adj,2]==1).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
