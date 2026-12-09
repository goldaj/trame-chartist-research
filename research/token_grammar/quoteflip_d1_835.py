"""D1-835: exact first reversal of one ordinal relation after quote conversion."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,rows)
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="730a882c337c4a732f758fa821ed1471ab639958"

def glyph(b,e,g,mode):
    # All arguments are log prices; translation removes starting quote levels.
    assert b.shape==e.shape==g.shape
    x,y,z=[a-a[:,:1] for a in (b,e,g)]
    synthetic=x+y
    v=np.round(np.dstack((y-x,y-z,synthetic-x,synthetic-z)),12)
    native=np.sign(v[:,:,:2]);priced=np.sign(v[:,:,2:])
    prod=native*priced
    hit=((prod==-1).sum(2)==1)&((prod==1).sum(2)==1)
    if mode=="two":
        hit=(prod==-1).all(2)
    hit[:,:2]=False
    if mode=="late":
        hit[:,:-1]=False
    i=np.arange(len(x));k=hit.argmax(1);closed=hit.any(1)
    out=np.c_[closed,k/6,(prod[i,k,0]==-1).astype(int)-(prod[i,k,1]==-1),
          native[i,k],priced[i,k],v[i,k],z[i,k]]
    out[~closed]=0
    return out

def check():
    b=np.array([[0,1,2,3.]])
    e=np.array([[0,-1,.5,3.]])
    g=np.array([[0,4,5,6.]])
    a=glyph(b,e,g,"full")
    assert a[0,0]==1 and a[0,1]==2/6 and a[0,2]==1
    assert a[0,3:7].tolist()==[-1,-1,1,-1]
    assert not glyph(b,e,g,"late").any()
    np.testing.assert_array_equal(a,glyph(b[:,:3]+3,e[:,:3]+8,g[:,:3]-2,"full"))
    assert not glyph(b,e,g,"two").any()

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    o=t-2*tr.DAY;grid=o[:,None]-np.arange(6,-1,-1)*tr.DAY
    def make(h,z,lag=0):
        arr,k,_=gold.on_grid(grid-lag,h,z,0)
        return arr,k.all(1)
    b,okb=make(ht[live],hx[live,3]);et,ex=rows(eb)
    e,oke=make(et,ex);e1,oke1=make(et,ex,7*tr.DAY)
    g,okg=make(*rows(gb))
    valid=okb&oke&oke1&okg
    cut=time("2021-04-01")
    a=valid&(t<cut-20*tr.DAY);ev=valid&(t>=cut)
    assert a.sum()>=90 and ev.sum()>=90 and t[a].max()<o[ev].min()
    frames=dict(full=glyph(b,e,g,"full"),lag=glyph(b,e1,g,"full"),
                late=glyph(b,e,g,"late"),two=glyph(b,e,g,"two"))
    pred={"base":q[ev]};closures={}
    for k,f in frames.items():
        w=f[:,0]>0;train=w&a;score=w[ev]
        k0="cross" if k=="full" else k
        vv=q[ev].copy()
        if score.any() and train.sum()>=40:
            vv[score]=np.clip(vv[score]+.5*fit(f,y,train,np.flatnonzero(w&ev)),0,1)
        pred[k0]=vv
        closures[k]=dict(train=int(train.sum()),evaluation=int(score.sum()),
          fitted=bool(train.sum()>=40 and score.any()),
          typical_age=float(np.median(f[w&ev,1])*6) if score.any() else None,
          btc_pair=int(np.sum(f[w&ev,2]==1)),paxg_pair=int(np.sum(f[w&ev,2]==-1)))
    d=summary(t[ev],y[ev],p[ev],pred)
    for k,v in pred.items():
        x=np.clip(v,1e-6,1-1e-6)
        d["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(x)+(1-y[ev])*np.log2(1-x)))
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],**pred)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,paxg_pins=gpins,training=int(a.sum()),closures=closures,matched=d)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
