"""H1-512: pulse trimming on minute tokens before the origin."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="4a60100ba483d816bf0c2fefcf86d4fbc8ce9230"
def windows(t,c,o):
    wanted=o[:,None]-60*np.arange(13,1,-1)
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    a=np.log(c[i]);ok=(t[i]==wanted).all(1)&np.isfinite(a).all(1)
    return np.round(np.diff(a[:,:6],axis=1),12),np.round(np.diff(a[:,6:],axis=1),12),ok
def encode(r):
    l=abs(r).sum(1)
    return np.c_[r.sum(1)/np.maximum(l,1e-14),(r>0).mean(1)]
def trim(r,fixed=False):
    a=abs(r).argmax(1) if not fixed else np.full(len(r),2,dtype=int)
    k=np.arange(len(r));z=r[np.arange(len(r))[:,None],np.argsort(np.arange(5)[None,:]==a[:,None],axis=1,kind="stable")[:,:4]]
    return np.c_[encode(z),r[k,a]/np.maximum(abs(r).sum(1),1e-14)]
def check():
    a=np.array([[1.,-2.,1.,0.,4.]]);b=a.copy();b[0,-1]*=10
    np.testing.assert_equal(trim(a)[:,:2],trim(b)[:,:2]);assert trim(a)[0,2]!=trim(b)[0,2]
    assert not trim(np.zeros((1,5))).any();assert np.any(trim(a)!=trim(a,True))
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
    m=encode(b);z=trim(b)
    obs=dict(cross=np.c_[m,z],fixed=np.c_[m,trim(b,True)],lag=np.c_[m,trim(a)],margins=m)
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
      sign_changes_after_trim=int((np.sign(m[adj,0])!=np.sign(z[adj,0])).sum()),
      extreme_positions=np.bincount(abs(b[adj]).argmax(1),minlength=5).tolist(),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
