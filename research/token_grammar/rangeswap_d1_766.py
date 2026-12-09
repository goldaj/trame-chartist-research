"""D1-766: the first ordered outside sweep of a closed hourly frame."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="8c0045b7cfda1ed747ab05ea0b234dc59ab8a5a4"
def barcut(low,high,close,lo,hi,step,mode):
    n,w=low.shape
    valid=hi>lo
    bot=low<lo[:,None]; top=high>hi[:,None]
    def first(x):
        return np.where(x.any(1),x.argmax(1),w)
    down=first(bot);up=first(top)
    one=np.minimum(down,up);two=np.maximum(down,up)
    order=np.sign(down-up)
    j=one if mode=="single" else two
    hit=valid&(j<w)&(order!=0)
    # A same-bar double touch is permanently ambiguous.
    j=np.minimum(j,w-1)
    c=close[np.arange(n),j]
    gap=np.where(valid,hi-lo,1.)
    z=np.c_[hit,(j+1)*step,order,(two-one)*step/60,(c-lo)/gap-.5]
    if mode=="single":z[:,3]=0
    if mode=="blind":z[:,2]=0
    z[~hit]=0
    return z


def forms(ts,x,end,step):
    modes=("full","blind","single") if step==1 else ("full",)
    hits={k:np.zeros((len(end),5)) for k in modes}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(1439,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        raw=x[ix].reshape(-1,24,60//step,step,5)
        low=raw[:,:,:,:,2].min(3)
        high=raw[:,:,:,:,1].max(3)
        c=raw[:,:,:,-1,3]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(raw).all((1,2,3,4))
        for h in range(1,24):
            lo=low[:,h-1].min(1);hi=high[:,h-1].max(1)
            for mode in modes:
                z=barcut(low[:,h],high[:,h],c[:,h],lo,hi,step,mode)
                old=hits[mode][s];use=(old[:,0]==0)&(z[:,0]>0)
                z[:,1]=(z[:,1]+h*60)/1440
                old[use]=z[use]
    return hits,valid


def check():
    lo=np.array([0.]);hi=np.array([10.])
    l=np.array([[-1.,2.,5.,4.]])
    h=np.array([[3.,8.,11.,6.]])
    c=np.array([[2.,4.,8.,5.]])
    z=barcut(l,h,c,lo,hi,1,"full")
    assert z[0,0]==1 and z[0,1]==3 and z[0,2]==-1
    assert not barcut(l[:,:2],h[:,:2],c[:,:2],lo,hi,1,"full")[0,0]
    assert not barcut(l[:,:1],h[:,2:3],c[:,:1],lo,hi,1,"full")[0,0]
    np.testing.assert_array_equal(z,barcut(l[:,:3],h[:,:3],c[:,:3],lo,hi,1,"full"))

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end,1)
    a5,v5=forms(mt,mx,end,5)
    good=oo&v&v5
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(**a,coarse=a5["full"])
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_hours=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
