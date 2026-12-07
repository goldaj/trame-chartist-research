"""Test distances to six frozen sign words, with and without timing deformation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a7387dea676e5ad1750d9a0ef58c55bf60dfe348"
PROTO=np.array([[1]*12,[-1]*12,[-1]*6+[1]*6,[1]*6+[-1]*6,[1,-1]*6,[-1,1]*6])
SWAP=np.array([1,0,3,2,5,4])

def costs(words,edit):
    n=len(words)
    if not edit: return (words[:,None,:]!=PROTO[None,:,:]).mean(2)
    prev=[np.full((n,6),j,np.int16) for j in range(13)]
    for i in range(1,13):
        nxt=[np.full((n,6),i,np.int16)]
        for j in range(1,13):
            mismatch=(words[:,i-1,None]!=PROTO[None,:,j-1]).astype(np.int16)
            nxt.append(np.minimum(np.minimum(prev[j],nxt[-1])+1,prev[j-1]+2*mismatch))
        prev=nxt
    return prev[-1]/24

def grab(t,x,o):
    wanted=o[:,None]-np.arange(12,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    ok=(t[i]==wanted).all(1)
    r=np.round(np.log(x[i][...,3]/x[i][...,0]),12)
    med=np.maximum(np.median(abs(r),axis=1),1e-14)
    v=r/med[:,None]
    return np.sign(v).astype(np.int8),v,ok

def check():
    w=PROTO[[2,4]]
    np.testing.assert_equal(w.sum(1),[0,0]); assert not np.array_equal(costs(w,True)[0],costs(w,True)[1])
    s=np.roll(PROTO[[4]],1,axis=1)
    assert costs(s,True)[0,4]<costs(s,False)[0,4]
    np.testing.assert_array_equal(costs(-w,True),costs(w,True)[:,SWAP])
    t=np.arange(20)*tr.H1; o=t[[18]]
    x=np.ones((20,5));x[:,3]=np.exp(np.arange(20)*.001)
    z,r,b=grab(t,x,o); x[18:,:4]*=np.array([3,5,7,9]); x[:18,:4]*=2
    zz,rr,bb=grab(t,x,o)
    assert b.all() and bb.all();np.testing.assert_equal(z,zz);np.testing.assert_equal(r,rr)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);z,r,ok=grab(ht,hx,t-tr.H1)
    j=np.r_[np.random.default_rng(20261207).permutation(11),11]
    cr=costs(z,True);hard=costs(z,False);ctl=costs(z[:,j],True)
    marg=np.c_[z.mean(1),(z==0).mean(1),np.clip(abs(r).mean(1),0,4)/4,z[:,-1]]
    obs=dict(cross=np.c_[marg,cr],hard=np.c_[marg,hard],placebo=np.c_[marg,ctl],margins=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    shapes={}
    for k,row in (("edit",cr),("hard",hard),("placebo",ctl)):
        a=row[adj];u=(a==a.min(1,keepdims=True)).sum(1)==1
        shapes[k]=dict(ties=int((~u).sum()),unique=np.bincount(a[u].argmin(1),minlength=6).tolist())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      grammar=PROTO.tolist(),nearest=shapes,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
