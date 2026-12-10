"""D1-859: event-driven signing of chord area."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="ae8d333cae3babb0586b9a6fc864d45f3a949dab"

def area(r):
    p=np.cumsum(r,axis=1)
    return p,2*p.cumsum(1)-p*np.arange(1,p.shape[1]+1)

def scan(r):
    p,a=area(r)
    ok=np.zeros(r.shape,bool)
    ok[:,3:]=(p[:,3:]==p[:,1:-2])&(r[:,3:]*r[:,2:-1]==-1)&(a[:,3:]*a[:,1:-2]<0)
    return np.where(ok.any(1),ok.argmax(1)+1,0)

def payload(r,k):
    out=np.zeros((len(r),8))
    hit=np.flatnonzero(k)
    j=k[hit]; p,a=area(r)
    out[hit]=np.column_stack([np.ones(len(hit)),j/12,p[hit,j-1]/j,
                              a[hit,j-1]/j**2,np.sign(a[hit,j-3]),
                              r[hit,j-1],((r[hit]==0)&(np.arange(12)<j[:,None])).sum(1)/j,r[hit,0]])
    return out

def check():
    from itertools import product
    r=np.array(list(product((-1,1),repeat=12)),dtype=np.int8)
    k=scan(r);seen={}
    witness=None
    for s,j in zip(r,k,strict=True):
        key=(int(s.sum()),s[0],s[-1])
        mode=j>0
        if key in seen and seen[key]!=mode:
            witness=(s,j)
            break
        seen[key]=mode
    assert witness is not None
    h=np.flatnonzero(k)
    q=np.where(np.arange(12)>=k[h,None],-r[h],r[h])
    np.testing.assert_array_equal(scan(q),k[h])
    np.testing.assert_array_equal(scan(-r),k)

def forms(ts,x,end):
    expect=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),12,2,5)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))
    r=np.sign(np.nan_to_num(z[:,:,1,3]-z[:,:,0,0])).astype(np.int8)
    q=r[:,[0,2,4,6,8,10,1,3,5,7,9,11]]
    hits={"full":payload(r,scan(r)),"fixed":payload(r,np.full(len(r),12)),
          "permuted":payload(q,scan(q))}
    hits["ablated"]=np.zeros_like(hits["full"])
    hits["ablated"][:,:2]=hits["full"][:,:2]
    for v in hits.values(): v[~good]=0
    return hits,good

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
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    train_emissions={}
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["fixed"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_hours=age,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
