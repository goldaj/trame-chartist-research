"""D1-1046: conflict between recapture and impulse transport."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1046-pulse-transport-side-pre"
from functools import lru_cache
W=12
C=24
POW=2**np.arange(W-1,-1,-1)
@lru_cache(maxsize=None)
def compare(w):
    v=[i for i,x in enumerate(w) if x=='1'];m=len(v)
    if m<2 or m>len(w)-2:return 0,0,0,0
    outside=[sum(not j<=i<j+m for i in v) for j in range(len(w)-m+1)]
    h=min(outside)
    steps=[p-i for i,p in enumerate(v)]
    lo,hi=steps[(m-1)//2],steps[m//2]
    q=sum(abs(p-lo) for p in steps)
    gap=min(max(lo-j,j-hi,0) for j,z in enumerate(outside) if z==h)
    opts=[j for j,z in enumerate(outside) if z==h]
    side=-1 if max(opts)<lo else (1 if min(opts)>hi else 0)
    return h,q,gap,side
def scan(w):
    eligible=0
    for n in range(6,W+1):
        h,q,g,side=compare(w[:n])
        if h and not eligible:eligible=n
        if h and g:return n,h,q,g,eligible,side
    return 0,0,0,0,eligible,0
TABLE=np.array([scan(format(i,'012b')) for i in range(2**W)])
def cuts(w):return TABLE[w@POW].T
def check():
    np.testing.assert_equal(np.bincount(TABLE[:,0],minlength=W+1),[1672,0,0,0,0,0,320,320,352,360,372,364,336])
    assert compare('000000010101')[:3]==(1,2,1) and compare('000000010011')[:3]==(1,2,0)
    assert compare('000110001011')[:3]==(2,8,1) and compare('000110010011')[:3]==(2,8,2)
    assert np.bincount(TABLE[TABLE[:,0]>0,5]+1,minlength=3).tolist()==[1013,778,633]
    assert scan('000000100101')[5]==1 and scan('000000101001')[5]==-1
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
    a=(c[:,C:]>o[:,C:]).astype(int)
    wick=(np.log(h/np.maximum(o,c))>np.log(np.minimum(o,c)/l)).astype(int)
    b=wick[:,C:];x=(c[:,C-1:-1]>o[:,C-1:-1]).astype(int)
    k,d,g,p,s,sd=cuts(a);l,ld,lg,lp,_,_=cuts(x);wk,wd,wg,wp,_,_=cuts(b)
    context=np.c_[np.ones(len(a)),a.mean(1),b.mean(1),np.mean(a!=b,axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1),np.mean(b[:,1:]!=b[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/W,g/(W*W),p/W]
    for name,val in dict(front=token(k,d,g,W*sd),previous=token(k,d,g,p),masked=token(k,d,g,zero),eligible=token(s,zero,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wd,wg,wp)).items():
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
    for name in ("front","previous","masked","duration","histogram"):
        w=mat[name];pkey="route_"+name;pp[pkey]=q.copy()
        if (long&local).sum()>=40 and mm.any():
            pp[pkey][mm]=np.clip(q[mm]+.5*fit(w,yy,long&local,ii[mm]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_side=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-1]).astype(int)+1,minlength=3).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))












