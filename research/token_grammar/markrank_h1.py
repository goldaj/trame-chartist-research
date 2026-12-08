"""H1-542: terminal close rank relative to pre-origin microstructure."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="636e45dfe5e3c68ebcec1f557e62787c47a6f56e"
def windows(t,c,o):
    wanted=o[:,None]-60*np.arange(12,1,-1)
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    a=np.log(c[i]);ok=(t[i]==wanted).all(1)&np.isfinite(a).all(1)
    return a[:,:6],a[:,5:],ok
def encode(z):
    r=np.round(np.diff(z,axis=1),12);d=np.maximum(abs(r).sum(1),1e-14)
    return np.c_[r.sum(1)/d,r[:,:4].sum(1)/d,r[:,-1]/d,(r>0).mean(1)]
def mark(z,idx=5):
    other=np.delete(z,idx,axis=1);x=z[:,idx]
    unit=np.maximum(abs(np.round(np.diff(z,axis=1),12)).sum(1),1e-14)
    low=other.min(1);high=other.max(1)
    edge=np.maximum(np.round(x-high,12),0)+np.minimum(np.round(x-low,12),0)
    return np.c_[np.sign(np.round(x[:,None]-other,12)).mean(1),np.round(x-np.median(other,axis=1),12)/unit,edge/unit]
def check():
    a=np.array([[0,1,2,3,4,5.]]);b=np.array([[0,8,7,6,6,5.]])
    assert np.diff(a).sum()==np.diff(b).sum() and mark(a)[0,0]!=mark(b)[0,0]
    assert not mark(np.zeros((1,6))).any()
    t=np.arange(80)*60;x=np.exp(np.arange(80)/1000);o=t[[55]]
    f,a,k=windows(t,x,o);x[54:]*=2;y,b,g=windows(t,x,o)
    assert k.all() and g.all();np.testing.assert_equal((f,a),(y,b))
    mask=t!=t[53];assert not windows(t[mask],x[mask],o)[2].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);a,b,ok=windows(ht,hx[:,3],t-tr.H1)
    m=encode(b);z=mark(b)
    obs=dict(cross=np.c_[m,z],inside=np.c_[m,mark(b,2)],lag=np.c_[m,mark(a)],margins=m)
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
      outside_band=int((z[adj,2]!=0).sum()),
      rank_sign_disagrees_lag=int((np.sign(z[adj,0])!=np.sign(mark(a)[adj,0])).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
