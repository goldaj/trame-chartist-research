"""D1-1040: strict joint compromise at a frozen clause boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1040-minimax-bridge-pre"
from functools import lru_cache
W=9
C=24
SCALE=2520
POW=3**np.arange(W-1,-1,-1)
@lru_cache(maxsize=None)
def clause(w):
    s=[0]
    for x in w:s.append(s[-1]+int(x)-1)
    def loss(i,j):return SCALE*abs(s[j]-s[i])//(j-i)
    out=[]
    for i in range(2,len(w)-3):
        for j in range(i+2,len(w)-1):
            v=(loss(0,i),loss(i,j),loss(j,len(w)))
            out.append((i,j,sum(v),max(v)))
    lo=min(x[2] for x in out);mx=min(x[3] for x in out)
    a=[x for x in out if x[2]==lo];b=[x for x in out if x[3]==mx]
    if any(x[3]==mx for x in a):return 0,0,0,0
    return min(x[3] for x in a)-mx,min(x[2] for x in b)-lo,min(abs(x[0]-y[0])+abs(x[1]-y[1]) for x in a for y in b),int(any(x[3]<min(y[3] for y in a) and x[2]<min(y[2] for y in b) for x in out))
def scan(w):
    con=0
    for n in range(6,W+1):
        a,b,d,bridge=clause(w[:n])
        if not con and not a:con=n
        if a:return n,a,b,d,con,bridge
    return 0,0,0,0,con,0
def word(i):return ''.join(str((i//3**j)%3) for j in range(W-1,-1,-1))
TABLE=np.array([scan(word(i)) for i in range(3**W)])
def cuts(w):return TABLE[w@POW].T
def check():
    np.testing.assert_equal(np.bincount(TABLE[:,0],minlength=W+1),[10383,0,0,0,0,0,0,2574,3474,3252])
    np.testing.assert_equal(TABLE,TABLE[::-1])
    assert scan('000010112')[:4]==(9,504,756,4) and clause('000002111')==(0,0,0,0)
    assert TABLE[:,-1].sum()==738 and clause('000022111')[-1]==0 and clause('000111202')[-1]==1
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
    unit=np.maximum(h-l,1e-100)
    code=lambda x:np.where(h>l,np.minimum(2,np.maximum(0,(3*(x-l)/unit).astype(int))),1)
    a=code(c)[:,C:];b=code(o)[:,C:];x=code(c)[:,C-1:-1]
    k,d,g,p,s,j=cuts(a);l,ld,lg,lp,_,lj=cuts(x);wk,wd,wg,wp,_,wj=cuts(b)
    context=np.c_[np.ones(len(a)),(a==0).mean(1),(a==1).mean(1),(b==0).mean(1),(b==1).mean(1),np.mean(a!=b,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/SCALE,g/SCALE,p/W]
    for name,val in dict(front=token(k,d,g,W*j),previous=token(k,d,g,p),masked=token(k,d,g,zero),agree=token(s,zero,zero,zero),lag=token(l,ld,lg,W*lj),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),open_price=token(wk,wd,wg,W*wj)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),bridge_count=int((mat['front'][ii,-1]>0).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))











