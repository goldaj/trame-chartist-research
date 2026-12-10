"""D1-861: full-support open wick prefix and KNN."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="d968440190cbcb49ec39b91be4c8f87c3cf194bc"
from research.token_grammar.wickshield_d1_860 import keep_mask,scan

def features(r,w):
    h=keep_mask(r,w,True)
    p=np.arange(1,7)
    last=(h*p).max(1)
    return np.column_stack([r.mean(1),r[:,-1],(r==0).mean(1),w.mean(1),w.max(1),
                      h.mean(1),np.where(last>0,(6-last)/6,0),scan(h,True)>0])

def neighbor(x,y,train,ev,k=64):
    a=x[train]; m=a.mean(0); sd=np.maximum(1.,a.std(0)); u=(a-m)/sd
    v=(x[ev]-m)/sd; w=y[train].astype(float)
    d=((v[:,None,:]-u[None,:,:])**2).sum(2)
    assert 1<=k<=len(u)
    at=np.partition(d,k-1,axis=1)[:,k-1]
    near=d<=at[:,None]
    return (near@w)/near.sum(1)-w.mean()

def check():
    x=np.array([[0.],[0.],[2.],[0.]])
    y=np.array([0,1,1,1])
    v=neighbor(x,y,np.array([True,True,True,False]),np.array([3]),k=1)
    np.testing.assert_allclose(v,[.5-2/3])
    q=np.array([[1,-1,1,-1,1,-1]]);w=np.array([[.2,.7,.2,.1,.4,.3]])
    r=[0,2,4,1,3,5]
    np.testing.assert_allclose(features(q,w)[:,:5],features(q[:,r],w[:,r])[:,:5])

def forms(ts,x,end):
    expect=end[:,None]-tr.H1*np.arange(11,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),6,2,5)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))
    r=np.nan_to_num(z[:,:,1,3]-z[:,:,0,0])
    ra=np.nan_to_num(z[:,:,:,1].max(2)-z[:,:,:,2].min(2))
    w=np.clip(np.divide(ra-np.abs(r),ra,out=np.zeros_like(ra),where=ra>0),0,1)
    r=np.sign(r).astype(np.int8)
    f=features(r,w);p=[0,2,4,1,3,5]
    c=f.copy();c[:,5:]=0
    return dict(full=f,content=c,permuted=features(r[:,p],w[:,p])),good

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(ht,hx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii]
    pp={"base":q.copy()}
    assert rich.sum()>short.sum()>500 and adj.any()
    for method,fn in (("ridge",fit),("neighbors",neighbor)):
        for name,m in a.items():
            for width,sel in (("short",short),("long",rich)):
                key="_".join((method,name,width))
                p0=q.copy()
                p0[adj]=np.clip(q[adj]+.5*fn(m,yy,sel,ii[adj]),0,1)
                pp[key]=p0
    pp["cross"]=pp.pop("neighbors_full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),nonzero_motif=int((a["full"][ii[adj],5]>0).sum()),
      already_two_disjoint=int((a["full"][ii[adj],7]>0).sum()),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
