"""Competing event clocks and a discrete break-risk mixture."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.twopulse_h1 import summarize

PROTOCOL="7934f1af42f52a58b32a0a9c8d85e6192f03ecab"
H=tr.H1

def clock(s,ok,width):
    sign0=net=age=opposite=0
    signal=np.zeros(len(s),dtype=np.int8)
    agev=np.zeros(len(s),dtype=np.int8)
    boundary=np.zeros(len(s),bool)
    for i,(r,valid) in enumerate(zip(s,ok)):
        if not valid:
            sign0=net=age=opposite=0
            continue
        opposite=(opposite+1) if r*sign0<0 else 0
        changed=age>=width if width else age>=12 or opposite>=2
        if changed or not age:
            sign0=net=age=opposite=0
            boundary[i]=True
        if not sign0 and r: sign0=r
        net+=r
        age+=1
        signal[i]=np.sign(net)
        agev[i]=age
    return signal,agev,boundary

def tokens(p,v,ok,fixed):
    a,b,c=clock(p,ok,8 if fixed else 0)
    d,e,f=clock(v,ok,6 if fixed else 0)
    gap=b-e
    x=np.c_[a+1,d+1,np.sign(gap)+1+3*(abs(gap)>=3)].astype(np.int8)
    return x,c|f

def category(x,y,ev,fallback):
    if not len(y):
        return np.full(len(ev),fallback)
    p=np.full(len(ev),y.mean())
    k,l=np.zeros(len(x),int),np.zeros(len(ev),int)
    for j in range(3):
        k=6*k+x[:,j]; l=6*l+ev[:,j]
        s=np.bincount(k,weights=y,minlength=6**(j+1))
        n=np.bincount(k,minlength=6**(j+1))
        p=(s[l]+16*p)/(n[l]+16)
    return p

def mix(h,no,yes):
    return (1-h)*no+h*yes

def model(x,y,rupt,ev,prior):
    hazard=category(x,rupt,ev,rupt.mean())
    no=category(x[~rupt],y[~rupt],ev,prior)
    yes=category(x[rupt],y[rupt],ev,prior)
    return mix(hazard,no,yes)

def check():
    tr.check()
    u=np.array([1,1,-1,-1]*6); v=np.tile([1,-1],12)
    np.testing.assert_array_equal(np.sort(u),np.sort(v))
    valid=np.ones(len(u),bool)
    assert not np.array_equal(tokens(u,v,valid,False)[1],tokens(v,v,valid,False)[1])
    s=u.copy();s[13:]*=-1
    for a,b in zip(tokens(u,v,valid,False),tokens(s,v,valid,False)):
        np.testing.assert_array_equal(a[:13],b[:13])
    valid[11]=False
    assert clock(u,valid,0)[1][11]==0 and clock(u,valid,0)[1][12]==1
    np.testing.assert_array_equal(mix(np.array([0.,1.]),np.array([.3,.3]),np.array([.6,.6])),[.3,.6])

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,hv=tr.read("H1",folder); ht+=H
    idx=np.arange(len(ht))
    prev=np.maximum(np.arange(len(ht))[:,None]-np.arange(24,0,-1),0)
    uninterrupted=np.r_[False,np.diff(ht)==H]
    lastbreak=np.maximum.accumulate(np.where(uninterrupted,-1,idx))
    history=idx-lastbreak>=25
    high=np.sign(hv-np.median(hv[prev],axis=1))
    rise=np.sign(np.r_[0,np.diff(np.log(hp))])
    ix=np.searchsorted(ht,t-tr.DAY)
    assert np.array_equal(ht[ix],t-tr.DAY)
    offsets=np.arange(1,5)
    future_ok=(ht[ix[:,None]+offsets]==ht[ix,None]+offsets*H).all(1)
    # This array is only ever used after intersection with TRAIN. Evaluation requires past history only.
    state={}
    for name,f in (("fixed",True),("adaptive",False)):
        x,bound=tokens(rise,high,history,f)
        state[name]=(x[ix],bound[ix[:,None]+offsets].any(1))
    names=("cut","fixed_ridge","fixed_bayes","adaptive_ridge","adaptive_bayes","direct")
    pred={k:q.copy() for k in names}; th={k:p.copy() for k in names}
    adjust=np.zeros(len(t),bool); seen={}
    m=tr.month(t)
    for w in np.unique(m):
        now=int(w.astype("datetime64[s]").astype(int))
        train=(t<now-20*tr.DAY)&future_ok&history[ix]; ev=(m==w)&history[ix]
        if train.sum()<90 or not ev.any(): continue
        adjust|=ev
        prior=float(y[train].mean())
        pp=np.full(len(t),prior)
        for k,(x,fut) in state.items():
            pred[k+"_ridge"][ev]=tr.fit(np.eye(6)[x].reshape(-1,18),pp,y,train,ev)
            pred[k+"_bayes"][ev]=model(x[train],y[train],fut[train],x[ev],prior)
            if k=="adaptive": pred["direct"][ev]=category(x[train],y[train],x[ev],prior)
        for k in names[1:]: th[k][ev]=prior
        seen[str(w)]={k:float(fut[train].mean()) for k,(x,fut) in state.items()}
    assert adjust.any() and all(np.array_equal(v[~adjust],q[~adjust]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,
           adjustable=int(adjust.sum()),train_break_incidence=seen,
           pooled=summarize(t,y,pred,th,np.ones(len(t),bool)),matched=summarize(t,y,pred,th,adjust))
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,adjustable=adjust,**pred,**{"threshold_"+k:v for k,v in th.items()})
    print(json.dumps(result["pooled"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    args=p.parse_args()
    run(args.data,args.out)
