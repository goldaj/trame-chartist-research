"""H1-1024: three rhythms without a common beat."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit



PROTOCOL="H1-1024-local-freeze"
W=96

def classify(d):
    a,b,c=d.T
    z=np.stack([np.gcd(a,b),np.gcd(a,c),np.gcd(b,c)],1)
    prim=np.gcd(z[:,0],c)==1
    return prim&(z>1).all(1),prim,(z==1).sum(1)==1

def cuts(a):
    prev=np.zeros((len(a),4),dtype=int);z=np.zeros((len(a),3),dtype=int)
    for k,j in enumerate(a.T,1):
        m=j!=0
        if not m.any():continue
        prev[m,:3]=prev[m,1:];prev[m,3]=k
        i=np.flatnonzero(m&(prev[:,0]>0))
        for n,b in enumerate(classify(np.diff(prev[i],axis=1))):
            q=i[b&(z[i,n]==0)]
            z[q,n]=k
    return z

def check():
    from itertools import permutations
    x=np.array([(a,b,c) for a in range(1,32) for b in range(1,32-a) for c in range(1,32-a-b)])
    assert np.count_nonzero(classify(x)[0])==6
    q=np.zeros((6,40),int)
    for i,d in enumerate(permutations((6,10,15))):q[i,np.r_[0,np.cumsum(d)]]=1
    np.testing.assert_equal(cuts(q)[:,0],32)
    assert not cuts(q[:,:31])[:,0].any()
    np.testing.assert_equal(cuts(q),cuts(-q))

def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1)
    open_=h[ix,0];close=h[ix,3]
    ok=(t[ix]==grid).all(1)&np.isfinite(open_).all(1)&np.isfinite(close).all(1)&(open_>0).all(1)&(close>0).all(1)
    b=np.log(close[ok]/open_[ok])
    return np.where(abs(b)>.0075,np.sign(b),0).astype(np.int8),ok

def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
    return np.c_[n/W,a.cumsum(1)[i,k]/d,(a==0).cumsum(1)[i,k]/d,(a>0).cumsum(1)[i,k]/d]*(n>0)[:,None]

def make(t,rows,end):
    a,ok=words(t,rows,end)
    f,r,b=cuts(a).T
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,r),one_pair=coords(a,b),matched=coords(a,r*(f>0)),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0
def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
