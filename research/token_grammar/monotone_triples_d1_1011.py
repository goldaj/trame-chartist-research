"""D1-1011: count triple certificates at a fixed monotone boundary."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1011-monotone-triples-pre"
W=7
C=24
from itertools import combinations
DIRS=np.array([(a,b) for a in range(8) for b in range(8) if a or b],dtype=np.int16)
SUM=int(np.where((DIRS==1).all(1))[0][0])
def _cuts(x,y,u):
    n,w=x.shape
    low=np.full((n,len(DIRS)),100,np.int16);high=-low.copy()
    k=np.zeros(n,int); a=k.copy();m=k.copy();fixed=k.copy();sig=k.copy();density=k.copy()
    for i in range(w):
        p=x[:,i,None]*DIRS[:,0]+y[:,i,None]*DIRS[:,1]
        z=u[:,i,None]
        low=np.where(z,np.minimum(low,p),low);high=np.where(z,high,np.maximum(high,p))
        if i:
            pos=(x[:,:i]>=x[:,i,None])&(y[:,:i]>=y[:,i,None])&~u[:,:i]&z
            neg=(x[:,:i]<=x[:,i,None])&(y[:,:i]<=y[:,i,None])&u[:,:i]&~z
            m[(m==0)&(pos|neg).any(1)]=i+1
        fail=~(low>high).any(1); first=(a==0)&fail; good=first&(m==0)
        k[good]=i+1;sig[good]=2*u[good,i].astype(int)-1;density[good]=u[good,:i+1].sum(1)
        a[first]=i+1;fixed[(fixed==0)&(low[:,SUM]<=high[:,SUM])]=i+1
    return np.array([k,sig,density,a,m,fixed])
def cuts(x,y,u):
    return np.concatenate([_cuts(p,q,r) for p,q,r in zip(np.array_split(x, max(1,len(x)//8192)),np.array_split(y,max(1,len(y)//8192)),np.array_split(u,max(1,len(u)//8192)))],axis=1)
def certificate_table():
    keys=np.repeat(np.array(list(combinations(range(16),3))),8,axis=0)
    labels=np.tile((1<<np.arange(3))[None,:]&np.arange(8)[:,None]!=0,(560,1))
    k,*_=cuts(keys//4,keys%4,labels)
    table={}
    for row in np.flatnonzero(k):
        code=2*keys[row]+labels[row]
        table[tuple(code)]=1 if labels[row].sum()==1 else -1
    assert len(table)==22
    return table
CERT=certificate_table()
def cert(x,y,u,k):
    total=np.zeros(len(k),int);bias=total.copy()
    for i in np.flatnonzero(k):
        code=(8*x[i]+2*y[i]+u[i])[:k[i]]
        masks=set(int(j) for j in code)
        w=[CERT.get(t,0) for t in combinations(sorted(masks),3)]
        total[i]=sum(v!=0 for v in w);bias[i]=sum(w)
    return total,bias
def check():
    j=np.repeat(np.array(list(combinations(range(16),4))),16,axis=0)
    u=np.tile((1<<np.arange(4))[None,:]&np.arange(16)[:,None]!=0,(1820,1))
    k,_,_,_,m,_=cuts(j//4,j%4,u)
    assert (m==0).sum()==12585 and ((k>0)&(m==0)).sum()==286
    kk=np.where((k>0)&(m==0),4,0);nc,bc=cert(j//4,j%4,u,kk)
    np.testing.assert_equal(np.bincount(nc[kk>0]),[0,258,28])
    r=np.array([[3,12,6,9,0],[3,12,6,0,15]])
    cut=cuts(r//4,r%4,np.array([[1,1,0,0,0],[1,1,0,0,1]],bool))
    np.testing.assert_equal(cut[0],[3,3])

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
    wick=np.log(h/np.maximum(o,c))-np.log(np.minimum(o,c)/l)
    qw=np.quantile(wick[:,:C],[.25,.5,.75],axis=1).T
    qv=np.quantile(v[:,:C],[.25,.5,.75],axis=1).T
    x=np.sum(wick[:,C:,None]>qw[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2); yl=np.sum(v[:,C-1:-1,None]>qv[:,None,:],axis=2)
    u=c[:,C:]>o[:,C:]
    k,p,n,a,d,f=cuts(x,y,u)
    hi,bias=cert(x,y,u,k)
    l,lp,ln,*_=cuts(x,yl,u)
    li,lb=cert(x,yl,u,l)
    m=np.c_[np.ones(len(x)),x.mean(1)/3,y.mean(1)/3,u.mean(1),np.mean(u[:,1:]!=u[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,n,tcount=0,b=0):
        return np.c_[t/W,p,n/W,np.broadcast_to(tcount,t.shape)/35,np.broadcast_to(b,t.shape)/35]
    ml=(l>0)&(l<=k)
    for name,val in dict(front=token(k,p,n,hi,bias),notriples=token(k,p,n),nobias=token(k,p,n,hi),lag=token(l,lp,ln,li,lb),matched=token(k,np.where(ml,lp,0),np.where(ml,ln,0),np.where(ml,li,0),np.where(ml,lb,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),anylinear=token(a,zero,zero),dominance=token(d,zero,zero),equalweight=token(f,zero,zero),labelcount=token(k,zero,n)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,cert_hist=np.bincount(np.rint(mat["front"][ii,-2]*35).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
