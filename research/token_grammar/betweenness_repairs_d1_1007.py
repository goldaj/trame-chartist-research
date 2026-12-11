"""D1-1007: orders satisfying all but one clause."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1007-betweenness-repairs-pre"
W=8
C=24
from itertools import permutations
L=[(i,j) for i in range(4) for j in range(4) if j!=i]
ORD=[p for p in permutations(range(4)) if p[0]<p[3]]
ALLOW=[sum(1<<j for j,p in enumerate(ORD) if [a for a in p if a!=o][1]==i) for o,i in L]
def tables():
    sat=np.full(4096,4095,int);direct=np.zeros(4096,bool);kind=np.zeros(4096,int)
    missing=np.zeros(4096,int); n=np.zeros(4096,int);spec=np.zeros(4096,int)
    for m in range(1,4096):
        bit=m&-m;sat[m]=sat[m^bit]&ALLOW[bit.bit_length()-1]
        g=[(m>>(3*i))&7 for i in range(4)]
        n[m]=int(sat[m]).bit_count();spec[m]=sum(x!=0 for x in g)
        direct[m]=any(x&(x-1) for x in g)
        if not sat[m] and not direct[m]:
            js=[j for j in range(12) if m&(1<<j)]
            if all(sat[m^(1<<j)] for j in js):
                kind[m]=len(js)
                if len(js)==3:missing[m]=g.index(0)+1
    n[0]=12
    return sat,direct,kind,missing,n,spec
TABLE=tables()
SAT=TABLE[0]
REPAIRS=np.zeros(4096,int)
for state in np.flatnonzero(TABLE[2]==3):
    REPAIRS[state]=sum(int(SAT[state^(1<<j)]).bit_count() for j in range(12) if state&(1<<j))
def cuts(x,y):
    sat,direct,kind,missing,n,spec=TABLE
    M=np.bitwise_or.accumulate(1<<(3*x+y),axis=1)
    def first(w):
        return np.where(w.any(1),w.argmax(1)+1,0)
    fail=first(sat[M]==0)
    i=np.arange(len(fail));m=M[i,np.maximum(fail,1)-1]
    k=np.where((fail>0)&(kind[m]==3),fail,0)
    p=M[i,np.maximum(k-2,0)]
    return k,np.where(k,missing[m],0),np.where(k,n[p],0),fail,first(direct[M]),first(spec[M]>=3),first(n[M]==1),np.where(k,REPAIRS[m],0)
def check():
    sat,direct,kind,missing,n,spec=TABLE
    np.testing.assert_equal(np.bincount(REPAIRS[kind==3]),[0,0,0,32,24,0,4])
    assert (kind==3).sum()==60 and not np.isin(kind,[1,2,4]).any()
    w=(np.arange(12**5)[:,None]//(12**np.arange(5)))%12
    k,*_=cuts(w//3,w%3)
    np.testing.assert_equal(np.bincount(k,minlength=6),[181512,0,0,51840,12960,2520])
    x,y=np.array([[8,3,0,1],[8,3,0,11]])//3,np.array([[8,3,0,1],[8,3,0,11]])%3
    np.testing.assert_equal(cuts(x,y)[0],[3,3])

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
    v=v[valid]
    qv=np.quantile(v[:,:C],[1/3,2/3],axis=1).T
    qr=np.quantile(r[:,:C],[.25,.5,.75],axis=1).T
    x=np.sum(r[:,C:,None]>qr[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2)
    yl=np.sum(v[:,C-1:-1,None]>qv[:,None,:],axis=2)
    k,p,n,f,d,g,u,repair=cuts(x,y)
    l,lp,ln,_,_,_,_,lr=cuts(x,yl)
    m=np.c_[np.ones(len(x)),x.mean(1)/3,y.mean(1)/2,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    zero=np.zeros(len(k),int)
    def token(t,p,n,r=0):
        return np.c_[t/W,np.where(p>0,(p-2.5)/1.5,0),n/12,np.broadcast_to(r,t.shape)/12,zero]
    ml=(l>0)&(l<=k)
    for name,val in dict(front=token(k,p,n,repair),norepair=token(k,p,n),lag=token(l,lp,ln,lr),matched=token(k,np.where(ml,lp,0),np.where(ml,ln,0),np.where(ml,lr,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),anyconflict=token(f,zero,zero),direct=token(d,zero,zero),third=token(g,zero,zero),singleton=token(u,zero,zero),ordercount=token(k,zero,n)).items():
        z=np.zeros((len(end),m.shape[1]+5));z[valid]=np.c_[m,val];out[name]=z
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,repair_hist=np.bincount(np.rint(mat["front"][ii,-2]*12).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
