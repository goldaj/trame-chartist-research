"""H1-935: no monotone path through bodies while both exist through ranges."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="e113499881fefa43db1f37673a459f1133fdbfca"

def discrepancies(lo,hi):
    up=np.maximum.accumulate(lo,1)-hi
    down=lo-np.minimum.accumulate(hi,1)
    return np.maximum.accumulate(up,1),np.maximum.accumulate(down,1)

def parse(x,step,mode):
    n=x.shape[0]
    v=x.reshape(n,-1,step,5)
    o,c=v[:,:,0,0],v[:,:,-1,3]
    l,h=v[:,:,:,2].min(2),v[:,:,:,1].max(2)
    a,b=np.minimum(o,c),np.maximum(o,c)
    if mode=="point":a=b=(a+b)/2
    up,down=discrepancies(a,b)
    ru,rd=discrepancies(l,h)
    eps=1e-10
    good=(up>eps)&(down>eps)
    if mode!="body":good&=(ru<=eps)&(rd<=eps)
    j=good.argmax(1);closed=good.any(1);i=np.arange(n)
    scale=np.maximum(1e-12,(np.maximum.accumulate(h,1)-np.minimum.accumulate(l,1))[i,j])
    u=(up>eps).argmax(1);d=(down>eps).argmax(1)
    z=np.c_[closed,(j+1)*step/12,up[i,j]/scale,down[i,j]/scale,
        -ru[i,j]/scale,-rd[i,j]/scale,(j-u)*step/12,(j-d)*step/12,(c[i,j]-o[i,j])/scale]
    z[~closed]=0
    return z

def check():
    x=np.array([[[2.,4.,.5,2.,1.],[3.,5.,1.,3.,1.],[1.,4.,.25,1.,1.],[20.,21.,19.,20.,1.]]])
    a=parse(x,1,"full")
    assert a[0,1]==3/12
    np.testing.assert_array_equal(a,parse(x[:,:3],1,"full"))
    assert not parse(x[:,:2],1,"full").any()
    y=x[:,:3].copy();y[:,:,1]=y[:,:,2]=y[:,:,0]
    assert not parse(y,1,"full").any()
    assert parse(y,1,"body")[0,0]

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,9)) for k in ("full","coarse","body","point")}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        for k in ("full","body","point"):mat[k][s]=parse(z,1,k)
        mat["coarse"][s]=parse(z,2,"full")
    return mat,ok

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(ht,hx,end)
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
        desc[name]=dict(closed=int(hit.sum()),median_hours=float(np.median(v[hit,1])*12) if hit.any() else None,
                        median_normalized_body_up_violation=float(np.median(v[hit,2])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
