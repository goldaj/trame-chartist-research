"""Causal separation-and-reconciliation clauses from synchronized price spans."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.twinspan_h1 import load
PROTOCOL="408e71806d55f09a3232e675edd0c6cff765c503"
SEED=20261207

def gather(t,x,o):
    wanted=o[:,None]-np.arange(23,1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return np.log(x[i,:4]),(t[i]==wanted).all(1)

def pair(a,b):
    basis=np.median(b[:,:6,3]-a[:,:6,3],axis=1)
    a=a[:,6:];b=b[:,6:]-basis[:,None,None]
    x,y=a[:,:,2],a[:,:,1];z,w=b[:,:,2],b[:,:,1]
    rng=np.maximum(np.maximum(y,w)-np.minimum(x,z),1e-14)
    over=np.maximum(np.minimum(y,w)-np.maximum(x,z),0)/rng
    ctr=(w+z-x-y)/(2*rng)
    agree=np.sign(a[:,:,3]-a[:,:,0])==np.sign(b[:,:,3]-b[:,:,0])
    return over,ctr,agree

def grammar(over,ctr,close):
    n=len(over);opened=False;age=count=total=0;last=0;net=0.;active=0
    for o,c in zip(over,ctr):
        if opened and o>=close:
            count+=1;total+=age;last=age;age=0;opened=False
        if not opened and o<.65:
            opened=True
        if opened:
            net+=c;active+=1;age+=1
    assert total+age==active
    return np.array([count/n,total/(n*max(1,count)),last/n,age/n,net/max(1,active)])

def model(over,ctr,close):
    return np.array([grammar(x,y,close) for x,y in zip(over,ctr)])

def check():
    a=np.array([.50,.72,.74,.85,.86,.55]);c=np.arange(6)/20
    b=grammar(a,c,.85)
    assert b[0]==1/6 and b[2]==3/6 and b[3]==1/6
    assert grammar(a,c,.65)[2]==1/6
    assert grammar(a[:3],c[:3],.85)[0]==0
    t=np.arange(40)*tr.H1; o=t[[30]]; x=np.tile([10,12,8,11],(40,1)).astype(float)
    a,aa=gather(t,x,o); x[29:]*=2
    b,bb=gather(t,x,o); assert aa.all() and bb.all();np.testing.assert_equal(a,b)
    y=b.copy(); y[0,-1,1]+=.15
    for i,j in zip(pair(a,y),pair(a+2,y-3)):np.testing.assert_allclose(i,j,atol=1e-14)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bt,bx,src=load(Path("crossvenue02"))
    a,ma=gather(ht,hx,t-tr.DAY);b,mb=gather(bt,bx,t-tr.DAY)
    ok=ma&mb
    over,ctr,agree=pair(a,b)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    s=model(over,ctr,.85);f=model(over,ctr,.65);w=model(over[:,ii],ctr[:,ii],.85)
    m=np.c_[over.mean(1),over[:,-1],ctr.mean(1),ctr[:,-1],1-agree.mean(1)]
    obs=dict(cross=np.c_[m,s],one=np.c_[m,f],permuted=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,f_ in obs.items(): pred[k][ev]=tr.fit(f_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,
      episodes={k:dict(closed=int(ar[adj,0].sum()*16),open_origins=int((ar[adj,3]>0).sum()),
         mean_open_age_given_open_hours=float(ar[adj&(ar[:,3]>0),3].mean()*16))
         for k,ar in (("cross",s),("one",f),("permuted",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
