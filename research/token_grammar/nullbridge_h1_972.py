"""H1-972: cross-asset association phase carried through neutral events."""
import json,sys
from hashlib import sha256
from itertools import product
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,rows)
from research.token_grammar.macrosync_d1_824 import time
from research.token_grammar.decouple_h1_971 import check as previous_check
PROTOCOL="H1-972-local-freeze"

def boundaries(b,e):
    n=len(b)
    a,c,d,f=[np.zeros(n,dtype=int) for _ in range(4)]
    prev=np.zeros(n,dtype=int); origin=prev.copy(); depth=prev.copy()
    count=prev.copy()
    first={k:np.zeros((n,5)) for k in ("full","cross_any","echo")}
    for j in range(b.shape[1]):
        x,y=b[:,j],e[:,j]; valid=(x!=0)&(y!=0)
        a+=(x==1)&(y==1);c+=(x==1)&(y==-1)
        d+=(x==-1)&(y==1);f+=(x==-1)&(y==-1)
        count+=valid
        raw=a*f-c*d;s=np.sign(raw)
        active=valid&(s!=0)&(origin>=4)
        g=np.c_[count,np.minimum(depth,17),prev,s,raw/np.maximum(count**2,1)]
        for k,evt in (("full",active&(s==-prev)&(depth>0)),
                      ("echo",active&(s==prev)&(depth>0)),
                      ("cross_any",active&(s==-prev)&(depth==0))):
            mask=evt&(first[k][:,0]==0);first[k][mask]=g[mask]
        known=valid&(s!=0)
        depth=np.where(known,0,depth+(valid&(s==0)))
        origin=np.where(known,count,origin)
        prev=np.where(known,s,prev)
    return first,raw/np.maximum(count**2,1),count

def glyph(b,e):
    first,odds,count=boundaries(b,e)
    common=np.c_[np.ones(len(b)),b.mean(1),e.mean(1),odds,count/17.]
    return {**{k:np.c_[common,v/np.array([17,17,1,1,1])] for k,v in first.items()},
        "last":np.c_[common,np.zeros((len(b),5))]}

def check():
    previous_check()
    x=np.array(list(product(range(4),repeat=7)))
    b=np.where(x<2,1,-1);e=np.where(x%2==0,1,-1)
    f,_,_=boundaries(b,e)
    for k in f:
        ids=np.flatnonzero(f[k][:,0]>0);assert len(ids)>0,k
        q=int(ids[0]); bv,ev=b[q:q+1,:],e[q:q+1,:]
        p,_,_=boundaries(np.insert(bv,3,0,axis=1),np.insert(ev,3,0,axis=1))
        np.testing.assert_array_equal(p[k],f[k][q:q+1])
        stop=int(f[k][q,0])
        assert stop<=7
        p,_,_=boundaries(bv[:,:stop],ev[:,:stop])
        np.testing.assert_array_equal(p[k],f[k][q:q+1])

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==pins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    o=t-3*tr.H1;g=o[:,None]-np.arange(17,-1,-1)*tr.H1
    def make(h,z,lag=0):
        arr,valid,_=gold.on_grid(g-lag,h,z,0)
        return np.sign(np.round(np.diff(arr,axis=1),12)).astype(int),valid.all(1)
    b,okb=make(ht[live],hx[live,3]);et,ex=rows(eb)
    e,oke=make(et,ex);e1,oke1=make(et,ex,tr.DAY)
    valid=okb&oke&oke1
    split=time("2021-01-01")
    a=valid&(t<split-20*tr.H1);ev=valid&(t>=split)
    assert a.sum()>=720 and ev.sum()>=720 and t[a].max()<o[ev].min()
    frames=glyph(b,e);frames["lag"]=glyph(b,e1)["full"]
    fields={"base":q[ev]};diag={}
    for k,f in frames.items():
        w=f[:,0]>0;train=w&a;score=w[ev]
        k0="cross" if k=="full" else k
        vv=q[ev].copy()
        if score.any() and train.sum()>=40:
            vv[score]=np.clip(vv[score]+.5*fit(f,y,train,np.flatnonzero(w&ev)),0,1)
        fields[k0]=vv
        diag[k]=dict(train=int(train.sum()),evaluation=int(score.sum()),
          fitted=bool(train.sum()>=40 and score.any()),
          actual_boundaries=int((f[ev,5]>0).sum()))
    evaluation=summary(t[ev],y[ev],p[ev],fields)
    for k,v in fields.items():
        x=np.clip(v,1e-6,1-1e-6)
        evaluation["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(x)+(1-y[ev])*np.log2(1-x)))
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],**fields)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=pins,training=int(a.sum()),closures=diag,matched=evaluation)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))

