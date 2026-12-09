"""H1-919: causal handoff between BTC-leading and ETH-leading parse words."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,rows)
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="418318590adfa201944830d05a5f6a8edb30c23e"

def certify(b,e):
    scores=np.stack((b[:,:-1]==e[:,1:],e[:,:-1]==b[:,1:],b[:,1:]==e[:,1:]),2).cumsum(1)
    left,right,now=scores.transpose(2,0,1)
    winner=((left>=np.maximum(right,now)+2).astype(int)-
            (right>=np.maximum(left,now)+2).astype(int))
    winner[:,:3]=0
    return scores,winner

def glyph(b,e):
    score,win=certify(b,e)
    n,w=win.shape;prior=np.zeros(n,int);age=np.zeros(n,int)
    out={k:np.zeros((n,9)) for k in ("full","first","last")}
    for j in range(w):
        a=win[:,j];known=a!=0
        changed=known&(prior!=0)&(a!=prior)
        for k,r in (("full",changed),("first",known),("last",known&(j==w-1))):
            sel=r&(out[k][:,0]==0)
            out[k][sel]=np.c_[np.ones(int(sel.sum())),np.full(int(sel.sum()),(j+1)/16),
                              prior[sel],a[sel],score[sel,j]/(j+1),
                              age[sel]/16,(score[sel,j,0]-score[sel,j,1])/(j+1)]
        age=np.where(known&(a!=prior),j+1,age)
        prior=np.where(known,a,prior)
    return out

def check():
    rnd=np.random.default_rng(20261209)
    b=rnd.integers(-1,2,(2000,17));e=rnd.integers(-1,2,(2000,17))
    x=glyph(b,e)["full"];y=glyph(e,b)["full"]
    assert x[:,0].sum()>0
    np.testing.assert_array_equal(x[:,[0,1,6,7]],y[:,[0,1,6,7]])
    np.testing.assert_array_equal(x[:,[2,3,8]],-y[:,[2,3,8]])
    np.testing.assert_array_equal(x[:,[4,5]],y[:,[5,4]])
    for i in np.flatnonzero(x[:,0])[:20]:
        n=1+int(round(16*x[i,1]))
        np.testing.assert_array_equal(x[i],glyph(b[i:i+1,:n],e[i:i+1,:n])["full"][0])
    assert not glyph(np.ones((1,17)),np.ones((1,17)))["full"].any()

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
          typical_age=float(np.median(f[w&ev,1])*16) if score.any() else None,
          btc_to_eth=int(np.sum(f[w&ev,2]==1)) if k in ("full","lag") else None)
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
