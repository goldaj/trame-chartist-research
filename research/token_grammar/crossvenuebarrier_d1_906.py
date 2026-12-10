"""Frozen cross-barrier H1 head: transfer inputs across venues at fixed origins."""
from hashlib import sha256
from pathlib import Path
import sys,json
import numpy as np
from research.token_grammar.crosscouple_d1_905 import make,check,tr,read,gather,fit,summary
from research.token_grammar.venueglyph_h1 import tape
PROTOCOL="D1-906-preregistered"
def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);b,bpins,rej=tape(root/"crossvenue02")
    bt=np.array(sorted(b));bx=np.c_[np.array([b[t] for t in bt]),np.ones(len(bt))]
    assert bt.max()<tr.END+1
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    x,xok,_=make(ht,hx,ts-2*tr.DAY);z,zok,_=make(bt,bx,t-2*tr.DAY)
    co=xok[ii]&zok&oo[ii]&(t>=stamp("2020-01-01"));assert co.sum()>600
    t,y,p,q=(a[co] for a in (t,y,p,q));ii=ii[co]
    n=len(t);pick=np.flatnonzero(co)
    train=(ts<stamp("2017-01-01")-20*tr.DAY)&xok&oo
    pp={"base":q.copy()};counts={}
    for age,m in (("long",train),("short",train&(ts>=stamp("2015-01-01")))):
        for f0 in ("front","shared","simple"):
            common=np.vstack([x[f0],z[f0][pick]])
            trainmask=np.r_[m,np.zeros(len(t),dtype=bool)]
            v=fit(common,np.r_[yy,np.zeros(n,dtype=bool)],trainmask,np.r_[ii,np.arange(len(ts),len(ts)+n)]).reshape(2,n)
            for tag,d in zip(("stamp","binance"),v,strict=True):pp[f"{tag}_{f0}_{age}"]=np.clip(q+.5*d,0,1)
    pp["cross"]=pp.pop("binance_front_long")
    sc=x["front"][ii,-4];bc=z["front"][pick,-4]
    counts=dict(stamp=int((sc>0).sum()),binance=int((bc>0).sum()),different=int((sc!=bc).sum()),
            alignment="same UTC closed grid, exclusively Bitstamp labels")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              coverage=n,cutoff_train=int(ts[train].max()),bins=counts,binance_pins=bpins,binance_invalid=rej,
              bitstamp_sha256=tr.SOURCE,reference_sha256=base,pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
