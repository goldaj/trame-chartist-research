"""H1-818: close a segment when ranges overlap without containment."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="e579ba1183c0f62a488663ff28233137ebb2efbd"
from itertools import combinations
def pack(lo,hi,cl,minute,mode="full"):
    n,w=lo.shape
    out=np.zeros((n,4))
    def contains(a,b):
        return (lo[:,a]<=lo[:,b])&(hi[:,a]>=hi[:,b])
    for k in range(2,w):
        if out[:,0].all():break
        for a,b in combinations(range(max(0,k-4),k),2):
            left=np.maximum(np.maximum(lo[:,a],lo[:,b]),lo[:,k])
            right=np.minimum(np.minimum(hi[:,a],hi[:,b]),hi[:,k])
            ok=((right>left) if mode!="no_common" else np.ones(n,bool))&(out[:,0]==0)
            if mode!="no_width":
                ok&=~(contains(a,b)|contains(b,a)|contains(a,k)|contains(k,a)|contains(b,k)|contains(k,b))
            low=np.minimum(np.minimum(lo[:,a],lo[:,b]),lo[:,k])
            high=np.maximum(np.maximum(hi[:,a],hi[:,b]),hi[:,k])
            span=np.maximum(high-low,1e-14)
            out[ok]=np.c_[np.ones(n),np.full(n,(k+1)*minute/60),
                          np.maximum(right-left,0)/span,(cl[:,k]-low)/span][ok]
    return out


def check():
    lo=np.array([[0,1,2],[0,1,2],[0,2,4]])
    hi=np.array([[5,6,7],[7,6,5],[1,3,5]])
    cl=(lo+hi)/2
    v=pack(lo,hi,cl,1)
    assert v[:,0].tolist()==[1,0,0] and v[0,1]==3/60
    assert pack(lo,hi,cl,1,"no_width")[:,0].tolist()==[1,1,0]
    assert pack(lo,hi,cl,1,"no_common")[:,0].tolist()==[1,0,1]
    np.testing.assert_array_equal(v[0],pack(np.c_[lo,[10]*3],np.c_[hi,[12]*3],np.c_[cl,[11]*3],1)[0])


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,4)) for k in ("full","coarse","no_common","no_width")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1200):
        s=slice(a,a+1200)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&(z[:,:,4]>0).any(1)
        lo=z[:,:,2];hi=z[:,:,1];cl=z[:,:,3]
        for k in ("full","no_common","no_width"):
            mats[k][s]=pack(lo,hi,cl,1,k)
        mats["coarse"][s]=pack(lo.reshape(-1,12,5).min(2),hi.reshape(-1,12,5).max(2),cl[:,4::5],5)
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
                        median_common=float(np.median(v[hit,2])))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
