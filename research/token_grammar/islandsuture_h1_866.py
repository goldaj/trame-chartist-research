"""H1-866: one new candle sutures disjoint four-candle price islands."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="bf2f128d1e380ef9f89633db5e9e79e92da793e4"
def glyph(z,step,mode="full"):
    n,w,d=z.shape
    out=np.zeros((n,5))
    for j in range(4,w):
        o,h,l,c,v=z[:,j-4:j+1].transpose(2,0,1)
        lo1=l[:,:2].min(1);lo2=l[:,2:4].min(1)
        hi1=h[:,:2].max(1);hi2=h[:,2:4].max(1)
        hop=lo2-hi1;down=lo1-hi2
        outerlo=np.minimum(lo1,lo2);outerhi=np.maximum(hi1,hi2)
        width=np.maximum(outerhi-outerlo,1e-14)
        gl=np.where(hop>0,hi1,hi2);gh=np.where(hop>0,lo2,lo1)
        if mode=="wick":begin,end=l[:,4],h[:,4]
        else:begin,end=np.minimum(o[:,4],c[:,4]),np.maximum(o[:,4],c[:,4])
        hit=(out[:,0]==0)&(np.maximum(hop,down)>0)&(begin<=gl)&(end>=gh)&(begin>=outerlo)&(end<=outerhi)&(v>0).all(1)
        if mode!="loose":
            hit&=(l[:,:2].max(1)<h[:,:2].min(1))&(l[:,2:4].max(1)<h[:,2:4].min(1))
        x=np.c_[np.ones(n),np.full(n,(j+1)*step/30),np.where(hop>0,1,-1),
                np.maximum(hop,down)/width,np.sign(c[:,4]-o[:,4])]
        out[hit]=x[hit]
    return out


def check():
    z=np.array([[[1.,2.,0.,1.,1.],[2.,3.,1.,2.,1.],[6.,7.,5.,6.,1.],
                 [7.,8.,6.,7.,1.],[2.,6.,2.,6.,1.],[9.,10.,8.,10.,1.]]])
    a=glyph(z,1)
    assert a[0,1]==5/30 and a[0,3]==.25
    np.testing.assert_array_equal(a,glyph(z[:,:5],1))
    w=z[:,:5].copy();w[0,2,2]=2.5
    assert not glyph(w,1).any()
    w=z[:,:5].copy();w[0,4,3]=3
    assert not glyph(w,1).any() and glyph(w,1,"wick").any()


def fields(x,step):
    z=x.reshape(-1,30//step,step,5)
    return np.stack([z[:,:,0,0],z[:,:,:,1].max(2),z[:,:,:,2].min(2),z[:,:,-1,3],z[:,:,:,4].sum(2)],axis=2)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","coarse","loose","wick")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for key in ("full","loose","wick"):
            mat[key][s]=glyph(u,1,key)
        mat["coarse"][s]=glyph(fields(z,5),5)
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
                        median_gap_over_range=float(np.median(v[hit,3])) if hit.any() else None,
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
