"""H1-945: histogram-preserving, mirror-distinct phrases."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel import gram_formcube as reference

PROTOCOL="bdf7f82f0152486ec33f24683488364a17f4573acc96c7dde7d4a2b029bce955"

def fields(r,k):
    blocks=r[:,:k].reshape(len(r),3,k//3)
    key=np.sort(blocks,axis=2)
    same=((key[:,0]==key[:,1])&(key[:,1]==key[:,2])).all(1)
    w=3**np.arange(k//3)
    order=blocks@w
    canonical=np.minimum(order,blocks[:,:,::-1]@w)
    distinct=lambda z:(z[:,0]!=z[:,1])&(z[:,0]!=z[:,2])&(z[:,1]!=z[:,2])
    if k==9:
        np.testing.assert_array_equal(same&distinct(canonical),same&distinct(blocks[:,:,1]))
    mid=blocks[:,:,1:-1]@3**np.arange(k//3-2)
    central=(1+(mid[:,1]!=mid[:,0]).astype(int)+((mid[:,2]!=mid[:,0])&(mid[:,2]!=mid[:,1])).astype(int))/3
    x=np.column_stack([np.ones(len(r)),np.full(len(r),k/12),blocks.mean((1,2))-1,
            (blocks==1).mean((1,2)),blocks[:,:,0].mean(1)-1,blocks[:,:,-1].mean(1)-1,
            (blocks[:,:,1:]!=blocks[:,:,:-1]).mean((1,2)),central])
    return x, (same,same&distinct(order),same&distinct(canonical))

def encode(r):
    a,(h9,o9,f9)=fields(r,9); b,(h12,o12,f12)=fields(r,12)
    combine=lambda yes,late:np.where(yes[:,None],a,np.where(late[:,None],b,0))
    return dict(full=combine(f9,f12),hist=combine(h9,h12),mirror=combine(o9,o12),
                shortonly=np.where(f9[:,None],a,0),fixed=b)

def check():
    rng=np.random.default_rng(20261210)
    r=rng.integers(0,3,size=(2048,12))
    r[0]=[0,1,2,1,2,0,2,0,1,0,1,2]
    want=np.array([reference.stop(''.join('ABC'[j] for j in v)) for v in r])
    got=encode(r)["full"]
    np.testing.assert_array_equal(want,got[:,1]*12)
    assert want[0]==9
    x=r[:1].copy();x[0,9:]=2
    np.testing.assert_array_equal(encode(x)["full"],got[:1])

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("full","hist","mirror","shortonly","fixed")}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))&(z[:,:,0]>0).all(1)
        ratio=np.divide(z[:,:,3],z[:,:,0],out=np.ones(z.shape[:2]),where=z[:,:,0]>0)
        r=np.where(ratio<.9988,0,np.where(ratio>1.0012,2,1))
        for name,value in encode(r).items():
            mat[name][s]=value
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
                        
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    desc["full"]["length_counts"]=dict(nine=int((mat["full"][ii,1]==.75).sum()),twelve=int((mat["full"][ii,1]==1.).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["fixed"][ii,0]>0)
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
