"""D1-865 ambiguous two-sided excursion boundary."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def score(code):
    # Strong symbols are fixed; weak symbols can move either way or hold.
    n,w=code.shape
    cut=np.zeros(n); one=np.zeros(n)
    up=np.zeros((n,w+2),bool); dn=up.copy()
    up[:,0]=dn[:,0]=True
    trace=np.zeros((n,w,2),bool)
    def walk(v,c):
        wide=c==0
        pos=np.zeros_like(v);pos[:,1:]=v[:,:-1]
        neg=np.zeros_like(v);neg[:,:-1]=v[:,1:]
        return (pos&((c>0)|wide)[:,None])|(neg&((c<0)|wide)[:,None])|(v&wide[:,None])
    strong=np.zeros(n,int)
    for k,c in enumerate(code.T,1):
        up,dn=walk(up,c),walk(dn,-c);strong+=(c!=0)
        if k>=4:
            u=up[:,0]&(strong>=2);d=dn[:,0]&(strong>=2)
            trace[:,k-1,0]=u;trace[:,k-1,1]=d
            cut[(cut==0)&u&d]=k
            one[(one==0)&(u|d)]=k
        up[:,0]=False;dn[:,0]=False
    return cut,one,trace

def features(code,b):
    k=np.arange(1,code.shape[1]+1)
    inside=k[None,:]<=b[:,None]
    return np.column_stack([b/8,(code*inside).sum(1)/8,((code==0)&inside).sum(1)/8])

def make_days(t,p,end):
    ds=t[t%tr.DAY==0]
    ii=np.minimum(np.searchsorted(t,ds[:,None]+3600*np.arange(24)),len(t)-1)
    ix=np.minimum(np.searchsorted(ds,end[:,None]-tr.DAY*np.arange(8,0,-1)),len(ds)-1)
    g=(t[ii]==ds[:,None]+3600*np.arange(24)).all(1)&np.isfinite(p[ii]).all((1,2))
    op=p[ii[:,0],0][ix];cl=p[ii[:,-1],3][ix]
    ok=g[ix].all(1)&(ds[ix]==end[:,None]-tr.DAY*np.arange(8,0,-1)).all(1)&(op>0).all(1)&(cl>0).all(1)
    r=np.divide(cl,op,out=np.ones_like(cl),where=op>0)
    code=np.where(r>np.exp(.004),1,np.where(r<np.exp(-.004),-1,0))
    cut,one,_=score(code)
    perm=code[:,[0,2,4,6,1,3,5,7]]
    pc,_,_=score(perm)
    return {"dual":features(code,cut),"one":features(code,one),"order_control":features(perm,pc),
            "fixed":features(code,np.full(len(code),8))},ok

def check():
    from itertools import product
    rows=np.array(list(product((-1,0,1),repeat=6)))
    _,_,t=score(rows)
    for i,word in enumerate(rows):
        for k in range(4,7):
            pre=word[:k]
            for j,s in enumerate((1,-1)):
                opts=[(-1,0,1) if c==0 else (s*c,) for c in pre]
                witness=sum(pre!=0)>=2 and any(
                    a[-1]==0 and min(a[:-1])>0 for a in map(np.cumsum,product(*opts)))
                assert t[i,k-1,j]==witness
    assert np.array_equal(score(rows)[2],score(np.c_[rows,np.ones(len(rows),int)])[2][:,:6])

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete=make_days(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("dual_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
