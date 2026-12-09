"""H1-923: restore only missing vintage rows on same hourly experiment."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrorestore_d1_836 import extended_inputs,NEW_PIN
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="c304ea7b5e9d373a0a265328a83db0bc3551be8a"

def run(out):
    tests()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    o=t-3*tr.H1;grid=o[:,None]-np.arange(6,-1,-1)*tr.H1
    def make(h,z):
        arr,valid,_=gold.on_grid(grid,h,z,0)
        return terms(arr),valid.all(1)
    b,bok=make(ht[live],hx[live,3]);e,eok=make(*rows(eb))
    rel=relation(b,e);mk=np.c_[b,e,rel]
    configs={}
    ext=extended_inputs()
    split=time("2021-04-01")
    for a,data in (("old",inputs()),("new",ext[:5])):
        mt,mv,months,ct,cv=data
        mi,mok,x,xlag,ma=join(o,mt,mv)
        ci,cok,c,clag,ca=join(o,ct,cv)
        valid=bok&eok&mok&cok
        train=valid&(t<split-20*tr.H1);ev=valid&(t>=split)
        assert t[train].max()<o[ev].min()
        expected=ext[5]["support"][f"H1/{a}/two/2021-04-01"]
        def count(k):
            return dict(n=int(k.sum()),m2=[months[i] for i in np.unique(mi[k])],
                      cpi=len(np.unique(ci[k])),pairs=len(np.unique(np.c_[mi,ci][k],axis=0)))
        assert expected==dict(train=count(train),evaluation=count(ev))
        assert all(expected[k]["n"]>=720 and len(expected[k]["m2"])>=6 and expected[k]["cpi"]>=6 for k in expected)
        s,z=np.sign(x[:,1]),np.sign(c[:,1])
        fields=dict(markets=mk,m2=np.c_[mk,ma,x],cpi=np.c_[mk,ca,c],clocks=np.c_[mk,ma,ca],
            additive=np.c_[mk,ma,ca,x,c],lag=np.c_[mk,ma,ca,xlag,clag],
            cross=np.c_[mk,ma,ca,x,c,s*z,s*rel[:,0],z*rel[:,0]])
        configs[a]=(train,ev,fields,expected)
    ev=configs["old"][1]
    assert np.array_equal(ev,configs["new"][1])
    common=configs["old"][0]&configs["new"][0]
    forecasts={};comp={}
    for name in ("old","new","old_common","new_common"):
        mask,_,fs,_=configs[name.split("_")[0]]
        train=common if name.endswith("_common") else mask
        pred={"base":q[ev]}
        for k,r in fs.items():
            pred[k]=np.clip(q[ev]+.5*fit(r,y,train,np.flatnonzero(ev)),0,1)
        forecasts[name]=pred
        s=summary(t[ev],y[ev],p[ev],pred)
        for k,v in pred.items():
            w=np.clip(v,1e-6,1-1e-6)
            s["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
        comp[name]=s
    old=json.loads(Path("experiments-local/worldmacro916/first/metrics.json").read_text())
    assert old["matched"]==comp["old"]
    pairs={}
    for k in ("additive","cross"):
        qx=dict(base=forecasts["new"]["base"],cross=forecasts["new"][k],old=forecasts["old"][k],
                    old_common=forecasts["old_common"][k],new_common=forecasts["new_common"][k])
        pairs[k]=summary(t[ev],y[ev],p[ev],qx)["paired_month"]
    np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],
        **{f"{n}_{k}":v for n,f in forecasts.items() for k,v in f.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,macros_sha256=PINS,cpi_sha256=CPI_PIN,
      gap_audit_sha256=NEW_PIN,shared_train=int(common.sum()),support={n:x[-1] for n,x in configs.items()},
      tests=comp,contrasts=pairs)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
