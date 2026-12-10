"""H1-1034: temporally interleaved reciprocal circuits."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1034-freeze"
W=18
from research.token_grammar.circuits_h1_1033 import boundaries
PARTS=((1,11),(2,7),(3,6))
def intervals(w):
    n=len(w)
    first=np.zeros((n,16),np.int8);direction=first.copy();complete=first.copy()
    prev=np.full(n,-1,int)
    out=np.zeros((n,3),int)
    for k,j in enumerate(w.T,1):
        m=(prev>=0)&(j>=0)&(prev!=j)
        i=np.flatnonzero(m);key=4*np.minimum(prev[i],j[i])+np.maximum(prev[i],j[i]);d=np.where(prev[i]<j[i],1,-1)
        j0=first[i,key]==0
        complete_change=~j0&(complete[i,key]==0)&(direction[i,key]!=d)
        complete[i[complete_change],key[complete_change]]=k
        first[i[j0],key[j0]]=k;direction[i[j0],key[j0]]=d[j0]
        for x,y in PARTS:
            a=np.where(first[:,x]<first[:,y],x,y);b=np.where(a==x,y,x)
            ii=np.arange(n);valid=(complete[ii,a]>0)&(complete[ii,b]>0)
            code=np.where(complete[ii,a]<first[ii,b],0,np.where(complete[ii,b]<complete[ii,a],1,2))
            new=valid&(out[ii,code]==0)
            out[ii[new],code[new]]=k
        prev[j>=0]=j[j>=0]
    return out

def check():
    f=np.array([[0,1,0,2,3,2,-1,-1],[0,1,2,3,2,1,0,-1],[0,1,2,3,1,0,3,2]])
    z=intervals(f)
    np.testing.assert_equal(np.diag(z),[6,7,8])
    np.testing.assert_equal(np.min(np.where(z>0,z,100),axis=1),boundaries(f)[0])
    for k in range(1,9):np.testing.assert_equal(intervals(f[:,:k]),np.where(z<=k,z,0))

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    x=rows[j,0];y=rows[j,3];v=rows[j,4]
    ok=(t[j]==grid).all(axis=1)&(x>0).all(axis=1)&(y>0).all(axis=1)&(v>0).all(axis=1)
    ok&=np.isfinite(x).all(axis=1)&np.isfinite(y).all(axis=1)&np.isfinite(v).all(axis=1)
    b=np.log(y[ok,1:]/x[ok,1:]);d=np.diff(np.log(v[ok]),axis=1)
    w=np.where((b==0)|(d==0),-1,2*(b>0)+(d>0))
    a,b0,f=intervals(w).T
    r,_,_=boundaries(w)
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(4)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k):
        a=np.arange(len(w));j=np.maximum(k-1,0);d=np.maximum(k,1)
        return np.c_[k/W,(w>=2).cumsum(axis=1)[a,j]/d,((w>=0)&(w%2==1)).cumsum(axis=1)[a,j]/d,(w>=0).cumsum(axis=1)[a,j]/d]*(k>0)[:,None]
    x=co(f)
    data=dict(front=x,loose=co(r),matched=co(r*(f>0)),sequential=co(a),nested=co(b0),duration=x*np.array([1,0,0,0]),simple=np.zeros_like(x))
    out={}
    for name,v in data.items():
        z=np.zeros((len(end),m.shape[1]+4));z[ok]=np.c_[m,v];out[name]=z
    return out,ok,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
