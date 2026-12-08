"""Visibility graph with candle wicks as barriers."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="72201c6f98f0787d5fe882123611d053f87ecccb"
SEED=20261208
N=16

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return np.log(x[i,:4]),(t[i]==wanted).all(1)

def bridge(a,close=False):
    o,h,l,c=np.moveaxis(a,-1,0);n=a.shape[1]
    hi=c if close else h;lo=c if close else l
    up=np.ones((len(a),n-1),bool);down=up.copy()
    d=np.arange(n-1,0,-1)
    for i,d0 in enumerate(d):
        if d0==1:continue
        w=np.arange(1,d0)/d0
        y=c[:,i,None]+w*(c[:,-1,None]-c[:,i,None])
        up[:,i]=(y>hi[:,i+1:-1]+1e-12).all(1)
        down[:,i]=(y<lo[:,i+1:-1]-1e-12).all(1)
    den=np.maximum(np.median(h-l,axis=1,keepdims=True),1e-14)
    slope=np.clip((c[:,-1,None]-c[:,:-1])/d/den,-4,4)/4
    x=np.column_stack([r for m in (up,down) for r in
                        (m.mean(1),(m*d).max(1)/(n-1),(m*slope).sum(1)/m.sum(1))])
    return x,up,down

def check():
    check_source()
    a=np.array([[[0.,1.,-1.,0.],[0.,3.,-1.,0.],[2.,3.,1.,2.]]])
    x,u,d=bridge(a)
    assert not u[0,0] and bridge(a,True)[1][0,0] and u[0,1] and d[0,1]
    np.testing.assert_allclose(bridge(a+4)[0],x)
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,b=source(t,x,o);assert a.all() and b.all();np.testing.assert_equal(bridge(f)[0],bridge(g)[0])

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    x,s,l=bridge(a);f,g,p1=bridge(a,True)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    w,_,_=bridge(a[:,ix])
    op,hi,lo,cl=np.moveaxis(a,-1,0);r=np.sign(np.round(cl-op,12));h=hi-lo
    rel=np.clip(h/np.maximum(np.median(h,axis=1,keepdims=True),1e-14),0,4)/4
    m=np.c_[r.mean(1),r[:,-1],rel.mean(1),rel[:,-1]]
    obs=dict(cross=np.c_[m,x],close=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      mean_edges={k:float(v[adj].sum(1).mean()) for k,v in (("upper",s),("lower",l),("close_upper",g),("close_lower",p1))},
      window_diff_vs_close_pct=float(100*((s[adj]!=g[adj])|(l[adj]!=p1[adj])).any(1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
