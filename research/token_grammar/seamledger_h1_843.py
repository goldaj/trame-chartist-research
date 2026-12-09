"""H1-843: opposite direction in one of two price ledgers."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="6b4a6803abf014cefb791b7f2643500115b413c5"
def scan(g,b,step,offset=0):
    G=np.cumsum(g,axis=1);B=np.cumsum(b,axis=1)
    sg=np.sign(np.round(G,12));sb=np.sign(np.round(B,12))
    s=np.sign(np.round(G+B,12))
    hit=(sg[:,1:]*sg[:,:-1]<0)&(sb[:,1:]*sb[:,:-1]>0)&(sg[:,:-1]*sb[:,:-1]>0)&(s[:,1:]*sb[:,1:]>0)
    k=hit.argmax(1)+1; rows=np.arange(len(k));ok=hit.any(1)
    d=np.cumsum(abs(g)+abs(b),axis=1)[rows,k]
    d=np.where(d>0,d,1)
    out=np.c_[np.ones(len(k)),(k+1+offset)*step/60,s[rows,k],G[rows,k]/d,B[rows,k]/d]
    out[~ok]=0
    return out


def check():
    a=np.array([[1.,-2.]])
    b=np.array([[2.,1.]])
    z=scan(a,b,1)
    assert z[0,0] and z[0,1]==2/60 and z[0,2]==1
    assert not scan(np.array([[1.,-5.]]),b,1)[0,0]
    assert not scan(b,a,1)[0,0]
    np.testing.assert_array_equal(z,scan(np.c_[a,[3]],np.c_[b,[-2]],1))
    np.testing.assert_array_equal(z,scan(a/4,b/4,1))


def channels(o,c,start):
    pc=np.concatenate((start[:,None],c[:,:-1]),axis=1)
    g=o-pc;b=c-o
    err=np.max(abs(np.cumsum(g+b,axis=1)-(c-start[:,None])))
    assert err<1e-10
    return g,b


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","body","shift")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&(z[:,1:,4]>0).any(1)
        o=np.log(z[:,1:,0]);c=np.log(z[:,1:,3]);p=np.log(z[:,0,3])
        g,b=channels(o,c,p)
        mat["full"][s]=scan(g,b,1)
        mat["body"][s]=scan(b,g,1)
        mat["shift"][s]=scan(g[:,:-1],b[:,1:],1,offset=1)
        G,B=channels(o[:,::5],c[:,4::5],p)
        mat["coarse"][s]=scan(G,B,5)
    return mat,ok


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
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60) if hit.any() else None,
                        median_relative_component_spread=float(np.median(abs(v[hit,3]-v[hit,4]))) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
