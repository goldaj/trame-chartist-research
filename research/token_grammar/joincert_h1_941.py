"""H1-941: unique compatibility across ambiguous channels."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="c04de85f1dc49f402be03279bec4eaafcb22c26ab137a2d524db1374523f50c8"

from itertools import product
from research.trame_parallel.gram_joint_certificate import BODY,WICK,MATCH,parse as original

def scan(b,w,mode):
    n,L=b.shape;bs=np.zeros((n,4),int);ws=bs.copy()
    p=np.array((0,1,2,3) if mode=="identity" else MATCH)
    out=np.zeros((n,8));live=np.ones(n,bool)
    j=np.arange(4)
    for k in range(min(3,L) if mode=="early" else L):
        bv=b[:,k,None];wv=w[:,k,None]
        bs+=(bv!=0)&(bv!=np.array(BODY)[(j+k)%4])
        ws+=(wv!=0)&(wv!=np.array(WICK)[(j+k)%4])
        be=bs<=1;we=ws<=1
        bc=be.sum(1);wc=we.sum(1)
        live&=(bc>=2)&(wc>=2)
        q=be&we[:,p]
        hit=live&(k>=2)&(q.sum(1)==1)
        a=np.flatnonzero(hit);u=q[a].argmax(1)
        out[a]=np.c_[np.ones(len(a)),np.full(len(a),(k+1)/6),np.sin(.5*np.pi*u),np.cos(.5*np.pi*u),
                     bc[a]/4,wc[a]/4,bs[a,u],ws[a,p[u]]]
        if mode=="masked":out[a,2:]=0
        live[a]=False
    return out

def parse(x,m):
    o,h,l,c=x[:,:,0],x[:,:,1],x[:,:,2],x[:,:,3]
    b=np.sign(c-o);w=np.sign((h-np.maximum(o,c))-(np.minimum(o,c)-l))
    return scan(b,w,m)

def check():
    f=np.array(list(product((-1,1),repeat=6)))
    b=np.repeat(f,64,axis=0);w=np.tile(f,(64,1))
    v=scan(b,w,"joined")
    for x,z,a in zip(b,w,v):
        r=original(x,z)
        assert bool(a[0])==bool(r)
        if r:assert a[1]==r[0]/6 and a[4]==r[2]/4 and a[5]==r[3]/4
    q=scan(b,w,"early")
    np.testing.assert_array_equal(q,np.where((v[:,1]<=.5)[:,None],v,0))
    np.testing.assert_array_equal(scan(b,w,"masked")[:,:2],v[:,:2])

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("joined","masked","identity","early")}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(5,-1,-1)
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
    pp["cross"]=pp.pop("joined_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_hours=float(np.median(v[hit,1])*6) if hit.any() else None, late=int((hit&(v[:,1]>.5)).sum()),
                        
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["joined"][ii,0]>0)
    overlap=primary&(mat["identity"][ii,0]>0)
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
