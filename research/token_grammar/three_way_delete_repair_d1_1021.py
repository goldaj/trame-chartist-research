"""D1-1021: pairwise one-deletion matches without common word."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1021-three-way-delete-repair-pre"
W=5
C=24
POW=2**np.arange(W-1,-1,-1)
def delete(w):return {w[:i]+w[i+1:] for i in range(len(w))}
def repairs(u,v,w):
 s=(u,v,w);d=[tuple(x[:i]+x[i+1:] for i in range(len(x))) for x in s]
 sync=sum(any(a==b for a,b in zip(d[i],d[j])) for i,j in [(0,1),(0,2),(1,2)])
 count=0
 for i in range(3):
    remain=set(d[(i+1)%3])&set(d[(i+2)%3])
    for j in range(len(u)):
        x=s[i];changed=x[:j]+str(1-int(x[j]))+x[j+1:]
        count+=bool(remain&delete(changed))
 return sync,count
def scan(a,b,c):
 f=p=g=y=0;e=0.;balance=0.;sy=rp=0
 for n in range(3,W+1):
    u,v,w=a[:n],b[:n],c[:n];U,V,T=delete(u),delete(v),delete(w)
    ab,ac,bc=U&V,U&T,V&T
    if not p and ab:p=n
    ok=U&V&T
    if not g and ok:g=n
    dif=[sum(m!=t for m,t in zip(x,z)) for x,z in [(u,v),(u,w),(v,w)]]
    if not y and max(dif)==1:y=n
    if not f and ab and ac and bc and not ok:
        f=n;e=sum(map(len,(ab,ac,bc)))/12
        balance=(sum(x.count('1') for z in (ab,ac,bc) for x in z)/(n-1)/sum(map(len,(ab,ac,bc))))*2-1
        sy,rp=repairs(u,v,w)
 return f,e,balance,p,g,y,sy,rp
WORDS=[format(n,'05b') for n in range(32)]
TABLE=np.array([scan(a,b,c) for a in WORDS for b in WORDS for c in WORDS])
def cuts(a,b,c):return TABLE[((a@POW)*32+(b@POW))*32+(c@POW)].T
def check():
 np.testing.assert_equal(np.bincount(TABLE[:,0].astype(int),minlength=6),[31016,0,0,768,672,312])
 assert scan('00100','10000','10100')[0]==3
 np.testing.assert_equal(TABLE[:,0],TABLE[::-1,0])
 z=TABLE[TABLE[:,0]>0]
 np.testing.assert_equal(np.bincount(z[:,6].astype(int)),[156,456,1140])
 np.testing.assert_equal(np.bincount(z[:,7].astype(int)),[0,0,192,24,1536])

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
    qs=[np.median(z[:,:C],axis=1) for z in (r,wick,v)]
    a,b,c=[(z[:,C:]>q[:,None]).astype(int) for z,q in zip((r,wick,v),qs)]
    x,y,z=[(z[:,C-1:-1]>q[:,None]).astype(int) for z,q in zip((r,wick,v),qs)]
    k,e,o,p,g,u,sy,rp=cuts(a,b,c); l,le,lo,_,_,_,ls,lr=cuts(x,y,z)
    context=np.c_[np.ones(len(a)),a.mean(1),b.mean(1),c.mean(1),np.mean(a!=b,axis=1),np.mean(a!=c,axis=1),np.mean(b!=c,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,e,o,a=0,b=0):
        return np.c_[t/W,e,o,np.broadcast_to(a,t.shape)/2,np.broadcast_to(b,t.shape)/4]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,e,o,sy,rp),nopair=token(k,e,o),sync_only=token(k,e,o,sy),repair_only=token(k,e,o,zero,rp),nodesc=token(k,e,zero),lag=token(l,le,lo,ls,lr),matched=token(k,np.where(va,le,0),np.where(va,lo,0),np.where(va,ls,0),np.where(va,lr,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),pair=token(p,zero,zero),consensus=token(g,zero,zero),synchronous=token(u,zero,zero)).items():
        r=np.zeros((len(end),context.shape[1]+5));r[valid]=np.c_[context,val];out[name]=r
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
        mon=has[ii]; arm_active=has&(z[:,-5]>0); counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()),active_train=int((long&arm_active).sum()),active_short=int((short&arm_active).sum()),active_early=int((early&arm_active).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any() and (name=='histogram' or (train&arm_active).sum()>=40):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-5]*W).astype(int)).tolist(),sync_hist=np.bincount(np.rint(mat["front"][ii,-2]*2).astype(int)).tolist(),repair_hist=np.bincount(np.rint(mat["front"][ii,-1]*4).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))





