"""H1-955 stopping on Simpson-style volume and body correlation reversal."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def corr(x,y):
    a=x-x.mean(1,keepdims=True);b=y-y.mean(1,keepdims=True)
    den=np.sqrt((a*a).sum(1)*(b*b).sum(1))
    return np.divide((a*b).sum(1),den,out=np.zeros(len(a)),where=den>0)

def signature(x,y,interlaced=False):
    a=np.zeros((len(x),6));loose=a.copy()
    for k in (8,10,12):
        h1,h2=(slice(0,k,2),slice(1,k,2)) if interlaced else (slice(0,k//2),slice(k//2,k))
        l=corr(x[:,h1],y[:,h1]);r=corr(x[:,h2],y[:,h2]);p=corr(x[:,:k],y[:,:k])
        loc=(np.sign(l)==np.sign(r))&(np.minimum(abs(l),abs(r))>=.1)
        reversal=loc&(p*np.sign(l)<=-.1)
        fields=np.column_stack([np.full(len(x),k/12),l,r,p,
            np.tanh(x[:,:k].mean(1)/.004),
            np.tanh(y[:,h1].mean(1)-y[:,h2].mean(1))])
        m=(a[:,0]==0)&reversal;m2=(loose[:,0]==0)&loc
        a[m]=fields[m];loose[m2]=fields[m2]
    return a,loose,fields

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("rev","loc","age","weave","fixed")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix]
        o=p[:,:,0];c=p[:,:,3];v=p[:,:,4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(o>0).all(1)&(c>0).all(1)&(v>0).all(1)
        x=np.log(np.divide(c,o,out=np.ones_like(o),where=(o>0)&(c>0)))
        v=np.log(np.where(v>0,v,1.))
        a,b,d=signature(x,v)
        mat["rev"][s]=a;mat["loc"][s]=b;mat["fixed"][s]=d
        z=a.copy();z[:,1:4]=0;mat["age"][s]=z
        mat["weave"][s]=signature(x,v,True)[0]
    return mat,ok

def check():
    x=np.array([[0,1,2,3,10,11,12,13,30,31,32,33]],float)
    y=np.array([[10,11,12,13,0,1,2,3,30,31,32,33]],float)
    z,p,_=signature(x,y)
    assert z[0,0]==8/12 and p[0,0]==8/12
    a,_,_=signature(12*x,2*y+10)
    np.testing.assert_allclose(z[:,:4],a[:,:4])
    x[:,8:]=-512;y[:,8:]=1921
    np.testing.assert_array_equal(signature(x,y)[0],z)
    assert signature(x,x)[0][0,0]==0
    rng=np.random.default_rng(20261210)
    p,q=rng.normal(size=(64,12)),rng.normal(size=(64,12))
    for k in (4,5,6,8,10,12):
        cmp=np.array([np.corrcoef(u,v)[0,1] for u,v in zip(p[:,:k],q[:,:k])])
        np.testing.assert_allclose(corr(p[:,:k],q[:,:k]),cmp,atol=1e-14)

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
    mat,complete=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("rev_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
