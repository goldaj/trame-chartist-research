"""Cross-pair choice of a fixed causal trade-count or quote-mass clock."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.printtexture_h1 import read as tape,SOURCE_PROTOCOL
from research.token_grammar.wickchoir import read,summary
PROTOCOL="9d420edc9fdb37d68210765e7532970594baee86"
def rising(s):return np.median(s[:,8:],axis=1)>np.median(s[:,:8],axis=1)
def clock(v,prior):
    cs=np.cumsum(v,axis=1);ok=cs>=prior.sum(1)[:,None]*.5
    return np.where(ok.any(1),ok.argmax(1)+1,17)
def ef(x):return x.sum(1)/np.maximum(abs(x).sum(1),1e-14)
def token(body,k):
    cut=np.arange(16)[None,:]<k[:,None]
    return np.c_[np.minimum(k,16)/16,k<=16,ef(body*cut),ef(body*~cut)]
def encode(a,b,body):
    n=a[:,:,0];v=a[:,:,0]*a[:,:,1];u=b[:,:,1]
    cnt=clock(n[:,32:],n[:,16:32]);usd=clock(v[:,32:],v[:,16:32])
    x,y=rising(u[:,16:32]),rising(u[:,:16]);r=np.where(x,usd,cnt);z=np.where(y,usd,cnt)
    m=np.c_[ef(body),np.sign(body[:,-1]),x]
    return m,r,z,cnt,usd,x
def check():
    a=np.ones((1,48,2));a[:,32:,1]=2
    b=np.ones((1,48,2));b[:,24:32,1]=5
    m,f,r,c,v,x=encode(a,b,np.ones((1,16)))
    assert f[0]==v[0]==4 and r[0]==c[0]==8
    t=np.arange(100)*tr.H1;q=np.arange(100,dtype=float);o=t[[90]]-2*tr.H1
    f,p=gather(t,q,o,48);q[89:]*=30;v,h=gather(t,q,o,48)
    assert h.all() and p.all();np.testing.assert_equal(f,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    master=json.loads(Path("exotic601/a/metrics.json").read_text());assert master["protocol"]==SOURCE_PROTOCOL
    pin=master["source_pins"]
    e,ev,ep,_=tape("ETHBTC","ethphase_sources",pin["ethbtc"])
    b,bv,bp,_=tape("BTCUSDT","crossvenue02",pin["btcusdt"])
    h,hv=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ka=gather(b,bv,end,48);v,kv=gather(e,ev,end,48);x,kx=gather(h,hv,end,16);ok=ka&kv&kx
    x=np.log(np.maximum(x[:,:,3],1e-14)/np.maximum(x[:,:,0],1e-14))
    m,k,l,c,u,pick=encode(a,v,x)
    obs=dict(cross=np.c_[m,token(x,k)],lag=np.c_[m,token(x,l)],count=np.c_[m,token(x,c)],
      quote=np.c_[m,token(x,u)],fixed=np.c_[m,token(x,np.full(len(t),8))],margins=m)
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
      coverage=int(ok.sum()),adjustable=int(adj.sum()),quote_chosen=int(pick[adj].sum()),
      closed=int((k[adj]<=16).sum()),different_boundaries=int((k[adj]!=l[adj]).sum()),
      changed_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
