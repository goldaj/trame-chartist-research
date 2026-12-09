"""H1-874: match physical durations and separate the clock from aggregation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="2616290755f45b328bd75419558bf16e6c8132c2"
from research.token_grammar.haarfracture_h1_873 import glyph as m5glyph,fields


def detect(v,valid,amp,clock_stride,lookback):
    pos=(v>1e-12).astype(int)-(v<-1e-12).astype(int)
    n,w,_=v.shape
    fast,mid,slow=pos.transpose(2,0,1)
    hit=(fast==slow)&(fast!=0)&(mid==-slow)&valid
    hit[:,lookback:]&=(pos[:,:-lookback]==slow[:,lookback:,None]).all(2)&valid[:,:-lookback]
    hit[:,:lookback]=False
    hit&=(np.arange(1,w+1)[None,:]%clock_stride)==0
    j=hit.argmax(1);closed=hit.any(1);row=np.arange(n)
    out=np.c_[closed,(j+1)/60,slow[row,j],
             np.tanh(v[row,j,1]/np.maximum(amp[row,j],1e-12)),
             np.tanh(v[row,j,2]/np.maximum(amp[row,j],1e-12))]
    out[~closed]=0
    return out


def contrasts(r,active):
    r=np.where(active,r,0.)
    n,w=r.shape
    pref=lambda z:np.c_[np.zeros(n),z.cumsum(1)]
    u=pref(r);a=pref(active);mag=pref(abs(r))
    v=np.zeros((n,w,3));amp=np.zeros((n,w));g=np.zeros((n,w),bool)
    k=np.arange(40,w+1)
    g[:,k-1]=True
    for j,d in enumerate((5,10,20)):
        v[:,k-1,j]=(u[:,k]-2*u[:,k-d]+u[:,k-2*d])/d
        g[:,k-1]&=(a[:,k]>a[:,k-d])&(a[:,k-d]>a[:,k-2*d])
    amp[:,k-1]=(mag[:,k]-mag[:,k-40])/40
    return v,g,amp


def check():
    v=np.ones((1,60,3))
    v[0,41,1]=-1
    g=np.ones(v.shape[:2],bool);amp=g.astype(float)
    assert detect(v,g,amp,1,1)[0,1]==42/60
    assert not detect(v,g,amp,5,1).any() and not detect(v,g,amp,5,5).any()
    v[0,44,1]=-1
    assert detect(v,g,amp,5,1)[0,1]==45/60 and detect(v,g,amp,5,5)[0,1]==45/60
    np.testing.assert_equal(detect(v[:,:45],g[:,:45],amp[:,:45],5,5),detect(v,g,amp,5,5))


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","grid","grid_prev5")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        r,v=fields(z,1);u=contrasts(r,v>0)
        for key,clock,lag in (("full",1,1),("grid",5,1),("grid_prev5",5,5)):
            mat[key][s]=detect(*u,clock,lag)
        r,v=fields(z,5)
        mat["coarse"][s]=m5glyph(r,v>0,5,"full")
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
    pair={k:(x[ii[adj],0]>0) for k,x in mat.items()}
    co={a+"_"+b:[int((x&y0).sum()),int((x!=y0).sum())] for a,x in pair.items() for b,y0 in pair.items() if a<b}
    result=dict(pairs_common_and_xor=co,protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
