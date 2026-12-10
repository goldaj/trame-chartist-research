"""D1-988: parallel conductance versus best path."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-988-parallel-conductance-pre"
W=12
C=24
def cuts(x,y):
    n,w=x.shape
    a=np.full(n,4);b=a.copy();u=np.zeros(n,int);v=u.copy();g=u.copy();ag=np.zeros(n,bool)
    f=np.zeros(n,int);z=f.copy();s=f.copy();t=f.copy()
    lut=np.array([0,6,3,2])
    for i in range(w):
        a=np.minimum(a,x[:,i]);b=np.minimum(b,y[:,i])
        u+=lut[x[:,i]];v+=lut[y[:,i]];g+=y[:,i]-x[:,i]
        q=np.sign(b-a);p=np.sign(u-v);r=np.sign(g)
        k=ag&(q*p<0)&(f==0)
        f[k]=i+1;s[k]=p[k]
        k=ag&(q*r<0)&(z==0)
        z[k]=i+1;t[k]=r[k]
        ag|=q*p>0
    return f,s,z,t

def check():
    table=1+((np.arange(729)[:,None]//(3**np.arange(6)))%3).astype(np.int8)
    n=m=early=0
    for group in np.array_split(table,9):
        x=np.repeat(group,729,axis=0);y=np.tile(table,(len(group),1))
        k,_,z,_=cuts(x,y)
        n+=int((k>0).sum());m+=int((z>0).sum())
        early+=int(((k>0)&(z<k)).sum())
        assert not ((k>0)&((z==0)|(z>k))).any()
    assert (n,m,early)==(200,11426,160)

def rank(r):
    u,v=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    return 3-(r[:,C:]>u[:,None]).astype(np.int8)-(r[:,C:]>v[:,None]).astype(np.int8)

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
    x=rank(v[valid]);y=rank(r)
    u,w=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    ylag=3-(r[:,C-1:-1]>u[:,None]).astype(np.int8)-(r[:,C-1:-1]>w[:,None]).astype(np.int8)
    a,s,k,vote=cuts(x,y);b,twin,_,_=cuts(x,ylag)
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(k,sig):
        zero=np.zeros(len(k))
        return np.c_[k/W,sig,zero,zero,zero]
    for name,val in dict(front=token(a,s),lag=token(b,twin),matched=token(a,np.where((b>0)&(b<=a),twin,0)),duration=token(a,0*s),histogram=token(0*a,0*s),arithmetic=token(k,vote),same=token(a,np.where(k==a,vote,0))).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
