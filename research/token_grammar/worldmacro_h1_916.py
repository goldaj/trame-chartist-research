"""Clocked first-vintage M2 and CPI in a two-market H+1 world token."""
import json
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS, load_month, gold, tr, read, summary, fit, terms, relation, check, rows)
from research.token_grammar.macrosync_d1_824 import asof,time,M2_PIN
from research.token_grammar.worldcpihead_d1_822 import cpi_inputs,CPI_PIN

PROTOCOL="49e7d407f8a1daf2f933142cd30621eacd1d5ffa"
PINS={
    "m2earlyquarter828":"71e73b204be62ef41d497f80cf13531c90c04d4ba1477bbde1ccfd926886e744",
    "m2twomarkets829":"cff1ccca28b419e44a3a44f47dae9374922e4629d8a0c16c9b3d5dfecc4043b8",
    "m2seamrepair826":"a3177daf6d9088c2eb93ff85ace2bc28d581c421541729858c0d28602ac7bc8a",
    "m2vintagepanel908":M2_PIN,
}

def block(first):
    return [first["growth_pct"], first["accel_pp"]]

def inputs():
    data={}
    for k,d in PINS.items():
        raw=Path(f"experiments-local/{k}/first.json").read_bytes()
        assert sha256(raw).hexdigest()==d
        data[k]=json.loads(raw)
    seq=[]
    def add(ref,stamp,values):
        seq.append((time(stamp[:19]),ref,block(values)))
    for k in ("m2earlyquarter828","m2twomarkets829"):
        for month,edition in data[k]["months"].items():
            if edition.get("first_verified"):
                add(month,edition["available_utc"],edition["first_values"])
    original=data["m2seamrepair826"]["evidence"]["20210211"]
    add(original["latest_month"],"2021-02-11T22:30:00",original)
    for edition in data["m2vintagepanel908"]["rows"].values():
        ref=edition["reference_month"]
        if ref!="2021-01":
            add(ref,edition["threshold_gate_utc"],edition["first_encoding"])
    seq.sort()
    assert len({r[1] for r in seq})==len(seq) and all(a[0]<b[0] for a,b in zip(seq,seq[1:]))
    ct,cv=cpi_inputs("printtime_sources/cpi-headline-2017-2021.json")
    return np.array([a[0] for a in seq]),np.array([a[2] for a in seq]),[a[1] for a in seq],ct,np.c_[cv,np.r_[0,np.diff(cv)]]

def join(o,t,v):
    j,ok=asof(o,t)
    age=np.maximum(0,o-t[j])
    return j,ok&(j>=1),v[j],v[np.maximum(0,j-1)],np.c_[age/(35*tr.DAY),age<2*tr.DAY]

def tests():
    check()
    t=np.array([100,200,300]);v=np.array([[1.,2.],[3.,1.],[0.,0.]])
    origin=np.array([199,200,299,300,300+35*tr.DAY+1])
    j,ok,x,prev,age=join(origin,t,v)
    assert j.tolist()==[0,1,1,2,2] and ok.tolist()==[False,True,True,True,False]
    np.testing.assert_array_equal(x[1:3],[[3.,1.],[3.,1.]])
    np.testing.assert_array_equal(prev[1:3],[[1.,2.],[1.,2.]])
    replaced=v.copy();replaced[-1]=[99,99]
    for a,b in zip(join(origin[:3],t,v),join(origin[:3],t,replaced)):
        np.testing.assert_array_equal(a,b)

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
    mt,mv,months,ct,cv=inputs()
    mi,mok,x,xlag,ma=join(o,mt,mv)
    ci,cok,c,clag,ca=join(o,ct,cv)
    valid=bok&eok&mok&cok
    split=time("2021-04-01")
    train=valid&(t<split-20*tr.H1);ev=valid&(t>=split)
    assert t[train].max()<o[ev].min()
    def scope(k):
        return dict(n=int(k.sum()),m2=[months[i] for i in np.unique(mi[k])],
                    cpi_editions=len(np.unique(ci[k])),couples=len(np.unique(np.c_[mi,ci][k],axis=0)))
    counts={"train":scope(train),"evaluation":scope(ev)}
    eligible=all(s["n"]>=720 and len(s["m2"])>=6 and s["cpi_editions"]>=6 for s in counts.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,macros_sha256=PINS,cpi_sha256=CPI_PIN,
        support=counts,fit=eligible)
    if eligible:
        a,z=np.sign(x[:,1]),np.sign(c[:,1])
        fields=dict(markets=mk,m2=np.c_[mk,ma,x],cpi=np.c_[mk,ca,c],clocks=np.c_[mk,ma,ca],
            additive=np.c_[mk,ma,ca,x,c],lag=np.c_[mk,ma,ca,xlag,clag],
            cross=np.c_[mk,ma,ca,x,c,a*z,a*rel[:,0],z*rel[:,0]])
        pred={"base":q[ev]}
        for k,r in fields.items():
            pred[k]=np.clip(q[ev]+.5*fit(r,y,train,np.flatnonzero(ev)),0,1)
        result["matched"]=summary(t[ev],y[ev],p[ev],pred)
        for k,v in pred.items():
            w=np.clip(v,1e-6,1-1e-6)
            result["matched"]["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
        result["against_controls"]={}
        for k in ("m2","cpi","clocks","additive","lag"):
            versus=summary(t[ev],y[ev],p[ev],dict(base=pred["base"],markets=pred["markets"],cross=pred[k]))
            result["against_controls"][k]={n:dict(delta=x["delta"],ci95=x["ci95"])
                for n,x in versus["paired_month"].items()}
        np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],**pred)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
