"""H1-934: matched training amplitude for frozen nonlinear bases."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="b0c9d9a72d251ff6b80d6a357ad18c55019d0b6b"
WIDTH=(16,64,192);SEEDS=(17,29,41)

def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x)**2)))

def feature(X,train,width,seed):
    a=X[train];s=np.maximum(1.,a.std(0));u=(X-a.mean(0))/s
    rng=np.random.default_rng(seed)
    W=rng.normal(size=(u.shape[1],width))/np.sqrt(u.shape[1])
    v=.25*rng.normal(size=width)
    return np.c_[X,np.tanh(u@W+v)]

def verify():
    x=np.arange(80.).reshape(40,2)/9;y=np.arange(40)%2==0
    trn=np.arange(40)<30;e=np.arange(30,40)
    v=feature(x,trn,16,17);a=fit(v,y,trn,e)
    yy=y.copy();yy[~trn]=~yy[~trn]
    np.testing.assert_array_equal(a,fit(v,yy,trn,e))
    changed=x.copy();changed[e]*=7
    z=feature(changed,trn,16,17)
    np.testing.assert_array_equal(v[trn],z[trn])

def run(out):
    verify()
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
    assert eligible
    sg,cs=np.sign(x[:,1]),np.sign(c[:,1])
    live=np.c_[mk,ma,ca,x,c,sg*cs,sg*rel[:,0],cs*rel[:,0]]
    clocks=np.c_[mk,ma,ca]
    past=np.c_[mk,ma,ca,xlag,clag]
    it=np.flatnonzero(train);ie=np.flatnonzero(ev);indices=np.r_[it,ie]
    small_train=np.arange(len(indices))<len(it)
    qi=q[ev]
    r=fit(live,y,train,indices);goal=rms(r[:len(it)])
    d={"base":qi,"ridge":np.clip(qi+.5*r[len(it):],0,1)}
    old=json.loads(Path("experiments-local/worldmacro916/first/metrics.json").read_text())
    assert old["support"]==counts
    exact=summary(t[ev],y[ev],p[ev],dict(base=d["base"],cross=d["ridge"]))
    assert all(v==old["matched"]["scores"]["cross"][k] for k,v in exact["scores"]["cross"].items())
    track={}
    for name,f in (("live",live),("ages",clocks),("lag",past)):
        for w in WIDTH if name=="live" else (192,):
            ff=f[indices];ys=y[indices]
            residual=np.stack([fit(feature(ff,small_train,w,seed),ys,small_train,np.arange(len(ff))) for seed in SEEDS])
            z=residual.mean(0);scale=goal/rms(z[:len(it)])
            assert abs(rms(scale*z[:len(it)])-goal)<1e-14
            key="cross" if (name,w)==("live",192) else f"{name}_{w}"
            v=z[len(it):]
            d[key]=np.clip(qi+.5*scale*v,0,1)
            if key=="cross":d["unscaled"]=np.clip(qi+.5*v,0,1)
            track[key]=dict(train_unscaled_rms=rms(z[:len(it)]),scale=scale,
                eval_scaled_rms=rms(scale*v),eval_rms_by_seed=[rms(scale*r[len(it):]) for r in residual])
    matched=summary(t[ev],y[ev],p[ev],d)
    for k,v in d.items():
        w=np.clip(v,1e-6,1-1e-6)
        matched["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
    result.update(matched=matched,linear_train_rms=goal,linear_eval_rms=rms(r[len(it):]),models=track,seeds=SEEDS,widths=WIDTH)
    np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],**d)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
