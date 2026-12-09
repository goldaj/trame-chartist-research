"""D1-836: execute the frozen April macro test after vintage restoration."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrosync_d1_824 import time

PROTOCOL="c962d32cff094ad1fdc53fac987cb77be8d8a0c2"

from research.token_grammar.macrolead_d1_831 import check,clause
from research.token_grammar.macrorestore_d1_836 import extended_inputs,NEW_PIN

def tree(X,y,train,ev,w,depth):
    x=X[train];z=X[ev]
    yy=y[train]-np.average(y[train],weights=w)
    rules=[(j,q) for j in range(x.shape[1]) for q in np.unique(np.quantile(x[:,j],[.2,.4,.6,.8]))]
    l=np.zeros(len(x),int);h=np.zeros(len(z),int)
    used=[]
    def sums(idx,n):
        return np.bincount(idx,weights=w,minlength=n),np.bincount(idx,weights=w*yy,minlength=n)
    for k in range(depth):
        node=2**(k+1)
        n0,s0=sums(l,node//2)
        old=np.sum(s0*s0/n0)
        best=None
        for j,q in rules:
            v=2*l+(x[:,j]>q);n=np.bincount(v,minlength=node)
            if (n<12).any():continue
            cnt,s=sums(v,node)
            merit=np.sum(s*s/cnt)
            entry=(float(merit),j,float(q))
            if best is None or entry[0]>best[0]+1e-14:best=entry
        if best is None or best[0]<=old+1e-14:break
        _,j,q=best
        l=2*l+(x[:,j]>q);h=2*h+(z[:,j]>q)
        used.append((j,q))
    cnt,s=sums(l,2**len(used))
    return (s/(cnt+24))[h],used,l

def verify():
    x=np.arange(80.)[:,None];y=x[:,0]>25
    a=np.arange(80)<50;b=~a
    w=np.ones(50);v,r,_=tree(x,y,a,b,w,2)
    yy=y.copy();yy[b]=~yy[b]
    x[b]+=10
    z,q,_=tree(x,yy,a,b,w,2)
    assert r==q and r and (v>0).all()
    np.testing.assert_array_equal(v,z)

def run(out):
    check();verify();root=Path(".");f=root/"input"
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
    plain=np.c_[mk,clock];lag=np.c_[plain,xlag,clag]
    groups,gi=np.unique(np.c_[mi,ci][train],axis=0,return_inverse=True)
    wt=1/np.bincount(gi)[gi];wt*=len(wt)/wt.sum()
    np.testing.assert_allclose(np.bincount(gi,weights=wt),len(wt)/len(groups))
    unit=np.ones(train.sum())
    q0=q[ev]
    pred={"base":q0,"ridge":np.clip(q0+.5*fit(data,y,train,np.flatnonzero(ev)),0,1)}
    old=np.load("experiments-local/macrorestore836/first/primary_two_private.npz")
    np.testing.assert_array_equal(old["base"],q0)
    np.testing.assert_array_equal(old["cross"],pred["ridge"])
    models={}
    choices=(("pair_1",data,wt,1),("cross",data,wt,2),("pair_3",data,wt,3),
       ("uniform_2",data,unit,2),("calendar",plain,wt,2),("lag",lag,wt,2))
    for k,raw,weight,depth in choices:
        v,s,l=tree(raw,y,train,ev,weight,depth)
        pred[k]=np.clip(q0+.5*v,0,1)
        models[k]=dict(splits=s,leaves=[dict(days=int(np.sum(l==a)),pairs=len(np.unique(gi[l==a])),
                     m2=len(np.unique(mi[train][l==a])),cpi=len(np.unique(ci[train][l==a])))
                     for a in range(2**len(s))])
    s=summary(t[ev],y[ev],p[ev],pred)
    for k,v in pred.items():
        w=np.clip(v,1e-6,1-1e-6)
        s["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      gap_audit_sha256=NEW_PIN,cpi_sha256=CPI_PIN,h1_sha256=tr.SOURCE,reference_sha256=ref,
      ethbtc_pins=epins,support=counts,models=models,matched=s)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],**pred)
if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
