"""D1-836: execute the frozen April macro test after vintage restoration."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrosync_d1_824 import time

PROTOCOL="e0b12b3b56ddd3b3b76f5f5f76b7fb14d785c2e1"

from research.token_grammar.macrolead_d1_831 import check,clause
NEW_PIN="09b470c171e8a35db9c3cd6669e5fc56a6d69134a94868a898883340f073240b"

def extended_inputs():
    raw=Path("experiments-local/m2gapcheck922/first.json").read_bytes()
    assert sha256(raw).hexdigest()==NEW_PIN
    data=json.loads(raw)
    assert data["extra"]==2 and not data["fit"] and data["macro_pins"]==PINS and data["cpi_sha256"]==CPI_PIN
    a,b,months,ct,cv=inputs()
    seq=list(zip(a,months,b.tolist()))
    for key in ("2020-06","2020-09"):
        v=data["months"][key]
        assert v["verified"] and v["explicit"] and set(v["format_crosscheck"])=={"html","pdf"}
        seq.append((time(v["available_utc"][:19]),key,[v["first_values"][p] for p in ("growth_pct","accel_pp")]))
    seq.sort()
    assert len({k for _,k,_ in seq})==len(seq) and all(f[0]<g[0] for f,g in zip(seq,seq[1:]))
    return np.array([a for a,_,_ in seq]),np.array([b for _,_,b in seq]),[k for _,k,_ in seq],ct,cv,data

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
    def make(h,z):
        a,b,_=gold.on_grid(grid,h,z,0)
        return terms(a),b.all(1)
    b,bok=make(ht[live],hx[live,3]);e,eok=make(*rows(eb));g,gok=make(*rows(gb))
    r=relation(b,e);mk=np.c_[b,e,r];three=np.c_[mk,g,relation(b,g),relation(e,g)]
    mt,mv,months,ct,cv,source=extended_inputs()
    mi,mok,x,xlag,ma=join(o,mt,mv)
    ci,cok,c,clag,ca=join(o,ct,cv)
    ab=bok&eok&mok&cok
    ag=np.c_[np.sign(x[:,1]),np.sign(c[:,1])]
    clock,z=clause(ma,ca,ag)
    def scope(k):
        return dict(n=int(k.sum()),m2=[months[i] for i in np.unique(mi[k])],
              cpi_editions=len(np.unique(ci[k])),couples=len(np.unique(np.c_[mi,ci][k],axis=0)))
    result={}
    for name,cut,v,market in (("primary_two","2021-04-01",ab,mk),
      ("common_two","2021-07-01",ab&gok,mk),("common_three","2021-07-01",ab&gok,three)):
        train=v&(t<time(cut)-20*tr.DAY);ev=v&(t>=time(cut))
        assert t[train].max()<o[ev].min()
        counts={"train":scope(train),"evaluation":scope(ev)}
        eligible=all(s["n"]>=90 and len(s["m2"])>=6 and s["cpi_editions"]>=6 for s in counts.values())
        key="two" if name=="primary_two" else "three"
        expected=source["support"]["/".join(("D1","new",key,cut))]
        assert all(counts[k]==dict(n=x["n"],m2=x["m2"],cpi_editions=x["cpi"],couples=x["pairs"]) for k,x in expected.items())
        item=dict(support=counts,fit=eligible)
        if eligible:
            field=dict(markets=market,clocks=np.c_[market,clock],additive=np.c_[market,clock,x,c],
                       lag=np.c_[market,clock,xlag,clag],cross=np.c_[market,clock,x,c,z[:,0],z[:,1]*r[:,0]])
            pred={"base":q[ev]}
            for k,raw in field.items():
                pred[k]=np.clip(q[ev]+.5*fit(raw,y,train,np.flatnonzero(ev)),0,1)
            item["matched"]=summary(t[ev],y[ev],p[ev],pred)
            for k,vv in pred.items():
                w=np.clip(vv,1e-6,1-1e-6)
                item["matched"]["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
            np.savez_compressed(out/(name+"_private.npz"),t=t[ev],y=y[ev],prior=p[ev],**pred)
        result[name]=item
    assert result["common_two"]["support"]==result["common_three"]["support"]
    output=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,paxg_pins=gpins,macro_pins=PINS,cpi_sha256=CPI_PIN,gap_audit_sha256=NEW_PIN,experiment=result)
    (out/"metrics.json").write_text(json.dumps(output,indent=2,sort_keys=True)+"\n")

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
