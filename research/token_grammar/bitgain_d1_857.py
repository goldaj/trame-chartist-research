"""D1-857: first coding advantage of conditional over marginal signs."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="d2e49cfbcb60ef895af177333bedf3182a4d1b5c"

from research.trame_parallel.valid_bitgain_table import table,fast
from research.trame_parallel.gram_bitgain import scan as reference

def payload(r,shuffle):
    a=r[r!=0]
    if shuffle:
        middle=a[1:-1]
        a=np.r_[a[:1],middle[::2],middle[1::2],a[-1:]]
    _,p,q=reference(a.tolist())
    last=a[-1] if len(a) else 0
    return np.array([1,len(r)/12,np.log2(float(q/p)),a[0] if len(a) else 0,last,
                     float((a>0).mean()) if len(a) else 0,
                     float((a[:-1]!=a[1:]).mean()) if len(a)>1 else 0,
                     1-len(a)/len(r)])

def check():
    a=np.array([1,-1]*6)
    look=table();k=fast(a[None],look)[0]
    assert k==6
    x=payload(a[:k],False);y=payload(a[:k],True)
    np.testing.assert_array_equal(x[[0,1,3,4,5,7]],y[[0,1,3,4,5,7]])
    assert x[2]>=2 and x[2]!=y[2]
    b=np.r_[a[:k],0,0,-1,1]
    assert fast(b[None],look)[0]==k

def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","fixed","ablated","permuted")}
    good=np.zeros(len(end),bool)
    expect=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),12,2,5)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))
    body=z[:,:,1,3]-z[:,:,0,0]
    code=np.sign(body).astype(np.int8)
    lookup=table()
    assert sha256(lookup.tobytes()).hexdigest()=="86d44a1cd07f59d26dc8f39aec6f03f13c7f13da8b2d63c56535d87194dd3298"
    k=fast(code,lookup)
    for i,r in enumerate(code):
        if i%71==0:
            s,_,_=reference(r.tolist());assert k[i]==(s[0] if s else 0)
        hits["fixed"][i]=payload(r[:6],False)
        if k[i]:
            hits["full"][i]=payload(r[:k[i]],False)
            hits["permuted"][i]=payload(r[:k[i]],True)
            hits["ablated"][i,:2]=hits["full"][i,:2]
    for val in hits.values():val[~good]=0.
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
