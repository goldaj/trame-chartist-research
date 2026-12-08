"""Classify whether observable opening gaps were touched or closed through."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="889a42a5b94041ec0ff7630e668d846f3fcc7a9e"
SEED=20261208
N=16

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(24,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    ok=(t[i]==wanted).all(1);a=x[i]
    o,hi,lo,c,v=np.moveaxis(a,-1,0)
    full=np.log(hi/lo)
    g=np.round(np.log(o[:,9:]/c[:,8:-1]),12)
    z=[np.round(np.log(v_[:,9:]/o[:,9:]),12) for v_ in (hi,lo,c)]
    den=np.maximum(np.stack([np.median(full[:,j-8:j],axis=1) for j in range(9,25)],axis=1),1e-14)
    return g/den,*(v_/den for v_ in z),ok

def token(g,hi,lo,c,close_only=False):
    a=abs(g)>=.25;p=g>0
    close=np.where(p,c<=-g,c>=-g)
    hit=close if close_only else np.where(p,lo<=-g,hi>=-g)
    s=np.where(a,1+hit.astype(int)+close.astype(int),0)
    assert np.all(~(close&a)|(hit&a))
    signs=np.sign(g)
    f=np.c_[np.column_stack([(s==i).mean(1) for i in (1,2,3)]),
          np.column_stack([((s==i)*signs).mean(1) for i in (1,2,3)]),
          s[:,-1]*signs[:,-1]/3]
    return f,s

def check():
    check_source()
    g=np.array([[.5,.5,.5,-.5,-.5,.1]])
    hi=np.array([[.1,.1,.1,.4,.7,.1]]);lo=np.array([[-.1,-.7,-.7,-.1,-.1,-.1]])
    c=np.array([[.1,-.2,-.6,.1,.6,0.]])
    np.testing.assert_equal(token(g,hi,lo,c)[1],[[1,2,3,1,3,0]])
    np.testing.assert_equal(token(g,hi,lo,c,True)[1],[[1,1,3,1,3,0]])
    t=np.arange(75)*tr.H1; x=np.tile([10.,11.,9.,10.4,1.],(75,1));o=t[[55]]
    a=source(t,x,o); x[56:,:4]*=10
    for v,w in zip(a,source(t,x,o)):np.testing.assert_equal(v,w)
    x[:,:4]*=3
    for v,w in zip(a,source(t,x,o)):np.testing.assert_allclose(v,w)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);g,hi,lo,r,ok=source(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x,s=token(g,hi,lo,r);f,h=token(g,hi,lo,r,True);w,j=token(g[:,ix],hi,lo,r)
    active=abs(g)>=.25;k=np.sign(g)*active
    m=np.c_[active.mean(1),k.mean(1),k[:,-1],np.sign(r).mean(1),np.sign(r[:,-1])]
    obs=dict(cross=np.c_[m,x],close_only=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      states={name:dict(intact=int((v_[adj]==1).sum()),touch=int((v_[adj]==2).sum()),
        closed=int((v_[adj]==3).sum())) for name,v_ in (("current",s),("close_only",h),("shuffled",j))},
      adjustable_hours=int(adj.sum())*16,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
