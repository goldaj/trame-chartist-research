"""D1-997: opposing movement at the same swap-cost boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-997-adjacent-swap-cancellation-pre"
W=12
C=24
def cuts(x,y):
    d=x-y;s=np.cumsum(d,axis=1);m=np.cumsum(s,axis=1);u=np.cumsum(abs(s),axis=1);h=np.cumsum(abs(d),axis=1)
    eq=(s==0)&(h>0)
    def first(w):
        return np.where(w.any(1),w.argmax(1)+1,0)
    f=first(eq&(u>h));k=first(eq);z=first(eq&(abs(m)>h))
    i=np.arange(len(x));j=np.maximum(f,1)-1
    return f,(u-h)[i,j]*(f>0),k,z,m[i,j]*(f>0),((u-abs(m))//2)[i,j]*(f>0)
def check():
    words=((np.arange(512)[:,None]>>np.arange(9))&1).astype(int)
    a=np.repeat(words,512,axis=0);b=np.tile(words,(512,1))
    f,e,k,z,m,opp=cuts(a,b)
    np.testing.assert_equal(np.bincount(f),[200224,0,0,0,8192,11264,11008,10880,10616,9960])
    assert ((f>0)&(m==0)).sum()==16 and (opp>0).sum()==3212
    assert (f>=k).all() if (f>0).all() else not ((f>0)&(f<k)).any()

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[valid]>0,np.log(c[valid]/o[valid]),0.)
    med=np.median(r[:,:C],axis=1)[:,None]
    x=(v[valid,C:]>np.median(v[valid,:C],axis=1)[:,None]).astype(int)
    y=(r[:,C:]>med).astype(int)
    ylag=(r[:,C-1:-1]>med).astype(int)
    a,s,k,z,ori,opp=cuts(x,y);b,twin,_,_,_,lagopp=cuts(x,ylag)
    s=s/(W**2);twin=twin/(W**2)
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig,extra=None):
        zero=np.zeros(len(k))
        return np.c_[k/W,sig,zero if extra is None else extra,zero,zero]
    for name,val in dict(front=token(a,s,opp/(W**2)),old=token(a,s),presence=token(a,s,(opp>0).astype(float)),lag=token(b,twin,lagopp/(W**2)),matched=token(a,s,np.where((b>0)&(b<=a),lagopp/(W**2),0)),duration=token(a,0*s),histogram=token(0*a,0*s),mass=token(k,0*s),signed=token(z,0*s),same_signed=token(a,np.abs(ori)/(W**2))).items():
        z=np.zeros((len(end),m.shape[1]+5));z[valid]=np.c_[m,val];out[name]=z
    good=np.zeros(len(end),bool);good[valid]=opp>0
    return out,valid,out["front"][:,-5]>0,good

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
    mat,complete,active,opposed=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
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
    pack=dict(protocol=PROTOCOL,opposition_monitor=int(opposed[ii].sum()),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
