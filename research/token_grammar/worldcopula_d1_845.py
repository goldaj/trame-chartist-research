"""D1-845: normalized density correction on three market payloads."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,terms,rows)
from research.token_grammar.worldtoken_d1_839 import NAMES
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="3437d04591d05751c3a99f10b70f847be686e9b6"

def law(z):
    p=np.ones((3,3,3));np.add.at(p,tuple(z.T),1);p/=p.sum()
    independent=p.sum((1,2))[:,None,None]*p.sum((0,2))[None,:,None]*p.sum((0,1))[None,None,:]
    return np.sqrt(p/independent)

def joint(probs,fac):
    marg=[p.reshape(-1,9,3).sum(1) for p in probs]
    norm=np.einsum("ni,nj,nk,ijk->n",*marg,fac)
    c=np.array([p.reshape(-1,9,3).argmax(1)*3+np.arange(3)[None,:] for p in probs])
    pool=np.arange(len(norm))[:,None]
    u,v,w=[p[pool,k] for p,k in zip(probs,c)]
    m=u[:,:,None,None]*v[:,None,:,None]*w[:,None,None,:]*fac
    symbols=np.array(np.unravel_index(m.reshape(len(norm),27).argmax(1),(3,3,3))).T
    selected=np.column_stack([k[np.arange(len(norm)),symbols[:,i]] for i,k in enumerate(c)])
    return norm,selected

def check():
    rng=np.random.default_rng(20261209)
    p=rng.random((3,4,27));p/=p.sum(2,keepdims=True)
    fac=law(rng.integers(0,3,(90,3)))
    obj,m=joint(p,np.ones((3,3,3)))
    np.testing.assert_allclose(obj,1)
    np.testing.assert_array_equal(m,p.argmax(2).T)
    z=np.arange(27)%3
    a,b,c=p[:,0]
    full=a[:,None,None]*b[None,:,None]*c[None,None,:]*fac[z[:,None,None],z[None,:,None],z[None,None,:]]
    norm,m=joint(p,fac)
    np.testing.assert_allclose(norm[0],full.sum())
    assert tuple(m[0])==np.unravel_index(full.argmax(),full.shape)

def run(out):
    check();f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    t=np.arange(time("2020-01-01"),tr.END,tr.DAY);o=t-2*tr.DAY
    grid=o[:,None]-np.arange(6,-1,-1)*tr.DAY
    def market(x,y,lag=0):
        a,b,_=gold.on_grid(grid-lag,x,y,0);w=terms(a)
        return w[:,4].astype(int)+1,b.all(1)
    g=rows(gb)
    b,z=market(ht[live],hx[live,3]);e,ze=market(*rows(eb));p,zp=market(*g);lag,zl=market(*g,tr.DAY)
    cut=time("2021-04-01");mask=(t<cut-20*tr.DAY)&z&ze&zp&zl
    assert mask.sum()>=90
    f=Path("experiments-local/worldtoken839/first")
    v=np.load(f/"private.npz")
    plans={k:np.load(f"experiments-local/{p}/first/private.npz") for k,p in {
                "M2":"dualagenda844","CPI":"worldcalendar840"}.items()}
    targets=v["t"];i=np.arange(len(targets))
    for k,pl in plans.items():np.testing.assert_array_equal(pl["t"],targets)
    masks={k:v[k+"_conditional_mask"] for k in NAMES}
    masks["M2"]=plans["M2"]["M2"];masks["CPI"]=plans["CPI"]["scheduled"]
    market_names=NAMES[:3]
    pay=[v[k+"_conditional_word"] for k in market_names]
    true=np.column_stack([v[k+"_payload"] for k in market_names])
    event=np.column_stack([v[k+"_mask"] for k in market_names])
    allow=np.column_stack([masks[k].argmax(1)==2 for k in market_names]).all(1)
    common=allow&(event==2).all(1)
    assert common.sum()==len(targets) # exact cohort; parameterization requires three new payloads
    all_masks=np.column_stack([masks[k].argmax(1)==v[k+"_mask"] for k in NAMES]).all(1)
    other=np.column_stack([(v[k+"_mask"]!=2)|(v[k+"_conditional_word"].argmax(1)==v[k+"_payload"]) for k in NAMES[3:]]).all(1)
    other_bits=sum(-np.log2(masks[k][i,v[k+"_mask"]]) for k in NAMES)
    for k in NAMES[3:]:
        other_bits-=((v[k+"_mask"]==2)*np.log2(v[k+"_conditional_word"][i,v[k+"_payload"]]))
    basep=np.prod([p[i,true[:,k]] for k,p in enumerate(pay)],axis=0)
    facs={"independent":np.ones((3,3,3)),"joint":law(np.column_stack([b,e,p])[mask]),
          "delayed":law(np.column_stack([b,e,lag])[mask])}
    summary={};losses={};pp={}
    macro=(v["M2_mask"]==2)|(v["CPI_mask"]==2)
    for name,f in facs.items():
        norm,decoded=joint(pay,f);target_f=f[tuple((true%3).T)]
        l=-np.log2(basep*target_f/norm)
        success=(decoded==true).all(1)
        w=all_masks&other&success
        summary[name]=dict(market_exact=int(success.sum()),whole=int(w.sum()),whole_macro=int((w&macro).sum()),
            bits_joint=float(l.mean()),equal_block_bits=float((l+other_bits).mean()/5))
        losses[name]=l;pp[name]=decoded
    base=json.loads(Path("experiments-local/dualagenda844/first/metrics.json").read_text())
    assert summary["independent"]["whole"]==base["arms"]["both"]["exact"]
    assert abs(summary["independent"]["equal_block_bits"]-base["arms"]["both"]["equal_block_bits"])<1e-14
    _,u=np.unique(tr.month(targets),return_inverse=True)
    count=np.bincount(u);draws=np.random.default_rng(20261209).integers(len(count),size=(2000,len(count)))
    contrasts={}
    for k in ("independent","delayed"):
        diff=losses["joint"]-losses[k]
        aa=np.bincount(u,diff);samples=aa[draws].sum(1)/count[draws].sum(1)
        contrasts[k]=dict(delta=float(diff.mean()),ci95=np.quantile(samples,[.025,.975]).tolist())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,ethbtc_pins=epins,paxg_pins=gpins,training=int(mask.sum()),n=len(targets),
      scores=summary,paired=contrasts,direction_read=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=targets,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
