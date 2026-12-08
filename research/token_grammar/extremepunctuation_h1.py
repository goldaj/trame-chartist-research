"""H1-646: first-touch minute order in a fully completed hourly candle."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a3851d7e368130429c263296e7244d6cc09f74ca"
def windows(t,x,o):
    wants=o[:,None]-60*np.arange(59,-1,-1)
    j=np.minimum(np.searchsorted(t,wants),len(t)-1)
    a=x[j,:4];return a,(t[j]==wants).all(1)&np.isfinite(a).all((1,2))
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    upper=hi.max(1);lower=lo.min(1)
    spread=np.maximum(upper-lower,1e-14)
    b=(cl[:,-1]-op[:,0])/spread
    w=(np.minimum(op[:,0],cl[:,-1])-lower-(upper-np.maximum(op[:,0],cl[:,-1])))/spread
    h=hi.argmax(1);l=lo.argmin(1)
    gap=abs(h-l)/59;mid=(h+l)/118
    half=np.sign(cl[:,29]-op[:,0])
    order=np.sign(h-l);proxy=np.where(order!=0,half,0)
    def marks(k):return np.c_[k,k*w,k*gap]
    return np.c_[b,w,gap,mid,half],marks(order),marks(proxy),order
def check():
    x=np.tile([10.,11.,9.,10.],(2,60,1))
    x[0,2,1]=12;x[0,5,2]=8;x[1,2,2]=8;x[1,5,1]=12
    a,u,w,z=encode(x);np.testing.assert_equal(a[0],a[1]);assert z.tolist()==[-1,1]
    t=np.arange(100)*60;a=np.tile([10.,11.,9.,10.],(len(t),1));o=t[[75]]
    f,a1=windows(t,a,o);a[76:]*=2;y,b=windows(t,a,o)
    assert a1.all() and b.all()
    for i,j in zip(encode(f),encode(y)):np.testing.assert_equal(i,j)
    assert not windows(t[:-26],a[:-26],o)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);a,ok=windows(ht,hx,t-2*tr.H1)
    m,z,w,order=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,geometry=m[:,:2])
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
      same_minute_count=int((order[adj]==0).sum()),
      decisions_vs_witness=int(((pred['cross']>p)!=(pred['rotate']>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
