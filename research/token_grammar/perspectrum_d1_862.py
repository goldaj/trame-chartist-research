"""D1-862: market transfer of six subsequence readers."""
import sys
import numpy as np
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="56452bd44d36f177d96cf0d58bd5450df1123dc4"
from research.trame_parallel import gram_perspectrum as ref

P=np.array([[ord(c)-65 for c in p] for p in ref.PERMS])
def clocks(r):
    n=len(r); now=np.zeros((n,6),int); finish=np.zeros_like(now)
    laps=np.zeros(n,int);mask=np.zeros((n,3),bool);counts=np.zeros((n,3),int)
    full=np.zeros(n,int);covers=full.copy();twice=full.copy()
    for i,c in enumerate(r.T,1):
        advance=(now<3)&(P[np.arange(6),np.minimum(now,2)]==c[:,None])
        now+=advance
        finish=np.where(advance&(now==3),i,finish)
        mask[np.arange(n),c]=True;counts[np.arange(n),c]+=1
        lap=mask.all(1);laps+=lap;mask[lap]=False
        full=np.where((full==0)&(now==3).all(1),i,full)
        covers=np.where((covers==0)&(laps==2),i,covers)
        twice=np.where((twice==0)&(counts>=2).all(1),i,twice)
    return (full,covers,twice),finish

def payload(r,close,finish):
    out=np.zeros((len(r),8))
    hit=np.flatnonzero(close); j=close[hit]
    ok=np.arange(r.shape[1])<j[:,None]
    rr=r[hit];tt=finish[hit];v=(tt>0)&(tt<=j[:,None])
    gap=np.maximum(0,np.where(v,tt,0).max(1)-np.where(v,tt,11).min(1))
    out[hit]=np.column_stack([np.ones(len(hit)),j/10,((rr-1)*ok).sum(1)/j,
                  ((rr==1)&ok).sum(1)/j,rr[:,0]-1,rr[np.arange(len(hit)),j-1]-1,v.mean(1),gap/10])
    return out

def check():
    rng=np.random.default_rng(20261210)
    r=rng.integers(0,3,size=(1024,10))
    (a,c,b),_ = clocks(r)
    for row,i,j,k in zip(r,a,c,b,strict=True):
        s=''.join('ABC'[x] for x in row)
        assert i==ref.scan(s) and (j,k)==ref.clocks(s)
    assert ref.scan("ABACABA")==7 and not ref.scan("ABCABC")

def forms(ts,x,end):
    expect=end[:,None]-tr.H1*np.arange(19,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    z=x[ix].reshape(len(end),10,2,5)
    good=(ts[ix]==expect).all(1)&np.isfinite(z).all((1,2,3))&(z[:,:,0,0]>0).all(1)
    op=z[:,:,0,0];ratio=np.divide(z[:,:,1,3],op,out=np.ones(op.shape),where=op>0)
    r=np.where(ratio<.9988,0,np.where(ratio>1.0012,2,1))
    (a,b,c),t=clocks(r)
    h={k:payload(r,v,t) for k,v in (("full",a),("covers",b),("twice",c),("fixed",np.full(len(r),10)))}
    h["ablated"]=np.zeros_like(h["full"])
    h["ablated"][:,:2]=h["full"][:,:2]
    for v in h.values():v[~good]=0
    return h,good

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
        counts[name]=int(closed.sum());age[name]=float(20*np.mean(qx[sel,1][closed])) if closed.any() else None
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
