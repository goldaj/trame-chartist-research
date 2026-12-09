"""D1-836: execute the frozen April macro test after vintage restoration."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrosync_d1_824 import time

PROTOCOL="954149c71c20886fcf9a07e321d6a674154a8cfb"

from research.token_grammar.macrolead_d1_831 import check,clause
from research.token_grammar.macrorestore_d1_836 import extended_inputs,NEW_PIN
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
    split=time("2021-04-01")
    train=ab&(t<split-20*tr.DAY);ev=ab&(t>=split)
    assert t[train].max()<o[ev].min()
    counts={"train":scope(train),"evaluation":scope(ev)}
    audit=json.loads(Path("experiments-local/macrorestore836/first/metrics.json").read_text())
    assert audit["experiment"]["primary_two"]["support"]==counts
    data=np.c_[mk,clock,x,c,z[:,0],z[:,1]*r[:,0]]
    def fc(mask):
        return np.clip(q[ev]+.5*fit(data,y,mask,np.flatnonzero(ev)),0,1)
    whole=fc(train)
    pred_old=np.load("experiments-local/macrorestore836/first/primary_two_private.npz")
    np.testing.assert_array_equal(whole,pred_old["cross"])
    np.testing.assert_array_equal(q[ev],pred_old["base"])
    y1=y[ev];p1=p[ev];base=q[ev]
    mids=np.unique(mi[train]);cids=np.unique(ci[train]);pairs=np.unique(np.c_[mi,ci][train],axis=0)
    families={
        "pair":[(f"{months[m]}/{int(ct[cid])}",(mi==m)&(ci==cid)) for m,cid in pairs],
        "M2":[(months[m],mi==m) for m in mids],
        "CPI":[(str(int(ct[cid])),ci==cid) for cid in cids],
    }
    res={};frame={}
    def bits(v):
        w=np.clip(v,1e-6,1-1e-6)
        return float(-np.mean(y1*np.log2(w)+(1-y1)*np.log2(1-w)))
    def score(v):
        return dict(ba=float(tr.ba(tr.confusion(y1,v,p1).sum(0))),log_bits=bits(v),
          flips_vs_whole=int(np.sum((v>p1)!=(whole>p1))),
          repairs_vs_twin=int(np.sum(((v>p1)==y1)&((base>p1)!=y1))),
          harms_vs_twin=int(np.sum(((v>p1)!=y1)&((base>p1)==y1))))
    for kind,dr in families.items():
        diag=[]
        for i,(tag,drop) in enumerate(dr):
            k=train&~drop;s=scope(k)
            eligible=s["n"]>=150 and len(s["m2"])>=6 and s["cpi_editions"]>=6
            datum=dict(dropped=tag,n_removed=int((train&drop).sum()),fit=eligible,support=s)
            if eligible:
                v=fc(k)
                frame[f"{kind}_{i}"]=v
                datum["score"]=score(v)
            diag.append(datum)
        vals=np.array([v["score"]["ba"] for v in diag if v["fit"]])
        res[kind]=dict(test=diag,eligible=len(vals),median=float(np.median(vals)),worst=float(vals.min()) if len(vals) else None,
                       best=float(vals.max()) if len(vals) else None,above_twin=int((vals>score(base)["ba"]).sum()))
    p2=np.stack([v for k,v in frame.items() if k.startswith("pair_")])
    avg=p2.mean(0)
    all_=dict(base=base,whole=whole,cross=avg)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      gap_audit_sha256=NEW_PIN,cpi_sha256=CPI_PIN,h1_sha256=tr.SOURCE,reference_sha256=ref,
      ethbtc_pins=epins,paxg_pins=gpins,support=counts,score={k:score(v) for k,v in all_.items()},
      deletion=res,pair_aggregate=summary(t[ev],y1,p1,all_))
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t[ev],y=y1,prior=p1,**all_,**frame)
if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
