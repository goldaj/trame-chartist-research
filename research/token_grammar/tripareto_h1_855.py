"""H1-855: first three pairwise witnesses without a single dominator."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="0b5df6a17b60aeb830b976b3b7e9913d0986b1c8"
def glyph(f,s,step,mode="full"):
    n,w,d=f.shape
    out=np.zeros((n,6))
    for j in range(1,w):
        wins=(f[:,:j,:]>f[:,j,None,:])&(f[:,:j,2:3]>0)
        pairs=np.stack([wins[:,:,0]&wins[:,:,1],wins[:,:,0]&wins[:,:,2],wins[:,:,1]&wins[:,:,2]],axis=2)
        mat=wins if mode=="margin" else pairs
        covered=mat.any(1).all(1)&(f[:,j,2]>0)
        if mode!="allow":covered&=~wins.all(2).any(1)
        ix=j-1-mat[:,::-1,:].argmax(1)
        chosen=covered&(out[:,0]==0)
        x=np.c_[np.ones(n),np.full(n,(j+1)*step/30),s[:,j],(j-ix)*step/30]
        out[chosen]=x[chosen]
    return out


def check():
    f=np.array([[[3.,3.,1.],[3.,1.,3.],[1.,3.,3.],[2.,2.,2.]]])
    s=np.ones((1,4))
    z=glyph(f,s,1)
    assert z[0,1]==4/30
    np.testing.assert_array_equal(z[0,3:],[3/30,2/30,1/30])
    assert not glyph(f[:,:3],s[:,:3],1).any()
    t=f.copy();t[0,0,2]=3
    assert not glyph(t,s,1).any()
    assert glyph(t,s,1,"allow").any()
    np.testing.assert_array_equal(z,glyph(np.concatenate([f,2*f[:,:1]],1),np.ones((1,5)),1))


def fields(x,step):
    x=x.reshape(-1,30//step,step,5)
    o=np.log(x[:,:,0,0]);c=np.log(x[:,:,-1,3])
    f=np.stack([np.round(np.log(x[:,:,:,1].max(2)/x[:,:,:,2].min(2)),12),
                np.abs(np.round(c-o,12)),x[:,:,:,4].sum(2)],axis=2)
    return f,np.sign(np.round(c-o,12))


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","allow","margin")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        p,sg=fields(z,1)
        for key in ("full","allow","margin"):
            mat[key][s]=glyph(p,sg,1,key)
        p,sg=fields(z,5)
        mat["coarse"][s]=glyph(p,sg,5)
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
                        median_witness_age_01=float(np.median(v[hit,3])) if hit.any() else None,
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
