"""Close a phrase iff the intersection of its candle ranges becomes empty."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="e145b23cdcba719fc7bab222cb407e9aaca60fe0"
SEED=20261208
N=16

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    a=x[i]
    return np.log(a[:,:,2]),np.log(a[:,:,1]),np.round(np.log(a[:,:,3]/a[:,:,0]),12),(t[i]==wanted).all(1)

def token(lo,hi,adjacent=False):
    a=lo[:,0].copy();b=hi[:,0].copy();age=np.ones(len(a),int)
    last=np.zeros(len(a),int);n=last.copy();u=n.copy();d=n.copy();closed=n.copy()
    flags=np.zeros(lo.shape,bool)
    for k in range(1,lo.shape[1]):
        p=lo[:,k]>b;q=hi[:,k]<a;cut=p|q
        flags[:,k]=cut;u+=p;d+=q;n+=cut;closed+=age*cut
        last=np.where(cut,p.astype(int)-q.astype(int),last)
        age=np.where(cut,1,age+1)
        if adjacent:a,b=lo[:,k],hi[:,k]
        else:
            a=np.where(cut,lo[:,k],np.maximum(lo[:,k],a))
            b=np.where(cut,hi[:,k],np.minimum(hi[:,k],b))
        assert np.all(a<=b)
    den=np.maximum(np.median(hi-lo,1),1e-14)
    return np.c_[u/16,d/16,closed/np.maximum(n,1)/16,last,age/16,np.clip((b-a)/den,0,4)/4],flags

def check():
    check_source()
    a=np.array([[0.,1.,3.,5.]])
    b=np.array([[2.,4.,5.,6.]])
    np.testing.assert_equal(token(a,b)[1],[[False,False,True,False]])
    assert not token(a,b,True)[1].any()
    np.testing.assert_allclose(token(a+10,b+10)[0],token(a,b)[0])
    np.testing.assert_equal(token(a[:,:2],b[:,:2])[1],token(a,b)[1][:,:2])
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
    x,s=token(lo,hi);f,h=token(lo,hi,True);w,j=token(lo[:,ix],hi[:,ix])
    den=np.maximum(np.median(hi-lo,1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip((hi-lo).mean(1)/den,0,4)/4,
            np.clip((hi[:,-1]-lo[:,-1])/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],adjacent=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      structure={k:dict(cuts=float(v_[adj].sum()/adj.sum()),open_age=float(a_[adj,4].mean()*16),
        zero_width_pct=float(100*(a_[adj,5]==0).mean())) for k,a_,v_ in
        (("current",x,s),("adjacent",f,h),("shuffled",w,j))},
      window_cut_count_changed_pct=float(100*(s[adj].sum(1)!=h[adj].sum(1)).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
