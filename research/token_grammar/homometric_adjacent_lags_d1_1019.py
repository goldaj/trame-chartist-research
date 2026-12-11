"""D1-1019: one-bin adjacent ambiguity of peak separations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1019-homometric-adjacent-lags-pre"
W=10
C=24
POW=2**np.arange(W-1,-1,-1)
def bit(w):return int(w,2)
def table():
 out=np.zeros((W+1,2**W,3),float);info=[]
 for n in range(8,11):
    sig={}
    for mid in range(1<<(n-2)):
        w='1'+format(mid,'0%db'%(n-2))+'1'
        ix=[i for i,x in enumerate(w) if x=='1']
        if len(ix)<4 or w>w[::-1]:continue
        cnt=[0]*(n-1)
        for k,a in enumerate(ix):
            for b in ix[k+1:]:cnt[b-a-1]+=1
        z=tuple(cnt);assert z not in sig;sig[z]=(w,len(ix))
    wins={};pairs=set()
    for z,(w,n1) in sig.items():
        for i in range(len(z)-1):
            if z[i]==0:continue
            u=list(z);u[i]-=1;u[i+1]+=1
            if tuple(u) not in sig:continue
            v,n2=sig[tuple(u)];assert w!=v and n1==n2
            pairs.add((w,v));wins.setdefault((w,n1),set()).add(i+1);wins.setdefault((v,n2),set()).add(i+1)
    info.append(len(pairs))
    for (w,n1),edges in wins.items():
        z=sum(edges)/len(edges)/(n-2)
        for v in (w,w[::-1]):out[n,bit(v)]=[n1,len(edges),z]
 return out,info
TABLE,INFO=table()
def cuts(w):
    full=w@POW
    out=np.zeros((len(w),4),float)
    for n in range(8,11):
        v=TABLE[n,full>>(W-n)]
        yes=(out[:,0]==0)&(v[:,0]>0)
        out[yes]=np.c_[np.full(yes.sum(),n),v[yes]]
    return out.T
def check():
    assert INFO==[7,7,23]
    q=np.arange(512,1024)[:,None]
    w=((q&POW)>0).astype(int)
    np.testing.assert_equal(np.bincount(cuts(w)[0].astype(int),minlength=11),[320,0,0,0,0,0,0,0,76,52,64])
    for a in ('10001011','10001101'):assert TABLE[8,bit(a),1]>=1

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
    qc=np.quantile(r[:,:C],[1/3,2/3],axis=1).T
    qv=np.quantile(v[:,:C],[1/3,2/3],axis=1).T
    x=np.sum(r[:,C:,None]>qc[:,None,:],axis=2)
    y=np.sum(v[:,C:,None]>qv[:,None,:],axis=2)
    xl=np.sum(r[:,C-1:-1,None]>qc[:,None,:],axis=2)
    k,n,b,z=cuts((x==2).astype(int));l,ln,lb,lz=cuts((xl==2).astype(int));vk,vn,vb,vz=cuts((y==2).astype(int))
    context=np.c_[np.ones(len(x)),x.mean(1)/2,y.mean(1)/2,np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,n,b,z):
        return np.c_[t/W,n/W,b/3,z]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,n,b,z),count=token(k,n,zero,zero),lag=token(l,ln,lb,lz),matched=token(k,np.where(va,ln,0),np.where(va,lb,0),np.where(va,lz,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),volume=token(vk,vn,vb,vz)).items():
        r=np.zeros((len(end),context.shape[1]+4));r[valid]=np.c_[context,val];out[name]=r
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))



