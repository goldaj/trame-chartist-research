"""Past arrival texture in the confirmed on-chain block, no prices or trades."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
from research.token_grammar.worldtoken_d1_839 import cond,freq
H=3600_000
def bins(x):return np.digitize(x,[4,8])

def frame(g,h,a):
    j=np.searchsorted(a,np.c_[g-2*H,g-H,g,g+H],side="right")-1
    j0,j1,k,j3=j.T
    valid=(j0>=0)&(g+H<=a[-1])
    ok=np.maximum(j0,0)
    valid&=(h[j3]-h[ok])==(j3-ok)
    nc=k-j1;pc=j1-j0
    valid&=(nc>=3)&(pc>=3)
    ix=np.flatnonzero(valid)
    age=g[ix]-a[k[ix]]
    def texture(u,v):
        q=a[u+1:v+1]
        return int(len(q)>=3 and 2*np.diff(q).max()>(q[-1]-q[0]))
    x=np.array([texture(j1[i],k[i]) for i in ix]);z=np.array([texture(j0[i],j1[i]) for i in ix])
    ctx=3*bins(nc[ix])+np.digitize(age,[10*60_000,30*60_000])
    return ix,bins(j3[ix]-k[ix]),ctx,x,z

def check():
    h=np.arange(12)
    a=np.array([0,12,23,39,50,59,65,68,70,130,160,181])*60_000
    g=np.array([120*60_000])
    p=frame(g,h,a)
    b=a.copy();b[-1]+=50*60_000
    q=frame(g,h,b)
    for x,y in zip(p,q):np.testing.assert_array_equal(x,y)
    # Same count and end age; compress two earlier interior arrivals.
    b=a.copy();b[6:9]=np.array([64,67,70])*60_000
    q=frame(g,h,b)
    assert p[0].tolist()==[0] and p[2].tolist()==q[2].tolist() and p[3][0]!=q[3][0]

def run():
    check()
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert len(book)==72693 and not amb
    h=np.array(sorted(book))
    at=np.array([book[i] for i in h])
    assert (np.diff(at)>=0).all()
    # Restrict confirmed-height records to those with six contiguous successors.
    a=at[6:]+H;present=(h[6:]-h[:-6])==6
    a,h=a[present],h[:-6][present]
    stamp=lambda x:int(np.datetime64(x,"ms").astype(int))
    g=np.arange(stamp("2020-01-01"),stamp("2020-12-01"),H)
    ix,y,key,x,z=frame(g,h,a);t=g[ix]
    split=stamp("2020-07-01")
    train=t+H<split-20*H;test=t>=split
    assert train.sum()>720 and test.sum()>720
    b=np.broadcast_to(freq(y[train],3),(len(y),3))
    c=cond(key,y,train,3,b)
    pred={"frequency":b,"count_age":c,"texture":cond(2*key+x,y,train,3,c),
          "lagged_texture":cond(2*key+z,y,train,3,c)}
    results={}
    for name,p in pred.items():
        v=p[test];w=y[test]
        results[name]={"exact":int((v.argmax(1)==w).sum()),"bits":float(-np.log2(v[np.arange(len(w)),w]).mean())}
    print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"bucket_observed":np.bincount(y[test],minlength=3).tolist(),
                      "scores":results,"source_sha256":PIN},sort_keys=True,indent=2))
if __name__=="__main__":run()
