"""Cross-pair direction of pressure echoes with Bitstamp response context."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.flowtriangle_h1 import read as flow
from research.token_grammar.wickchoir import read,summary
PROTOCOL="3f7d5a47f3f639ae160d1e94ea46678aa7472d80"
H1_PIN="6cbd93a897ac670a7bad5485a5102a3045ef2b46"
def pulse(x,y,body):
    agreement=(x*y)>0
    confirm=agreement&(np.sign(y)==body)
    return np.c_[(x*y).mean(1),confirm.mean(1),(agreement&~confirm).mean(1)]
def encode(a,b,c):
    a,b,c=(v.reshape(-1,4,4).mean(2) for v in (a,b,c)); c=np.sign(np.round(c,12))
    m=np.c_[a.mean(1),a[:,-1],b.mean(1),b[:,-1],c.mean(1),c[:,-1]]
    return m,pulse(b[:,:-1],a[:,1:],c[:,1:]),pulse(a[:,:-1],b[:,1:],c[:,1:]),pulse(a[:,1:],b[:,1:],c[:,1:])
def check():
    a=np.repeat([[1,-1,1,-1]],4,axis=1);b=-np.roll(a,4,axis=1);b[:,:4]*=-1
    m,f,w,s=encode(a,b,a);assert not np.array_equal(f,w)
    t=np.arange(80)*tr.H1;x=np.arange(80,dtype=float);o=t[[55]]-2*tr.H1
    f,p=gather(t,x,o,16);x[54:]*=30;v,h=gather(t,x,o,16)
    assert h.all() and p.all();np.testing.assert_equal(f,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    master=json.loads(Path("exotic601/a/metrics.json").read_text())
    assert master["protocol"]==H1_PIN
    e,ev,ep,_=flow("ETHBTC","ethphase_sources",master["source_pins"]["ethbtc"])
    b,bv,bp,_=flow("BTCUSDT","crossvenue02",master["source_pins"]["btcusdt"])
    h,hv=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ka=gather(b,bv,end,16);v,kv=gather(e,ev,end,16);x,kx=gather(h,hv,end,16);ok=ka&kv&kx
    x=np.log(np.maximum(x[:,:,3],1e-14)/np.maximum(x[:,:,0],1e-14))
    m,f,r,s=encode(a,v,x)
    obs=dict(cross=np.c_[m,f],reverse=np.c_[m,r],same=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);te=ok&(mo==month)
        if train.sum()<90 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      exclusive_sources=dict(ethbtc=ep,btcusdt=bp),h1_sha256=tr.SOURCE,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_words=int((abs(f[adj]-r[adj])>1e-12).any(1).sum()),
      changed_vs_reverse=int(((pred["cross"]>p)!=(pred["reverse"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
