"""H1-847: central motif replacement with volume stress intact."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="526259bb9550cbc6317eaaa33b5f44fea19daf79"
def scan(s,v,step,mode="full"):
    n,w=s.shape;out=np.zeros((n,5))
    for k in range(5,w):
        a,b=s[:,k-5:k-2],s[:,k-2:k+1]
        l,r=v[:,k-5:k-2],v[:,k-2:k+1]
        hit=(out[:,0]==0)&(a!=0).all(1)&(b!=0).all(1)
        hit&=(a[:,0]==b[:,0])&(a[:,2]==b[:,2])&(a[:,1]*b[:,1]<0)
        lm=(l[:,1]>l[:,0])&(l[:,1]>l[:,2])
        rm=(r[:,1]>r[:,0])&(r[:,1]>r[:,2])
        if mode=="full":
            hit&=lm&rm
        elif mode=="move":
            ur=(r==r.max(1)[:,None]).sum(1)==1
            hit&=lm&~rm&ur
        dl,dr=l.sum(1),r.sum(1)
        pl=np.divide(l[:,1],dl,out=np.zeros(n),where=dl>0)
        pr=np.divide(r[:,1],dr,out=np.zeros(n),where=dr>0)
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)*step/60),b[:,1],pl,pr][hit]
    return out


def check():
    a=np.array([[1,-1,1,1,1,1]]);v=np.array([[1,3,2,2,4,1.]])
    z=scan(a,v,1)
    assert z[0,1]==6/60 and z[0,2]==1
    w=np.array([[1,3,2,4,2,1.]])
    assert not scan(a,w,1)[0,0] and scan(a,w,1,"move")[0,0] and scan(a,w,1,"free")[0,0]
    assert not scan(a[:,:5],v[:,:5],1)[0,0]
    np.testing.assert_array_equal(z,scan(np.c_[a,[1]],np.c_[v,[4]],1))


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","move","free")}
    ok=np.zeros(n,bool)
    sign=lambda x:np.sign(np.round(x,12))
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        lp=np.log(z[:,:,3]);m=sign(np.diff(lp,axis=1))
        for mode in ("full","move","free"):mat[mode][s]=scan(m,raw,1,mode)
        mat["coarse"][s]=scan(sign(np.diff(lp[:,::5],axis=1)),raw.reshape(-1,6,5).sum(2),5)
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
                        median_accent_share_difference=float(np.median(abs(v[hit,3]-v[hit,4]))) if hit.any() else None,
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
