"""D1-819: a fourth world-token block, VIX term structure on publication clock."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="360c114af77e253831285c2eb216405e28770d73"


from research.token_grammar.worldstate_h1_904 import terms,relation,rows,check

import csv

PINS={
    "vix":"89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679",
    "vix3m":"fd702d6da77b84d564b2ebd49e9b436b01980800c4663e188fbdff1069dd5853",
}


def vol_history():
    d={}
    for name,pin in PINS.items():
        path=Path("macro_sources")/(name+"_2015_2021.csv")
        assert sha256(path.read_bytes()).hexdigest()==pin
        with path.open() as inp:
            v={int(np.datetime64(r["date"],"s").astype(int)):float(r["close"]) for r in csv.DictReader(inp)}
        assert v and all(0<x<1000 for x in v.values())
        d[name]=v
    k=np.array(sorted(d["vix"].keys()&d["vix3m"].keys()))
    assert np.all(np.diff(k)>0) and k.max()<tr.END
    ratio=np.log(np.array([d["vix3m"][t]/d["vix"][t] for t in k]))
    return k+2*tr.DAY,ratio


def macro(where,t,v):
    j=np.searchsorted(t,where,side="right")-1
    k=np.maximum(j,0);a=where-t[k]
    windows=np.clip(k[:,None]-np.arange(6,-1,-1),0,len(v)-1)
    ok=(j>=6)&(a>=0)&(a<=4*tr.DAY)
    z=np.c_[terms(v[windows]),np.tanh(v[k]),a/(4*tr.DAY)]
    z[~ok]=0
    return z,ok,k


def check_macro():
    t=np.arange(20)*tr.DAY
    x=np.arange(20.)-.2
    boundaries=np.array([t[7]-1,t[7],t[8],t[-1]+5*tr.DAY])
    z,ok,k=macro(boundaries,t,x)
    assert k.tolist()==[6,7,8,19] and ok.tolist()==[True,True,True,False]
    x[-4:]*=-10
    q,_ok,_=macro(boundaries,t,x)
    np.testing.assert_array_equal(q[:3],z[:3])


def run(out):
    check();check_macro();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,invalid,zeros,size=gold.load(Path("gold803/source"))
    grid=t[:,None]-2*tr.DAY-np.arange(6,-1,-1)*tr.DAY
    def make(h,z,lag=0):
        arr,valid,age=gold.on_grid(grid-lag,h,z,0)
        m=terms(arr);a=valid.all(1);m[~a]=0
        return m,a
    b,bok=make(ht[bv],hx[bv,3])
    e,eok=make(*rows(eb));e1,e1ok=make(*rows(eb),7*tr.DAY)
    g,gok=make(*rows(gb));g1,g1ok=make(*rows(gb),7*tr.DAY)
    cut=np.datetime64("2021-04-01","s").astype(int)
    vol_t,vol_v=vol_history()
    origin=grid[:,-1]
    m,mok,mseq=macro(origin,vol_t,vol_v)
    old,oldok,_=macro(origin-7*tr.DAY,vol_t,vol_v)
    common=bok&eok&e1ok&gok&g1ok&mok&oldok
    three=np.c_[b,e,g,relation(b,e),relation(b,g),relation(e,g)]
    real=np.c_[relation(b,m),relation(e,m),relation(g,m)]
    late=np.c_[relation(b,old),relation(e,old),relation(g,old)]
    frames=dict(three=three,macro=m,add=np.c_[three,m],
        cross=np.c_[three,m,real],lag=np.c_[three,m,late],
        age=np.c_[three,m[:,[0,7]]])
    train=common&(t<cut-20*tr.DAY)
    ev=common&(t>=cut)
    matched=pooled=None
    pp={"base":q.copy()}
    if train.sum()>=90 and ev.any():
        assert t[train].max()<origin[ev].min()
        for k,r in frames.items():
            pp[k]=q.copy();pp[k][ev]=np.clip(q[ev]+.5*fit(r,y,train,np.flatnonzero(ev)),0,1)
        pooled=summary(t,y,p,pp)
        matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,paxg_pins=gpins,vix_sources=PINS,
      paxg_zero_volume_exclusion=zeros,paxg_invalid_exclusion=invalid,paxg_source_bytes=size,
      training=int(train.sum()),eval=int(ev.sum()),train_vix_sessions=len(np.unique(mseq[train])),
      eval_vix_sessions=len(np.unique(mseq[ev])),matched=matched,pooled=pooled,
      vix_age_quantiles_days=(np.quantile(m[ev,7],[0,.5,.95,1])*4).tolist(),
      distinct_vix_signs=sorted(np.unique(m[ev,4]).astype(int).tolist()),
      macro_terms_closed=int(m[ev,0].sum()))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=ev,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
