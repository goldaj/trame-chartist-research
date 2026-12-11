"""D1-1013: periodic phase versus last-two-context symbol."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1013-second-order-period-pre"
W=12
C=24
POW=1<<np.arange(12)
def scan(w):
    out=[[0,0] for _ in range(4)]; one=[[0,0] for _ in range(2)]
    first=short=longk=bad=mode=0
    for i in range(1,len(w)):
        c=w[i-1];z=w[i];one[c][z]+=1
        if not first and all(one[c]):first=i+1
        if i<2:continue
        j=2*w[i-2]+c
        out[j][z]+=1
        if not bad and all(out[j]):bad=i+1
        if not bad:
            for c in range(2):
                for v in range(2):
                    if not short and out[c][v] and out[c+2][1-v]:short=i+1
                    if not longk and out[c][v]>=2 and out[c+2][1-v]>=2:longk=i+1;mode=1+2*c+v
    period=phase=disagree=0
    if longk:
        q=w[:longk]
        period=next(p for p in range(1,len(q)+1) if all(q[j]==q[j-p] for j in range(p,len(q))))
        phase=2*q[len(q)%period]-1
        table={tuple(q[j-2:j]):q[j] for j in range(2,len(q))}
        z=table[tuple(q[-2:])]
        disagree=int(z!=q[len(q)%period])
    return longk,mode,short,first,bad,period,phase,disagree
TABLE=np.array([scan([(n>>i)&1 for i in range(12)]) for n in range(4096)])
def cuts(w):
    return TABLE[(w@POW)].T
def check():
    k=TABLE[:,0]
    np.testing.assert_equal(np.bincount(k,minlength=13),[3888,0,0,0,0,0,0,64,128,16,0,0,0])
    np.testing.assert_equal(np.bincount(TABLE[k>0,5]),[0,0,0,128,48,0,0,32])
    assert TABLE[:,-1].sum()==32
    x=np.array([[0,0,1,0,0,1,0,0,0,1,0,0],[0,0,1,0,0,1,0,0,1,0,1,1]])
    np.testing.assert_equal(cuts(x)[0],[8,8])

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
    med=np.median(r[:,:C],axis=1);mv=np.median(v[:,:C],axis=1)
    x=r[:,C:]>med[:,None]; y=v[:,C:]>mv[:,None]; lag=r[:,C-1:-1]>med[:,None]
    p=wick[:,C:]>np.median(wick[:,:C],axis=1)[:,None]
    k,m,once,f,s,pd,ph,ds=cuts(x); b,lm,_,_,_,ld,lh,ls=cuts(lag); wk,wm,*_=cuts(p); vk,vm,*_=cuts(y)
    context=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,m,d=0,h=0,s=0):
        return np.c_[t/W,np.where(m>0,np.where(m>=3,1,-1),0),np.broadcast_to(d,t.shape)/W,np.broadcast_to(h,t.shape),np.broadcast_to(s,t.shape)]
    for name,val in dict(front=token(k,m,pd,ph,ds),noperiod=token(k,m),periodonly=token(k,m,pd),phaseonly=token(k,m,0,ph),lag=token(b,lm,ld,lh,ls),matched=token(k,np.where((b>0)&(b<=k),lm,0),np.where((b>0)&(b<=k),ld,0),np.where((b>0)&(b<=k),lh,0),np.where((b>0)&(b<=k),ls,0)),duration=token(k,zero),histogram=token(zero,zero),once=token(once,zero),order1=token(f,zero),order2fail=token(s,zero),wick=token(wk,wm),volume=token(vk,vm)).items():
        z=np.zeros((len(end),context.shape[1]+5));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-5]>0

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,period_hist=np.bincount(np.rint(mat["front"][ii,-3]*W).astype(int)).tolist(),clock_disagreement=int((mat["front"][ii,-1]>0).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
