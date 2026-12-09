"""H1-873: sole sign fracture at the middle Haar scale."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f4b270e3182a7f2627a3738eb667ad68d9b2a29e"
def detect(v,valid,amp,step,mode):
    pos=(v>1e-12).astype(int)-(v<-1e-12).astype(int)
    n,w,_=v.shape
    out=np.zeros((n,5));row=np.arange(n)
    fast,mid,slow=pos.transpose(2,0,1)
    ext=(fast==slow)&(fast!=0)
    if mode=="fast":hit=(mid==slow)&(slow!=0)&(fast==-slow)
    else:hit=ext&(mid==-slow)
    if mode!="any":
        old=(pos[:,:-1]==slow[:,1:,None]).all(2)
        hit[:,1:]&=old&valid[:,:-1]
    hit[:,0]=False;hit&=valid
    j=hit.argmax(1);closed=hit.any(1)
    out[:]=np.c_[closed,(j+1)*step/60,slow[row,j],
             np.tanh(v[row,j,1]/np.maximum(amp[row,j],1e-12)),
             np.tanh(v[row,j,2]/np.maximum(amp[row,j],1e-12))]
    out[~closed]=0
    return out


def glyph(r,active,step,mode):
    r=np.where(active,r,0.)
    n,w=r.shape
    pref=lambda z:np.c_[np.zeros(n),z.cumsum(1)]
    u=pref(r);a=pref(active);mag=pref(abs(r))
    v=np.zeros((n,w,3));amp=np.zeros((n,w));g=np.zeros((n,w),bool)
    k=np.arange(8,w+1)
    g[:,k-1]=True
    for j,d in enumerate((1,2,4)):
        v[:,k-1,j]=(u[:,k]-2*u[:,k-d]+u[:,k-2*d])/d
        g[:,k-1]&=(a[:,k]>a[:,k-d])&(a[:,k-d]>a[:,k-2*d])
    amp[:,k-1]=(mag[:,k]-mag[:,k-8])/8
    return detect(v,g,amp,step,mode)


def check():
    v=np.array([[[1,1,1],[1,-1,1],[0,0,0]],[[1,1,1],[-1,1,1],[0,0,0.]]])
    a=np.ones(v.shape[:2]);g=a.astype(bool)
    z=detect(v,g,a,1,"full")
    assert z[0,1]==2/60 and not z[1].any()
    assert detect(v,g,a,1,"fast")[1,1]==2/60
    np.testing.assert_array_equal(z,detect(v[:,:2],g[:,:2],a[:,:2],1,"full"))
    g[0,0]=False
    assert not detect(v,g,a,1,"full").any() and detect(v,g,a,1,"any")[0,0]==1


def fields(x,step):
    x=x.reshape(-1,60//step,step,5)
    o=np.log(x[:,:,0,0]);c=np.log(x[:,:,-1,3])
    return c-o,x[:,:,:,4].sum(2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","any","fast")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,v=fields(z,1)
        for key in ("full","any","fast"):
            mat[key][s]=glyph(p,v>0,1,key)
        p,v=fields(z,5)
        mat["coarse"][s]=glyph(p,v>0,5,"full")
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
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60) if hit.any() else None,
                        median_mid_contrast=float(np.median(v[hit,3])) if hit.any() else None,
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
