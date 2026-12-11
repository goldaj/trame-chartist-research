"""D1-1044: partial cancellation of primitive lobes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1044-partial-lobes-pre"
W=10
C=24
POW=4**np.arange(W-1,-1,-1)
DIRS=((1,0),(0,1),(-1,0),(0,-1))
def make_table():
    out=np.zeros((4**W,7),dtype=np.int16);history={}
    def dfs(n,index,x,y,a,loop,age,close):
        if n==W:return
        m=n+1
        for bit,(dx,dy) in enumerate(DIRS):
            X=x+dx;Y=y+dy;A=a+x*dy-y*dx;key=(X,Y);j=4*index+bit
            if key==(0,0):
                width=4**(W-m)
                other=A-loop
                qualify=m>=8 and loop*other<0 and 2*min(abs(loop),abs(other))>=max(abs(loop),abs(other))
                out[j*width:(j+1)*width]=(m if qualify else 0,loop,age,A,m if m>=8 and A==0 else 0,m,m if m>=8 and A==0 and loop else 0)
                continue
            prior=history.get(key);L,T,E=loop,age,close
            if prior is None:history[key]=(m,A)
            elif not L and A!=prior[1]:L=A-prior[1];T=m-prior[0];E=m
            dfs(m,j,X,Y,A,L,T,E)
            if prior is None:del history[key]
    dfs(0,0,0,0,0,0,0,0)
    return out
TABLE=make_table()
def cuts(w):return TABLE[w@POW].T
def check():
    assert int(np.sum(TABLE[:,0]>0))==2000
    assert int(np.sum(TABLE[:,-1]>0))==1664
    assert tuple(TABLE[int('0001223321',4)][[0,1,3]])==(10,4,2)
    assert int(np.sum(TABLE[:,4]>0))==14488
    assert tuple(TABLE[int('0001232321',4)][:3])==(10,2,4)
    assert TABLE[int('0001133222',4),0]==0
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
    u=(c>o).astype(int);v=(np.log(h/np.maximum(o,c))>np.log(np.minimum(o,c)/l)).astype(int)
    state=np.array([2,3,1,0])[2*u+v]
    a=state[:,C:];b=state[:,C-1:-1]
    k,d,g,p,s,j,e=cuts(a);l,ld,lg,lp,_,_,_=cuts(b)
    context=np.c_[np.ones(len(a)),u[:,C:].mean(1),v[:,C:].mean(1),np.mean(u[:,C:]!=v[:,C:],axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1),np.mean(a[:,1:]==(a[:,:-1]+2)%4,axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,np.where(t>0,d/W,0),np.where(t>0,g/W,0),np.where(t>0,p/W,0)]
    for name,val in dict(front=token(k,d,g,p),exact=token(e,d,g,zero),masked=token(k,d,g,zero),unsigned=token(k,np.abs(d),g,p),neutral=token(s,zero,zero,zero),returns=token(j,zero,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),additional_partial=int(((mat['front'][ii,-4]>0)&(mat['exact'][ii,-4]==0)).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))











