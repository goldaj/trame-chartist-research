"""Measure next-letter modeling separately from the next-day directional signal."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
from research.token_grammar.dualdict_d1 import letter,enrich
PROTOCOL="5f7cdfcb010b226a7609ec493e10499c2809ae1c"

def surprise(t,z,ok,minimum=90):
    target=z[:,4:]
    near=z[:,2:14]*10+z[:,3:15]
    lag=z[:,:12]*10+z[:,1:13]
    c=np.zeros(10);x=np.zeros((100,10));w=np.zeros_like(x)
    ll=np.zeros((len(z),3,12));top=np.zeros_like(ll,dtype=bool);used=np.zeros(len(z),bool)
    cursor=0;n=0
    for i,close in enumerate(t):
        while cursor<i and t[cursor]<=close-20*tr.DAY:
            if ok[cursor]:
                row=target[cursor]
                np.add.at(c,row,1); np.add.at(x,(near[cursor],row),1); np.add.at(w,(lag[cursor],row),1)
                n+=1
            cursor+=1
        if n<minimum or not ok[i]:continue
        used[i]=True
        a=(c+1)/(c.sum()+10)
        desc=[np.broadcast_to(a,(12,10))]
        for counts,ctx in ((x,near[i]),(w,lag[i])):
            v=counts[ctx]+10*a
            desc.append(v/v.sum(1,keepdims=True))
        for j,v in enumerate(desc):
            ll[i,j]=-np.log2(v[np.arange(12),target[i]])
            top[i,j]=v.argmax(1)==target[i]
    return ll,top,used

def check():
    check_source()
    t=np.arange(100)*tr.DAY
    x=np.tile(np.arange(16)%10,(100,1)); a=np.ones(100,bool)
    ll,z,ok=surprise(t,x,a,8)
    assert np.flatnonzero(ok)[0]==27 and ll[ok,1].mean()<ll[ok,0].mean()
    x[80:]=(x[80:]+1)%10
    v,_,k=surprise(t,x,a,8)
    np.testing.assert_array_equal(ll[:80],v[:80])
    np.testing.assert_array_equal(ok,k)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    z=letter(r); hi=(v>1).astype(int); b=enrich(z,hi)
    marg=np.c_[np.column_stack([(z==k).mean(1) for k in (-2,-1,0,1,2)]),hi.mean(1)]
    ll,top,ready=surprise(t,b,ok)
    nat=ll[:,0]
    features=lambda m: np.c_[m.mean(1),m[:,-1]]
    state=np.c_[marg,features(nat)]
    obs=dict(cross=np.c_[state,features(ll[:,1]-nat)],unigram=state,
             lagged=np.c_[state,features(ll[:,2]-nat)],inventory=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ready&(t<start-20*tr.DAY); ev=ready&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      letter_order=["unigram","recent_suffix","older_suffix"],letter_cases=int(ready.sum()*12),
      letter_bpc=ll[ready].mean((0,2)).tolist(),letter_top1=top[ready].mean((0,2)).tolist(),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
