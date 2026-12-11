"""D1-1053: a newly observed non-dominated but convex-unsupported point."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1053-pareto-unsupported-pre"
from functools import lru_cache
W=4
C=24
U=6
POW=16**np.arange(W-1,-1,-1)
def as_point(i):return i>>2,i&3
@lru_cache(maxsize=None)
def contour(w):
    pts=[as_point(i) for i in sorted(set(w))]
    f=tuple(p for p in pts if not any(q!=p and q[0]>=p[0] and q[1]>=p[1] for q in pts))
    depth={}
    for x,y in f:
        d=0
        for a,b in pts:
            for c,e in pts:
                if a<x<c:d=max(d,((c-x)*b+(x-a)*e-(c-a)*y)*(U//(c-a)))
        if d:depth[(x,y)]=d
    return f,depth
def scan(w):
    e=0
    for n in (3,4):
        if n>len(w):break
        prefix=w[:n];pre=prefix[:-1];pts=[as_point(i) for i in pre];p=as_point(prefix[-1])
        f,z=contour(prefix)
        admissible=(p in f and prefix[-1] not in pre and all(p[k]<=max(q[k] for q in pts) for k in (0,1)))
        if admissible and not e:e=n
        if admissible and not contour(pre)[1] and list(z)==[p]:
            return n,z[p],*p,e
    return 0,0,0,0,e
def base16(i):return tuple((i>>k)&15 for k in (12,8,4,0))
TABLE=np.array([scan(base16(i)) for i in range(16**W)])
def cuts(w):return TABLE[w@POW].T
def check():
    np.testing.assert_equal(np.bincount(TABLE[:,0],minlength=W+1),[65172,0,0,160,204])
    assert scan((3,0,13,6))[:2]==(4,2) and scan((3,1,12,6))[0]==0
    assert np.bincount(TABLE[TABLE[:,0]>0,1],minlength=7).tolist()==[0,0,148,148,0,0,68]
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
    grid=end[:,None]-tr.DAY*np.arange(C+W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    span=h-l
    body=np.divide(c-o,span,out=np.zeros_like(c),where=span>0)
    um=h-np.maximum(o,c);dm=np.minimum(o,c)-l
    wick=np.divide(um-dm,span,out=np.zeros_like(c),where=span>0)
    def rank(r,start):
        q=np.quantile(r[:,start:start+C],[.25,.5,.75],axis=1).T
        return np.sum(r[:,start+C:start+C+W,None]>q[:,None,:],axis=2)
    a,v0,b=rank(body,1),rank(v,1),rank(wick,1)
    w=4*a+v0;late=4*rank(body,0)+rank(v,0);ws=4*b+v0
    k,d,g,p,s=cuts(w);l,ld,lg,lp,_=cuts(late);wk,wd,wg,wp,_=cuts(ws)
    context=np.c_[np.ones(len(w)),*[np.mean(z>=c,axis=1) for z in (a,v0,b) for c in (1,2,3)],np.mean(a!=b,axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/U,g/3,p/3]
    for name,val in dict(front=token(k,d,g,p),masked=token(k,zero,g,p),eligible=token(s,zero,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wd,wg,wp)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_depth=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-3]*U).astype(int),minlength=7).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))












