from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.s3r_d1.ethlead import native
PROTOCOL="25b151eb28e8c3fb2dd1d320461a75e4bf848c47"
BASE="bebcb141153a686aed7044d56b7e03cf37fdec99"
def phase(o,ts,e):
    day=o//tr.DAY*tr.DAY
    want=day[:,None]-np.array([1,6,2,7])*tr.DAY
    i=np.minimum(np.searchsorted(ts,want),len(ts)-1)
    z=np.sign(np.round(np.log(e[i[:,::2]]/e[i[:,1::2]]),12))
    return z,(ts[i]==want).all(1)
def efficiency(r):
    return r.sum(1)/np.maximum(abs(r).sum(1),1e-14)
def token(e,v):
    a,b=e[:,0],e[:,2]
    s=v>0
    return np.c_[np.where(s,1/3,1),np.where(s,a,b),np.where(s,a-b,b-a)]
def encode(a,z):
    r=np.round(a[:,:,3]-a[:,:,0],12)
    b=np.c_[efficiency(r[:,-4:]),efficiency(r[:,-8:]),efficiency(r[:,-12:])]
    m=np.c_[z[:,0],np.sign(r[:,-1]),b[:,0],b[:,2]]
    f=np.c_[np.full(len(r),2/3),b[:,1],b[:,1]-(b[:,0]+b[:,2])*.5]
    return m,token(b,z[:,0]),token(b,z[:,1]),f
def check():
    e=np.array([[.4,.5,.7],[.4,.5,.7]])
    x=token(e,np.array([1,-1]))
    assert x[0,0]==1/3 and x[1,0]==1 and x[0,2]<0<x[1,2]
    ts=np.arange(80)*tr.DAY;v=np.arange(1.,81);o=ts[[55]]
    x,k=phase(o,ts,v);v[55:]*=30;y,b=phase(o,ts,v)
    assert k.all() and b.all();np.testing.assert_equal(x,y)
    t=np.arange(80)*tr.H1;q=np.tile([10.,14.,8.,12.,1.],(80,1))
    u,k=source(t,q,t[[55]]-2*tr.H1);q[54,3]=8;v,k=source(t,q,t[[55]]-2*tr.H1)
    np.testing.assert_equal(encode(u,x),encode(v,x))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end)
    eth={};audit=json.loads(Path("daily101/metrics.json").read_text())
    assert audit["protocol"]==BASE
    pins={}
    for year in range(2016,2022):
        data,px=native(Path("ethlead_sources"),year,False)
        assert data["sha256"]==audit["sources"][str(year)]["sha256"] and not eth.keys()&px.keys()
        eth.update(px);pins[str(year)]=data["sha256"]
    arrays=tuple(map(np.asarray,zip(*sorted(eth.items()))))
    z,has=phase(t-tr.H1,*arrays);ok&=has
    m,z,w,f=encode(a,z)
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
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      short_windows=int((z[adj,0]<.5).sum()),source_eth_sha256=pins,
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
