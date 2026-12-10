"""D1-860: wick-validated disjoint reversal certificates."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="cb4d144439edfec7812f939aef2a6fde990ef17f"

def keep_mask(r,w,need_wick):
    ok=(r[:,:-2]==r[:,2:])&(r[:,:-2]*r[:,1:-1]==-1)
    if need_wick:
        ok&=(w[:,1:-1]>w[:,:-2])&(w[:,1:-1]>w[:,2:])
    return np.pad(ok,((0,0),(2,0)))

def scan(h,disjoint):
    prior=h.cumsum(1)>0
    z=np.zeros_like(h)
    w=3 if disjoint else 1
    z[:,w:]=h[:,w:]&prior[:,:-w]
    return np.where(z.any(1),z.argmax(1)+1,0)

def payload(r,w,h,k):
    out=np.zeros((len(k),8))
    hit=np.flatnonzero(k); j=k[hit]; p=np.arange(r.shape[1])<j[:,None]
    rr=r[hit]
    out[hit]=np.column_stack([np.ones(len(hit)),j/12,rr[np.arange(len(hit)),j-1],
                   (rr*p).sum(1)/j,((rr==0)&p).sum(1)/j,(h[hit]&p).sum(1)/12,
                   (w[hit]*p).sum(1)/j,np.where(p,w[hit],0).max(1)])
    return out

def check():
    from itertools import product
    rows=np.array([[1 if k=="A" else -1 for k in s] for s in ("ABABAB","AABABB")])
    np.testing.assert_array_equal(scan(keep_mask(rows,np.zeros_like(rows),False),True),[6,0])
    np.testing.assert_array_equal(scan(keep_mask(rows,np.zeros_like(rows),False),False),[4,5])
    for bits in product((False,True),repeat=6):
        h=np.array((False,False)+bits)
        k=0
        for j in range(3,len(h)+1):
            intervals=[set(range(i-2,i+1)) for i in np.flatnonzero(h[:j])]
            if intervals and not set.intersection(*intervals):
                k=j
                break
        assert scan(h[None,:],True)[0]==k

def forms(ts,x,end):
    expect=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),12,2,5)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))
    r=np.nan_to_num(z[:,:,1,3]-z[:,:,0,0])
    ra=np.nan_to_num(z[:,:,:,1].max(2)-z[:,:,:,2].min(2))
    w=np.clip(np.divide(ra-np.abs(r),ra,out=np.zeros_like(ra),where=ra>0),0,1)
    r=np.sign(r).astype(np.int8)
    h=keep_mask(r,w,True); g=keep_mask(r,w,False)
    hits={"full":payload(r,w,h,scan(h,True)), "fixed":payload(r,w,h,np.full(len(r),12)),
          "overlap":payload(r,w,h,scan(h,False)), "nowick":payload(r,w,g,scan(g,True))}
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
