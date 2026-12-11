"""D1-1017: Kendall endpoint disagreement with jackknife."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1017-kendall-wide-pre"
W=9
C=24
POW=3**np.arange(W)
def scan(w):
    k=0;v=[0]*W;stop=weak=direction=margin=gap=ws=wk=fs=fm=fg=0
    for j in range(1,W):
        for i in range(j):
            z=(w[j]>w[i])-(w[j]<w[i]);k+=z;v[i]+=z;v[j]+=z
        d=(w[j]>w[0])-(w[j]<w[0])
        if j<3 or not d or d*k>=0:continue
        if not weak:weak=j+1;ws=d;wk=abs(k)
        m=min(-d*(k-v[i]) for i in range(j+1))
        if m>0:
            if not stop:stop=j+1;direction=d;margin=m;gap=abs(k)
            if j==W-1:fs=d;fm=m;fg=abs(k)
    return stop,direction,margin,gap,weak,ws,wk,fs,fm,fg
TABLE=np.array([scan([(n//(3**i))%3 for i in range(W)]) for n in range(3**W)])
def cuts(w):
    return TABLE[(w@POW)].T
def check():
    k=TABLE[:,0]
    np.testing.assert_equal(np.bincount(k,minlength=10),[18895,0,0,0,0,0,0,180,192,416])
    assert (TABLE[:,4]>0).sum()==3774
    np.testing.assert_equal(TABLE[:,0],TABLE[::-1,0])
    np.testing.assert_equal(np.bincount(TABLE[k>0,2]),[0,436,172,122,20,34,0,4])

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
    k,d,m,g,w,wd,wk,fs,fm,fg=cuts(x);l,ld,lm,lg,*_=cuts(xl);vk,vd,vm,vg,*_=cuts(y)
    context=np.c_[np.ones(len(x)),x.mean(1)/2,y.mean(1)/2,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,m,g):
        return np.c_[t/W,d,m/28,g/36]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,d,m,g),nomargin=token(k,d,zero,g),weak=token(w,wd,zero,wk),lag=token(l,ld,lm,lg),matched=token(k,np.where(va,ld,0),np.where(va,lm,0),np.where(va,lg,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),volume=token(vk,vd,vm,vg),fixed=token(np.where(fs!=0,W,0),fs,fm,fg),flatduration=token(np.where(k>0,W,0),d,m,g)).items():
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
        mon=has[ii]; arm_active=has&(z[:,-4]>0); counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()),active_train=int((long&arm_active).sum()),active_short=int((short&arm_active).sum()),active_early=int((early&arm_active).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any() and (name=='histogram' or (train&arm_active).sum()>=40):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,margin_hist=np.bincount(np.rint(mat["front"][ii,-2]*28).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))

