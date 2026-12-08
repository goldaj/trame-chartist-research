"""Parse adjacent candle containment with a reflecting stack."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="c4b0e202f6e1ce14a70d7903d16f8e195dc22160"
SEED=20261208
N=16

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    a=x[i]
    return np.log(a[:,:,2]),np.log(a[:,:,1]),np.round(np.log(a[:,:,3]/a[:,:,0]),12),(t[i]==wanted).all(1)

def token(lo,hi,width=False):
    depth=np.zeros(len(lo),int)
    maximum=depth.copy();u=depth.copy();d=depth.copy();live=depth.copy()
    last=depth.copy()
    for k in range(1,lo.shape[1]):
        if width:
            a=hi[:,k]-lo[:,k];b=hi[:,k-1]-lo[:,k-1]
            push=a<b-1e-12;pop=a>b+1e-12
        else:
            al=lo[:,k]-lo[:,k-1];ah=hi[:,k]-hi[:,k-1]
            push=(al>=-1e-12)&(ah<=1e-12)&((al>1e-12)|(ah< -1e-12))
            pop=(al<=1e-12)&(ah>=-1e-12)&((al< -1e-12)|(ah>1e-12))
        step=push.astype(int)-pop.astype(int)
        assert not np.any(push&pop)
        depth=np.maximum(0,depth+step)
        maximum=np.maximum(maximum,depth)
        u+=push;d+=pop;live+=(depth>0)
        last=step
    return np.c_[u/15,d/15,maximum/15,depth/15,live/15,last]

def check():
    check_source()
    a=np.array([[0.,1.,0.,5.]])
    b=np.array([[4.,3.,4.,6.]])
    np.testing.assert_allclose(token(a,b)*np.array([15]*5+[1]),[[1,1,1,0,1,0]])
    np.testing.assert_allclose(token(a+10,b+10),token(a,b))
    assert np.all(token(a[:,:2],b[:,:2])[0,:5]==[1/15,0,1/15,1/15,1/15])
    t=np.arange(75)*tr.H1;x=np.tile([10.,11.,9.,10.4,1.],(75,1));o=t[[55]]
    f=source(t,x,o);x[56:,:4]*=10
    for v,w in zip(f,source(t,x,o)):np.testing.assert_equal(v,w)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);lo,hi,r,ok=source(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x=token(lo,hi);f=token(lo,hi,True);w=token(lo[:,ix],hi[:,ix])
    den=np.maximum(np.median(hi-lo,1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip((hi-lo).mean(1)/den,0,4)/4,
            np.clip((hi[:,-1]-lo[:,-1])/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],width=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      structure={k:dict(push_per_window=float(a[adj,0].mean()*15),pop_per_window=float(a[adj,1].mean()*15),
        positive_end_pct=float(100*(a[adj,3]>0).mean())) for k,a in
        (("containment",x),("width",f),("shuffled",w))},
      terminal_depth_changed_pct=float(100*(x[adj,3]!=f[adj,3]).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
