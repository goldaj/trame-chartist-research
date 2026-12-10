"""H1-1041: free-cancellation boundaries on minute price/volume."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-943-pre"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=24
def boundaries(w,clockmode):
    n=len(w)
    last=np.full((n,2),-1,int);gap=np.zeros((n,2),int);rank=np.zeros(n,int)
    close=rank.copy();sign=rank.copy();age=rank.copy()
    clock=rank.copy()
    for j in range(w.shape[1]):
        d=w[:,j]
        clock+=np.ones(n,int) if clockmode=="minute" else ((d>0) if clockmode=="trade" else ((d==1)|(d==2)))
        for v in (1,2):
            s=d==v;previous=s&(last[:,v-1]>=0)
            gap[previous,v-1]=clock[previous]-last[previous,v-1]
            last[s,v-1]=clock[s]
        complete=(gap>0).all(1)&((d==1)|(d==2))
        now=np.where(complete,np.sign(gap[:,0]-gap[:,1]),0)
        sel=(close==0)&(now!=0)&(rank!=0)&(now!=rank)
        close[sel]=j+1;sign[sel]=now[sel];age[sel]=np.abs(gap[sel,0]-gap[sel,1])
        rank[now!=0]=now[now!=0]
    return close,sign,age

def check():
    check_midnight(1577836800)
    w=np.array([[1,0,1,2,2,1],[1,1,2,0,2,1],[1,1,2,3,2,1]])
    x=boundaries(w,"minute")
    assert x[0].tolist()==[0,6,6]
    assert boundaries(w,"trade")[0].tolist()==[0,0,6]
    assert boundaries(w,"pulse")[0].tolist()==[0,0,0]
    y=np.where(w==1,2,np.where(w==2,1,w))
    a=boundaries(y,"minute")
    np.testing.assert_equal(a[0],x[0]);np.testing.assert_equal(a[1],-x[1]);np.testing.assert_equal(a[2],x[2])
    for k in range(1,7):
        a=boundaries(w[:,:k],"minute")
        np.testing.assert_equal(a,np.where(x[0]<=k,np.array(x),0))

def make(t,rows,end):
    grid=end[:,None]-60*np.arange(W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    w=np.where(v[valid]==0,0,np.where(c[valid]>o[valid],1,np.where(c[valid]<o[valid],2,3)))
    f=boundaries(w,"minute");q=boundaries(w,"trade");r=boundaries(w,"pulse")
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(4)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(arm,allow):
        k,sign,gap=arm
        return np.c_[k/W,sign,gap/W]*(allow&(k>0))[:,None]
    every=np.ones(len(w),bool);x=co(f,every)
    arms=dict(front=x,trade=co(q,every),pulse=co(r,every),matched=co(q,f[0]>0),duration=x*np.array([1,0,0]),simple=np.zeros_like(x))
    out={}
    for name,val in arms.items():
        z=np.zeros((len(end),m.shape[1]+3));z[valid]=np.c_[m,val];out[name]=z
    return out,valid,out["front"][:,-3]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(mt,mx,ts-2*tr.DAY);ok=oo&complete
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-3]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
