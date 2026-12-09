"""H1-933: coarse bodies stay directed while certified extreme order reverses."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="6c01ab9822c0560f10498736193cf113a4b4f6bb"

def features(x,step):
    b,w=fields(x,step).transpose(2,0,1)
    n,m=b.shape
    d=x.reshape(n,m,step,5)
    hi,lo=d[:,:,:,1],d[:,:,:,2]
    h=hi==hi.max(2,keepdims=True);l=lo==lo.min(2,keepdims=True)
    hf=h.argmax(2);hl=step-1-h[:,:,::-1].argmax(2)
    lf=l.argmax(2);ll=step-1-l[:,:,::-1].argmax(2)
    g1=hf-ll;g2=lf-hl
    order=(g1>0).astype(int)-(g2>0).astype(int)
    live=(d[:,:,:,4].sum(2)>0)&(hi.max(2)>lo.min(2))
    order*=live
    gap=np.maximum(0,np.maximum(g1,g2))/step
    mid=np.sign(d[:,:,step//2,3]-d[:,:,step//2,0])*(order!=0)
    return b,w,order,mid,gap

def glyph(a,step,mode):
    b,w,o,h,g=a
    test=h if mode=="proxy" else o
    bs=np.sign(b)
    ok=test[:,1:]*test[:,:-1]<0
    if mode!="any":ok&=(bs[:,1:]*bs[:,:-1]>0)
    j=1+ok.argmax(1);closed=ok.any(1);i=np.arange(len(b))
    z=np.c_[closed,(j+1)*step/30,g[i,j],test[i,j-1],test[i,j],
            b[i,j-1],b[i,j],w[i,j-1],w[i,j],g[i,j-1]]
    z[~closed]=0
    return z

def check():
    x=np.tile([10.,11.,9.,10.],(1,15,1))
    v=np.concatenate([x,np.ones((1,15,1))],axis=2)
    v[0,0,2]=8;v[0,4,1]=13;v[0,4,3]=11
    v[0,5,1]=13;v[0,9,2]=8;v[0,9,3]=11
    a=features(v,5);np.testing.assert_array_equal(a[2][0,:2],[1,-1])
    q=glyph(a,5,"full")
    assert q[0,1]==10/30
    v[0,10:,1]=200
    np.testing.assert_array_equal(q,glyph(features(v,5),5,"full"))
    v[0,1,1]=13;v[0,2,2]=8
    assert features(v,5)[2][0,0]==0
    assert not glyph(features(v,5),5,"full").any()

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,10)) for k in ("full","coarse","any","proxy")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u=features(z,5)
        for k in ("full","any","proxy"):mat[k][s]=glyph(u,5,k)
        mat["coarse"][s]=glyph(features(z,10),10,"full")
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
    adj=ok[ii];pp={"base":q.copy()}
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
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_certificate_gap=float(np.median(v[hit,2])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
