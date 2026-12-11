"""D1-1016: Kendall endpoint disagreement with jackknife."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1016-kendall-endpoint-leave-one-pre"
W=7
C=24
POW=3**np.arange(W)
def comp(w):
    return sum((y>x)-(y<x) for i,x in enumerate(w) for y in w[i+1:])
def scan(w):
    stop=weak=0;direction=margin=gap=ws=wk=0
    for i in range(4,W+1):
        p=w[:i];d=(p[-1]>p[0])-(p[-1]<p[0]);ks=comp(p)
        if not d or d*ks>=0:continue
        if not weak:weak=i;ws=d;wk=abs(ks)
        j=min(-d*comp(p[:x]+p[x+1:]) for x in range(i))
        if not stop and j>0:stop=i;direction=d;margin=j;gap=abs(ks)
    return stop,direction,margin,gap,weak,ws,wk
TABLE=np.array([scan([(n//p)%3 for p in (1,3,9,27,81,243,729)]) for n in range(2187)])
def cuts(w):
    return TABLE[(w@POW)].T
def check():
    k=TABLE[:,0]
    np.testing.assert_equal(np.bincount(k,minlength=8),[2167,0,0,0,0,0,0,20])
    assert (TABLE[:,4]>0).sum()==166
    assert (TABLE[k>0,4]==6).sum()==2
    assert scan([0,2,2,1,0,0,1])==(7,1,1,4,7,1,4)
    np.testing.assert_equal(TABLE[:,0],TABLE[::-1,0])

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    r=np.log(c/o); wick=np.log(h/np.maximum(o,c))-np.log(np.minimum(o,c)/l)
    qc=np.quantile(r[:,:C],[1/3,2/3],axis=1).T
    qv=np.quantile(v[:,:C],[1/3,2/3],axis=1).T
    x=np.sum(r[:,C:,None]>qc[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2)
    xl=np.sum(r[:,C-1:-1,None]>qc[:,None,:],axis=2)
    k,d,m,g,w,wd,wk=cuts(x);l,ld,lm,lg,*_=cuts(xl);vk,vd,vm,vg,*_=cuts(y)
    context=np.c_[np.ones(len(x)),x.mean(1)/2,y.mean(1)/2,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,m,g):
        return np.c_[t/W,d,m/15,g/21]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,d,m,g),nomargin=token(k,d,zero,g),weak=token(w,wd,zero,wk),lag=token(l,ld,lm,lg),matched=token(k,np.where(va,ld,0),np.where(va,lm,0),np.where(va,lg,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),volume=token(vk,vd,vm,vg)).items():
        z=np.zeros((len(end),context.shape[1]+4));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,margin_hist=np.bincount(np.rint(mat["front"][ii,-2]*15).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))