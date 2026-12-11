"""D1-1005: triangles on the fixed bottleneck boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
from itertools import combinations
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1005-cycle-vertex-triangles-pre"
W=10
C=24
E=[(i,j) for i in range(4) for j in range(4) if i!=j]
BITS=np.zeros((4,4),int)
for ei,(i,j) in enumerate(E):BITS[i,j]=1<<ei
def cyclic(mask):
    rows=[0]*4
    for ei,(i,j) in enumerate(E):
        if mask&(1<<ei):rows[i]|=1<<j
    for j in range(4):
        for i in range(4):
            if rows[i]&(1<<j): rows[i]|=rows[j]
    return any(rows[i]&(1<<i) for i in range(4))
def tables():
    cyc=np.array([cyclic(mask) for mask in range(4096)])
    keep=[sum(1<<j for j,(a,b) in enumerate(E) if a!=v and b!=v) for v in range(4)]
    p=np.zeros(4096,int);rec=p.copy();fan=p.copy(); n=p.copy()
    for m in range(4096):
        bid=[(i,j) for i,j in E if i<j and (m&BITS[i,j]) and (m&BITS[j,i])]
        rec[m]=len(bid);n[m]=m.bit_count()
        if len(bid)>=2 and len(set.intersection(*(set(e) for e in bid)))==1:fan[m]=1
        if not cyc[m]:continue
        vs=[v for v in range(4) if not cyc[m&keep[v]]]
        if len(vs)==1 and all(cyc[m^(1<<j)] for j in range(12) if m&(1<<j)):p[m]=vs[0]+1
    return p,cyc,rec,fan,n
TABLE=tables()
TRI_MASK=[int(BITS[a,b]|BITS[b,c]|BITS[c,a]) for i,j,k in combinations(range(4),3) for a,b,c in ((i,j,k),(i,k,j))]
TRI=np.array([sum(int((m&z)==z) for z in TRI_MASK) for m in range(4096)])
def cuts(x,y):
    p,cyc,rec,fan,n=TABLE
    M=np.bitwise_or.accumulate(BITS[x,y],axis=1)
    def first(w):
        return np.where(w.any(1),w.argmax(1)+1,0)
    k=first(p[M]>0); ii=M[np.arange(len(k)),np.maximum(k,1)-1]
    return k,np.where(k,p[ii],0),first(cyc[M]),first(rec[M]>0),first(fan[M]>0),np.where(k,n[ii],0),np.where(k,rec[ii],0),np.where(k,TRI[ii],0)
def check():
    p,cyc,rec,fan,n=TABLE
    np.testing.assert_equal(np.bincount(n[p>0],minlength=13),[0,0,0,0,12,120,388,456,192,24,0,0,0])
    assert (rec[p>0]>0).all()
    np.testing.assert_equal(np.bincount(TRI[p>0]),[208,576,312,96])
    x=np.array([[0,1,0,2,3,3],[0,1,0,2,0,0]]);y=np.array([[1,0,2,0,3,2],[1,0,2,0,0,1]])
    k,f,*_=cuts(x,y);np.testing.assert_equal(k,[4,4]);np.testing.assert_equal(f,[1,1])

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
    qv=np.quantile(v[:,:C],[.25,.5,.75],axis=1).T
    qr=np.quantile(r[:,:C],[.25,.5,.75],axis=1).T
    x=np.sum(r[:,C:,None]>qr[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2)
    yl=np.sum(v[:,C-1:-1,None]>qv[:,None,:],axis=2)
    k,p,c,rec,fan,n,rho,tri=cuts(x,y)
    l,lp,_,_,_,ln,lr,lt=cuts(x,yl)
    m=np.c_[np.ones(len(x)),x.mean(1)/3,y.mean(1)/3,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    zero=np.zeros(len(k),int)
    def token(t,p,n,r=0,u=0):
        return np.c_[t/W,np.where(p>0,(p-2.5)/1.5,0),n/12,np.broadcast_to(r,t.shape)/6,np.broadcast_to(u,t.shape)/8]
    for name,val in dict(front=token(k,p,n,rho,tri),notri=token(k,p,n,rho),basic=token(k,p,n),lag=token(l,lp,ln,lr,lt),matched=token(k,np.where((l>0)&(l<=k),lp,0),np.where((l>0)&(l<=k),ln,0),np.where((l>0)&(l<=k),lr,0),np.where((l>0)&(l<=k),lt,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),firstcycle=token(c,zero,zero),reciprocity=token(rec,zero,zero),fan=token(fan,zero,zero),arc_count=token(k,zero,n)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,triangles=int((mat["front"][ii,-1]>0).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
