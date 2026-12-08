"""Minimum escape cost of an immutable prefix grammar."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
PROTOCOL="51d2c50e9145d800f365bf8cefe502cb3fe40dc6"
SEED=20261208
N=16

def dynamic(s):
    n=s.shape[1];c=np.zeros((len(s),n+1),int);ways=np.ones_like(c);signed=np.zeros_like(c)
    for i in range(1,n+1):
        a=s[:,i-1]
        c[:,i]=c[:,i-1]+1;ways[:,i]=ways[:,i-1];signed[:,i]=signed[:,i-1]+a*ways[:,i-1]
        rules=[]
        if i>=2: rules.append((2,(a!=0)&(a==s[:,i-2])))
        if i>=3: rules.append((3,(a!=0)&(a==-s[:,i-2])&(a==s[:,i-3])))
        for l,valid in rules:
            cd=c[:,i-l];lt=valid&(cd<c[:,i]);eq=valid&(cd==c[:,i])
            c[lt,i]=cd[lt]; ways[lt,i]=ways[lt,i-l];signed[lt,i]=signed[lt,i-l]
            ways[eq,i]+=ways[eq,i-l];signed[eq,i]+=signed[eq,i-l]
    return c,ways,signed

def greedy(s,n):
    i=np.zeros(len(s),int);c=i.copy();sg=i.copy();rows=np.arange(len(s))
    for _ in range(n):
        live=i<n
        a=s[rows,np.minimum(i,n-1)];b=s[rows,np.minimum(i+1,n-1)];d=s[rows,np.minimum(i+2,n-1)]
        step=np.where((i+2<n)&(a!=0)&(a==-b)&(a==d),3,
                      np.where((i+1<n)&(a!=0)&(a==b),2,1))
        m=live&(step==1);c[m]+=1;sg[m]+=a[m];i+=step*live
    return c,sg

def token(r,is_greedy=False):
    s=np.sign(r).astype(int);n=s.shape[1]
    if is_greedy:
        c,sg=greedy(s,n); c1,_=greedy(s,n-1);c2,_=greedy(s,n-2);ways=np.ones(len(s),int)
    else:
        allc,allw,alls=dynamic(s)
        c,c1,c2=allc[:,n],allc[:,n-1],allc[:,n-2]
        ways=allw[:,n];sg=alls[:,n]/ways
    a=s[:,-1];tail1=(a!=0)&(c1<=c)
    tail2=(a!=0)&(a==-s[:,-2])&(c2<=c)
    age=np.where(tail2,2,tail1.astype(int))
    best=np.minimum(c,np.minimum(np.where(tail1,c1,c),np.where(tail2,c2,c)))
    return np.c_[c/16,np.log2(ways)/16,sg/16,age/2,(c-best)/16]

def check():
    check_source()
    w=np.array([[1,1,-1,1]])
    c,ways,sg=dynamic(w)
    assert c[0,-1]==1 and greedy(w,4)[0][0]==2
    for i,v in enumerate(dynamic(w[:,:2])):
        np.testing.assert_equal(v,(c,ways,sg)[i][:,:3])
    assert token(np.array([[0,0,1,-1]]))[0,3]==1
    assert token(np.array([[0,0,1,-1]]))[0,4]>0

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x=token(r);f=token(r,True);w=token(r[:,ix])
    den=np.maximum(np.median(abs(r),1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],greedy=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      parses={k:dict(mean_escape=float(16*v[adj,0].mean()),multiple_pct=float(100*(v[adj,1]>0).mean()),
        open_suffix_pct=float(100*(v[adj,3]>0).mean()),mean_open_saving=float(16*v[adj,4].mean()))
        for k,v in (("current",x),("greedy",f),("shuffled",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
