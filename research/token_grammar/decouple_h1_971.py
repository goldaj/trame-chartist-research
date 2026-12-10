"""H1-971: cross-asset contingency determinant flips."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,rows)
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="H1-971-local-freeze"

def glyph(b,e):
    valid=(b!=0)&(e!=0)
    signs=[(1,1),(1,-1),(-1,1),(-1,-1)]
    a,c,d,f=[((b==x)&(e==y)&valid).cumsum(axis=1) for x,y in signs]
    n=a+c+d+f
    prior=np.sign(a*f-c*d)
    full=np.sign(a+c-d-f);side=np.sign(a+d-c-f)
    odds=(a*f-c*d)/np.maximum(n**2,1)
    margin=(full[:,1:]*full[:,:-1]>0)&(side[:,1:]*side[:,:-1]>0)
    hit=(n[:,:-1]>=4)&(prior[:,1:]*prior[:,:-1]<0)&(n[:,1:]>n[:,:-1])
    out={}
    common=np.c_[np.ones(len(b)),b.mean(1),e.mean(1),odds[:,-1],n[:,-1]/17.]
    for mode,event in (("full",hit&margin),("cross_any",hit)):
        j=1+event.argmax(1);m=event.any(1);i=np.arange(len(b))
        g=np.c_[(j+1)/17.,odds[i,j-1],odds[i,j],full[i,j],side[i,j]]
        out[mode]=np.c_[common,g*m[:,None]]
    out["last"]=np.c_[common,np.zeros((len(b),5))]
    return out

def check():
    b=np.array([[1,1,1,-1,-1,-1,1,1,1]])
    e=np.array([[1,1,-1,1,-1,1,-1,1,-1]])
    assert not glyph(np.ones((1,8)),np.ones((1,8)))["full"][:,5:].any()
    rng=np.random.default_rng(20261210)
    r=rng.choice((-1,1),(4096,9));s=rng.choice((-1,1),(4096,9))
    x=glyph(r,s)["full"];y=glyph(r[:,:8],s[:,:8])["full"]
    i=(x[:,5]>0)&(x[:,5]<=8/17.)
    assert i.any()
    np.testing.assert_array_equal(x[i,5:],y[i,5:])
    assert np.all(x[i,6]*x[i,7]<0)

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
