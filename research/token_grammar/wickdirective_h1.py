"""H1-585: hourly wick chooses a causal minute boundary."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="18e7db6dd525f5d7f1db4d0ffeb397dcc20d04c7"
def windows(t,x,o):
    wants=o[:,None]-60*np.arange(17,1,-1)
    j=np.minimum(np.searchsorted(t,wants),len(t)-1)
    r=np.round(np.log(x[j,3]/x[j,0]),12)
    return r,(t[j]==wants).all(1)&np.isfinite(r).all(1)
def emit(r,sign,fixed=False):
    a=(np.sign(r)==sign[:,None])&(sign[:,None]!=0)
    hits=a[:,1:]&a[:,:-1]
    n=np.where(hits.any(1),hits.argmax(1)+2,0)
    if fixed:n=np.full(len(r),8)
    tail=r*(np.arange(16)[None,:]>=n[:,None])
    return np.c_[n/16,n==0,tail.sum(1)/np.maximum(abs(tail).sum(1),1e-14)]
def encode(r,h):
    op,hi,lo,cl=np.round(np.log(h[:,:4]),12).T
    s=np.round((hi-np.maximum(op,cl))-(np.minimum(op,cl)-lo),12)
    w=np.maximum(hi-lo,1e-14)
    d=np.sign(s)
    m=np.c_[s/w,abs(cl-op)/w,np.sign(r).mean(1),r.sum(1)/np.maximum(abs(r).sum(1),1e-14)]
    return m,emit(r,d),emit(r,-d),emit(r,d,True)
def check():
    x=np.array([[1,1,-1,0,1,-1,-1,*[0]*9]])
    assert emit(x,np.array([1]))[0,0]==2/16 and emit(x,np.array([-1]))[0,0]==7/16
    assert emit(x,np.array([0]))[0,1]==1
    t=np.arange(80)*60;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=windows(t,x,o);x[54,3]=8;y,b=windows(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    o=t-tr.H1
    mt,mx=read("M1",folder,60);a,ok=windows(mt,mx,o)
    ht,hx=read("H1",folder,tr.H1);end=o-tr.H1
    i=np.minimum(np.searchsorted(ht,end),len(ht)-1)
    ok&=ht[i]==end
    m,z,w,f=encode(a,hx[i])
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],fixed=np.c_[m,f],margins=m)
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
      resolved=int((z[adj,0]>0).sum()),boundary_difference=int((z[adj,0]!=w[adj,0]).sum()),decisions_vs_mirror=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
