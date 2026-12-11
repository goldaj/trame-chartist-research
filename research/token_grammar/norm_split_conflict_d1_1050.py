"""D1-1050: competing absolute and square-loss change points."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1050-norm-split-conflict-pre"
from functools import lru_cache
W=10
C=24
U=27720
POW=3**np.arange(W-1,-1,-1)
@lru_cache(maxsize=None)
def cost(n,a,b):
    # a counts 0, b counts 1, remaining entries are 2.
    c=n-a-b
    med=0 if 2*a>=n else (1 if 2*(a+b)>=n else 2)
    s=b+2*c
    return a*abs(med)+b*abs(1-med)+c*abs(2-med),(n*(b+4*c)-s*s)*(U//n)
@lru_cache(maxsize=None)
def minima(w):
    at,bt=w.count('0'),w.count('1')
    av=bv=0;cells=[]
    for j in range(1,len(w)-1):
        av+=w[j-1]=='0';bv+=w[j-1]=='1'
        if j<2:continue
        x,y=cost(j,av,bv);a,b=cost(len(w)-j,at-av,bt-bv)
        cells.append((j,x+a,y+b))
    lo1=min(z[1] for z in cells);lo2=min(z[2] for z in cells)
    A=[j for j,x,_ in cells if x==lo1];B=[j for j,_,y in cells if y==lo2]
    gap=B[-1]-A[0] if B[-1]<A[0] else (B[0]-A[-1] if A[-1]<B[0] else 0)
    return lo1,lo2,gap,not set(A).isdisjoint(B)
def scan(w):
    e=0;front=(0,0,0,0)
    for n in range(6,min(len(w),W)+1):
        z=w[:n];a,b,g,agree=minima(z)
        aa,bb=cost(n,z.count('0'),z.count('1'))
        if agree and a<aa and b<bb and not e:e=n
        if g and not front[0]:front=(n,a,b,g)
        if e and front[0]:break
    return *front,e
def tern(i):
    w=''
    for _ in range(W):w=str(i%3)+w;i//=3
    return w
TABLE=np.array([scan(tern(i)) for i in range(3**W)])
def cuts(w):return TABLE[w@POW].T
def check():
    np.testing.assert_equal(np.bincount(TABLE[:,0],minlength=W+1),[45785,0,0,0,0,0,3888,2268,2286,2226,2596])
    assert scan('0011000110')[:4]==(10,3,55440,-5)
    assert scan('0110001100')[:4]==(10,3,55440,5)
def disjoint(origins,unit):
    if len(origins)==0:return 0
    n=0;last=origins[0]-W*unit
    for x in origins:
        if x-last>=W*unit:n+=1;last=x
    return n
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
    def tert(body,span):
        return 1+(body>.1*span).astype(int)-(body<-.1*span).astype(int)
    a=tert(c[:,C:]-o[:,C:],h[:,C:]-l[:,C:])
    x=tert(c[:,C-1:-1]-o[:,C-1:-1],h[:,C-1:-1]-l[:,C-1:-1])
    wick_up=h[:,C:]-np.maximum(o[:,C:],c[:,C:])
    wick_down=np.minimum(o[:,C:],c[:,C:])-l[:,C:]
    b=tert(wick_up-wick_down,h[:,C:]-l[:,C:])
    k,d,g,p,s=cuts(a);l,ld,lg,lp,_=cuts(x);wk,wd,wg,wp,_=cuts(b)
    context=np.c_[np.ones(len(a)),np.mean(a==0,axis=1),np.mean(a==2,axis=1),np.mean(b==0,axis=1),np.mean(b==2,axis=1),np.mean(a!=b,axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1),np.mean(b[:,1:]!=b[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/(2*W),g/(U*W),p/W]
    for name,val in dict(front=token(k,d,g,p),masked=token(k,d,g,zero),eligible=token(s,zero,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wd,wg,wp)).items():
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
    local=ok&active
    mm=local[ii]
    for name in ("front","masked","duration","histogram"):
        w=mat[name];pkey="route_"+name;pp[pkey]=q.copy()
        if (long&local).sum()>=40 and mm.any():
            pp[pkey][mm]=np.clip(q[mm]+.5*fit(w,yy,long&local,ii[mm]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_side=np.bincount(np.sign(mat["front"][ii][(ok&active)[ii],-1]).astype(int)+1,minlength=3).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))












