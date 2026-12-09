"""H1-822: first reversal of the ordering of two median voices."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="ccd351df49a7f8e7aa67eeecb4a156252d80daa5"
def pack(p,v,step,first_only=False):
    n,w=p.shape
    out=np.zeros((n,5))
    side=np.zeros(n,dtype=int)
    for k in range(3,w):
        k1=k+1
        cand=np.flatnonzero(out[:,0]==0)
        if not len(cand):break
        prefix=p[cand,:k1]; vol=v[cand,:k1]; end=prefix[:,-1]
        idx=np.argsort(prefix,axis=1,kind="stable")
        sp=np.take_along_axis(prefix,idx,axis=1)
        cv=np.take_along_axis(vol,idx,axis=1).cumsum(1)
        ci=.5*(sp[:,(k1-1)//2]+sp[:,k1//2])
        ix=(cv>=cv[:,[-1]]/2).argmax(1)
        we=sp[np.arange(len(cand)),ix]
        lo=np.minimum(ci,we);hi=np.maximum(ci,we)
        between=(lo<end)&(end<hi)&(cv[:,-1]>0)
        now=np.where(we>ci,1,-1)
        hit=between if first_only else between&(side[cand]==-now)
        r=cand[hit]
        wid=(hi-lo)[hit]
        out[r]=np.c_[np.ones(len(r)),np.full(len(r),k1*step/60),now[hit],
                       (end-lo)[hit]/wid,wid/(sp[:,-1]-sp[:,0])[hit]]
        add=between&(side[cand]==0)
        side[cand[add]]=now[add]
    return out


def check():
    p=np.array([[1,3,2,2.4,1.5,1.8]])
    v=np.array([[1,100,1,1,1000,1]])
    x=pack(p,v,1)
    assert x[0,1]==6/60 and x[0,2]==-1
    assert pack(p,v,1,True)[0,1]==4/60
    assert pack(p[:,:5],v[:,:5],1)[0,0]==0
    np.testing.assert_array_equal(x,pack(np.c_[p,[15]],np.c_[v,[1]],1))


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,5)) for k in ("full","coarse","first","lagged")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        p=np.log(z[:,:,3])
        mats["full"][s]=pack(p,raw,1)
        mats["first"][s]=pack(p,raw,1,True)
        mats["lagged"][s]=pack(p,np.c_[np.zeros(len(p)),raw[:,:-1]],1)
        mats["coarse"][s]=pack(p[:,4::5],raw.reshape(-1,6,5).sum(2),5)
    return mats,ok


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()};counts={}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,ii[adj]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60),
                        median_width=float(np.median(v[hit,4])))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
