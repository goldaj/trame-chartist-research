"""D1-853: first Condorcet cycle among three closed adjacent candles."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="fdb5e9ccdfa9d19c4bcad5aa14204d33c07c6196"

def parse(x,mode):
    o,h,l,c,v=x.T
    r=h-l;body=c-o
    vv=np.r_[0.,v[:-1]] if mode=="lagged" else v
    scale=np.maximum(r,1e-12)
    out=np.zeros(8)
    for k in range(4 if mode=="lagged" else 3,len(x)+1):
        a,b,d=k-3,k-2,k-1
        z=np.stack([abs(body[a:k]),r[a:k],vv[a:k]],1)
        votes=np.sign(z-z[[1,2,0]])
        plus=(votes>0).sum(1);minus=(votes<0).sum(1)
        edge=(plus>=2).astype(int)-(minus>=2)
        unanimous=((plus==3)|(minus==3)).mean()
        cyclic=abs(edge.sum())==3
        match=((edge!=0).all() and unanimous==0) if mode=="plain" else cyclic
        if not match:continue
        total=vv[a:k].sum()
        out[:]=[1,k/24,edge.mean(),np.sign(body[d]),vv[d]/total if total>0 else 0,
                body[d]/scale[d],unanimous,np.mean(np.abs(body[a:k])/scale[a:k])]
        if mode=="ablated":out[2:]=0
        break
    return out

def check():
    x=np.array([[10,14,10,13,2],[10,16,10,12,1],[10,15,10,11,3]],float)
    a=parse(x,"full")
    assert a[1]==3/24 and a[2]==1
    np.testing.assert_array_equal(a,parse(np.r_[x,x], "full"))
    np.testing.assert_allclose(a,parse(10*x,"full"),atol=1e-12)
    q=x.copy();q[:,4]=[3,2,1]
    assert not parse(q,"full").any()
    q[:,4]=[1,2,3];q[:,1]=[16,15,14]
    assert parse(q,"plain")[0] and not parse(q,"full").any()
    x[:,4]=1
    assert not parse(x,"full").any()

def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","lagged","ablated","plain")}
    good=np.zeros(len(end),bool)
    for i,t in enumerate(end):
        expect=t-tr.H1*np.arange(23,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
        if not (ts[ix]==expect).all() or not np.isfinite(x[ix]).all() or (x[ix,4]<0).any():continue
        good[i]=True
        for k in hits:hits[k][i]=parse(x[ix],k)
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
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["lagged"][ii,0]>0)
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
