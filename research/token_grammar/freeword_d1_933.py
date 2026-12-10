"""D1-933: free-cancellation boundaries on minute price/volume."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.valid_midnight_marker import check_midnight
W=24
PROTOCOL="D1-933-freeze"

def frontiers(w):
    n=len(w);i=np.arange(n);depth=np.zeros(n,int); stack=np.zeros_like(w);one=depth.copy();two=depth.copy(); plain=depth.copy();maxd=depth.copy()
    net=np.zeros((n,2),int); count=depth.copy()
    for k,j in enumerate(w.T,1):
        m=j!=0
        at=(np.abs(j[m])-1).astype(int);net[i[m],at]+=np.sign(j[m])
        inv=m&(depth>0)&(stack[i,np.maximum(depth-1,0)]==-j)
        push=m&~inv
        stack[i[push],depth[push]]=j[push]
        depth+=push.astype(int)-inv.astype(int)
        count+=m
        maxd=np.maximum(maxd,depth)
        two[(two==0)&m&(depth==0)&(maxd>=2)]=k
        one[(one==0)&m&(depth==0)&(count>=4)]=k
        plain[(plain==0)&m&(net==0).all(axis=1)&(count>=4)]=k
    return two,one,plain

def check():
    check_midnight(1577836800)
    w=np.array([[1,2,-2,-1],[1,2,-1,-2]])
    f,a,b=frontiers(w)
    assert tuple(f)==(4,0) and tuple(b)==(4,4)
    for k in range(1,5):np.testing.assert_equal(frontiers(w[:,:k]),np.where(np.array([f,a,b])<=k,[f,a,b],0))

def make(t,x,end):
    fields=[];oks=[]
    for st in range(0,len(end),2048):
        g=end[st:st+2048,None]-60*np.arange(W,-1,-1)
        j=np.minimum(np.searchsorted(t,g),len(t)-1)
        o=x[j[:,1:],0];c=x[j[:,1:],3];v=x[j,4]
        ok=(t[j]==g).all(axis=1)&np.isfinite(o).all(axis=1)&np.isfinite(c).all(axis=1)&np.isfinite(v).all(axis=1)
        ok&=(o>0).all(axis=1)&(c>0).all(axis=1)&(v>=0).all(axis=1)
        s=np.sign(c[ok]-o[ok]).astype(int)
        q=np.sign(np.diff(v[ok],axis=1)).astype(int)
        j=s*np.where(q>0,1,2)
        j[(q==0)|(v[ok,1:]==0)|(v[ok,:-1]==0)]=0
        z=np.zeros((len(ok),W),int);z[ok]=j;fields.append(z);oks.append(ok)
    w=np.concatenate(fields);ok=np.concatenate(oks)
    f,r,b=frontiers(w)
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in (-2,-1,0,1,2)]]
    def co(k):
        a=np.arange(len(w));j=np.maximum(k-1,0);d=np.maximum(k,1)
        return np.c_[k/W,np.sign(w).cumsum(axis=1)[a,j]/d,(w>0).cumsum(axis=1)[a,j]/d,(w==0).cumsum(axis=1)[a,j]/d]*(k>0)[:,None]
    x=co(f)
    data=dict(front=x,abelian=co(b),matched=co(b*(f>0)),free_four=co(r),duration=x*np.array([1,0,0,0]),simple=np.zeros_like(x))
    return {k:np.c_[m,v] for k,v in data.items()},ok,f>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(mt,mx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
