"""Weight minimum-escape parsing by volume."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
from research.token_grammar.minescape_h1 import dynamic as h1_dynamic
PROTOCOL="f4e42b580195e2d65d5a60b546715ff15904962e"
SEED=20261208

def dynamic(s,weights):
    n=s.shape[1];c=np.zeros((len(s),n+1),int);ways=np.ones_like(c);signed=np.zeros_like(c)
    for i in range(1,n+1):
        a=s[:,i-1]
        c[:,i]=c[:,i-1]+weights[:,i-1];ways[:,i]=ways[:,i-1];signed[:,i]=signed[:,i-1]+a*weights[:,i-1]*ways[:,i-1]
        rules=[]
        if i>=2: rules.append((2,(a!=0)&(a==s[:,i-2])))
        if i>=3: rules.append((3,(a!=0)&(a==-s[:,i-2])&(a==s[:,i-3])))
        for l,valid in rules:
            cd=c[:,i-l];lt=valid&(cd<c[:,i]);eq=valid&(cd==c[:,i])
            c[lt,i]=cd[lt]; ways[lt,i]=ways[lt,i-l];signed[lt,i]=signed[lt,i-l]
            ways[eq,i]+=ways[eq,i-l];signed[eq,i]+=signed[eq,i-l]
    return c,ways,signed


def pack(r,weights):
    s=np.sign(r).astype(int);n=s.shape[1];den=weights.sum(1)
    allc,allw,alls=dynamic(s,weights)
    c,c1,c2=allc[:,n],allc[:,n-1],allc[:,n-2]
    ways=allw[:,n];sg=alls[:,n]/ways
    a=s[:,-1];tail1=(a!=0)&(c1<=c)
    tail2=(a!=0)&(a==-s[:,-2])&(c2<=c)
    age=np.where(tail2,2,tail1.astype(int))
    best=np.minimum(c,np.minimum(np.where(tail1,c1,c),np.where(tail2,c2,c)))
    return np.c_[c/den,np.log2(ways)/16,sg/den,age/2,(c-best)/den],ways,age

def check():
    check_source()
    s=np.array([[1,1,1]])
    w=np.ones_like(s);a=dynamic(s,w)
    for x,y in zip(a,h1_dynamic(s)):np.testing.assert_equal(x,y)
    assert a[1][0,-1]>1
    w[0,0]=2;b=dynamic(s,w)
    assert b[1][0,-1]<a[1][0,-1]
    for x,y in zip(b,dynamic(s[:,:2],w[:,:2])):np.testing.assert_equal(x[:,:3],y)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    vv=1+(v>=1).astype(int)
    c,zc,ac=pack(r,vv);f,zf,af=pack(r,np.ones_like(vv));w,zw,aw=pack(r,vv[:,ii])
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],unit=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      multiplicity_changed=float(100*(zc[adj]!=zf[adj]).mean()),
      age_changed=float(100*(ac[adj]!=af[adj]).mean()),
      structure={k:dict(multiple_pct=float(100*(n_[adj]>1).mean()),average_normalized_cost=float(x_[adj,0].mean()),
        open_pct=float(100*(a_[adj]>0).mean())) for k,x_,n_,a_ in (("current",c,zc,ac),("unit",f,zf,af),("shuffled",w,zw,aw))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
