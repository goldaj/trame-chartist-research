"""H1-863: bodies cover four quarter midpoints while closes omit at least two bins."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="986e2e3cc13a8877137418de47525d165b233139"
def glyph(z,low,high,step,mode="full"):
    n,w,d=z.shape
    out=np.zeros((n,5))
    amplitude=np.maximum(high-low,1e-14)
    centers=low[:,None]+amplitude[:,None]*(np.arange(4)+.5)/4
    seen=np.zeros((n,4),bool);covered=seen.copy();count=np.zeros(n,int)
    for j in range(w):
        p,h,l,c,v=z[:,j,:].T
        live=v>0
        lo=np.minimum(p,c);hi=np.maximum(p,c)
        if mode=="wick":lo,hi=l,h
        bridged=(lo[:,None]<=centers)&(hi[:,None]>=centers)&(lo<hi)[:,None]&live[:,None]
        count+=(bridged&~covered).any(1)
        covered|=bridged
        place=(c-low)/amplitude
        slot=np.floor(place*4).clip(0,3).astype(int)
        good=live&(place>=0)&(place<1)
        seen[np.flatnonzero(good),slot[good]]=True
        empty=~seen
        hit=(out[:,0]==0)&covered.all(1)&(count>=2)&(high>low)
        if mode!="plain":hit&=empty.sum(1)>=2
        x=np.c_[np.ones(n),np.full(n,(j+1)*step/30),
                np.clip((c-p)/amplitude,-1,1),empty@np.array([1,2,4,8])/15,count/4]
        out[hit]=x[hit]
    return out


def check():
    z=np.array([[[0.,2.,0.,2.,1.],[2.,3.8,2.,3.8,1.],[3.8,4.,3.8,4.,1.]]])
    a=np.array([0.]);b=np.array([4.])
    q=glyph(z,a,b,1)
    assert q[0,1]==2/30 and q[0,3]==3/15 and q[0,4]==.5
    np.testing.assert_array_equal(q,glyph(z[:,:2],a,b,1))
    w=z.copy();w[0,0]=[0.,3.8,0.,3.8,1.]
    assert not glyph(w,a,b,1).any()
    assert not glyph(z,a,a,1).any()


def fields(x,step):
    low=x[:,:30,2].min(1);high=x[:,:30,1].max(1)
    z=x[:,30:].reshape(-1,30//step,step,5)
    y=np.stack([z[:,:,0,0],z[:,:,:,1].max(2),z[:,:,:,2].min(2),z[:,:,-1,3],z[:,:,:,4].sum(2)],axis=2)
    return y,low,high


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","plain","wick")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for key in ("full","plain","wick"):
            mat[key][s]=glyph(*u,1,key)
        u=fields(z,5)
        mat["coarse"][s]=glyph(*u,5)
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
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_missing_mask_normalized=float(np.median(v[hit,3])) if hit.any() else None,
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
