"""D1-882: native denomination and an algebraic dollar proxy."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,rows)
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="D1-882"

from research.token_grammar.decouple_h1_971 import glyph,check
from research.trame_parallel.valid_midnight_marker import check_midnight

def run(out):
    check();check_midnight(1577836800);root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==pins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    o=t-2*tr.DAY;g=o[:,None]-np.arange(24,-1,-1)*tr.H1
    def make(h,z,lag=0):
        arr,valid,_=gold.on_grid(g-lag,h,z,0)
        return arr,valid.all(1)
    b,okb=make(ht[live],hx[live,3]);et,ex=rows(eb)
    e,oke=make(et,ex);e1,oke1=make(et,ex,tr.DAY)
    valid=okb&oke&oke1
    split=time("2021-01-01")
    a=valid&(t<split-20*tr.DAY);ev=valid&(t>=split)
    if a.sum()<90 or ev.sum()<180:
        out.mkdir(parents=True,exist_ok=True)
        (out/"metrics.json").write_text(json.dumps(dict(train=int(a.sum()),eval=int(ev.sum()),fit=False),sort_keys=True,indent=2))
        return
    assert t[a].max()<o[ev].min()
    encode=lambda x:np.sign(np.round(np.diff(x,axis=1),12)).astype(int)
    bs,es=encode(b),encode(e)
    primary=glyph(bs,es)
    frames={"full":primary["full"],"last":primary["last"],"usd_proxy":glyph(bs,encode(b+e))["full"],"lag":glyph(bs,encode(e1))["full"]}
    for m in frames.values():m[:,[4,5]]*=17/24.
    fields={"base":q[ev]};diag={}
    for k,f in frames.items():
        w=f[:,0]>0;train=w&a;score=w[ev]
        k0="cross" if k=="full" else k
        vv=q[ev].copy()
        if score.any() and train.sum()>=90:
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
