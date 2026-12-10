"""H1-936: split at a unique earlier deletion that repairs a broken common price."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="91b273f98c85696180021398aac3bb0bb4f64394c99a5570c79cc9e02c1fc482"

def parse(x,mode):
    if mode=="body":
        lo=np.minimum(x[:,:,0],x[:,:,3]);hi=np.maximum(x[:,:,0],x[:,:,3])
    else:
        lo=x[:,:,2];hi=x[:,:,1]
    N,L=lo.shape
    out=np.zeros((N,8));alive=np.ones(N,bool)
    for k in range(1,L):
        a,b=lo[:,:k+1],hi[:,:k+1]
        lower=a.max(1);upper=b.min(1)
        ix=np.flatnonzero(alive&(lower>upper))
        alive[ix]=False
        if k<2 or not len(ix):continue
        aa,bb=a[ix],b[ix]
        repair=np.stack([bb[:,np.arange(k+1)!=j].min(1)-
                         aa[:,np.arange(k+1)!=j].max(1) for j in range(k)],1)
        mask=repair>=0
        count=mask.sum(1)
        j=mask.argmax(1)
        if mode!="plain":
            keep=count==1
            ix,aa,bb,repair,j=ix[keep],aa[keep],bb[keep],repair[keep],j[keep]
        spread=np.maximum(aa.max(1)-bb.min(1),0)
        scale=np.maximum(1e-12,bb.max(1)-aa.min(1))
        cur=np.arange(len(ix))
        direction=np.where(aa[:,-1]>bb[:,:-1].min(1),1.,-1.)
        tail=np.c_[j/12,np.maximum(0,repair[cur,j])/scale,
                   (x[ix,j,3]-x[ix,j,0])/scale]
        if mode in ("masked","plain"):tail[:]=0
        out[ix]=np.c_[np.ones(len(ix)),np.full(len(ix),(k+1)/12),direction,
                      spread/scale,(x[ix,k,3]-x[ix,k,0])/scale,tail]
    return out

def check():
    def bars(lo,hi):
        l=np.array(lo,float);h=np.array(hi,float);c=(l+h)/2
        return np.stack((c,h,l,c,np.ones(len(l))),1)[None]
    x=bars([0,1,2.1,50],[2,3,4,52])
    assert parse(x,"unique")[0,1]==3/12
    np.testing.assert_array_equal(parse(x,"unique"),parse(x[:,:3],"unique"))
    y=bars([0,0,2.1],[2,2,4])
    assert not parse(y,"unique").any() and parse(y,"plain")[0,0]
    z=bars([0,0,2.1],[3,3,5])
    assert not parse(z,"unique").any()
    w=x.copy();w[:,:,:4]+=2
    np.testing.assert_allclose(parse(x,"unique"),parse(w,"unique"),atol=1e-12)

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("unique","masked","plain","body")}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        for k in mat:mat[k][s]=parse(z,k)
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
    pp["cross"]=pp.pop("unique_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_hours=float(np.median(v[hit,1])*12) if hit.any() else None,
                        median_normalized_disjoint_gap=float(np.median(v[hit,3])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["unique"][ii,0]>0)
    overlap=primary&(mat["plain"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    correct=(pp["cross"]>p)==y; refok=(q>p)==y
    result["decision_changes"]={"repairs":int((correct&~refok).sum()),"degradations":int((~correct&refok).sum())}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
