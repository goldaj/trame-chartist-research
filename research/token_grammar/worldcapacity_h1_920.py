"""H1-920: fixed-token neural capacity and duration matrix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="627128e3efcb8a72af2efeb88c8fba43a3f1d780"
SEEDS=(17,29,41)
WIDTH=(8,48)
STEPS=(20,160)

def neural(x,y,train,ev,width,seed,steps=STEPS):
    a=x[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd;v=(x[ev]-mu)/sd
    target=y[train]-y[train].mean()
    rng=np.random.default_rng(seed)
    par=[rng.normal(size=(u.shape[1],width))/np.sqrt(u.shape[1]),np.zeros(width),
         rng.normal(size=width)/np.sqrt(width),np.zeros(1)]
    mom=[np.zeros_like(w) for w in par];var=[w.copy() for w in mom]
    result={}
    def evaluate(x):
        w,b,z,c=par
        return np.tanh(x@w+b)@z+c
    def objective(raw):
        return float(.5*np.mean((raw-target)**2)+.05*((par[0]**2).sum()+(par[2]**2).sum()))
    train_start=objective(evaluate(u))
    for j in range(1,max(steps)+1):
        w,b,z,c=par
        h=np.tanh(u@w+b)
        err=(h@z+c-target)/len(u)
        gh=(err[:,None]*z[None,:])*(1-h*h)
        grad=(u.T@gh+.1*w,gh.sum(0),h.T@err+.1*z,np.array([err.sum()]))
        for i,g in enumerate(grad):
            mom[i]=.9*mom[i]+.1*g;var[i]=.999*var[i]+.001*g*g
            par[i]-=.01*(mom[i]/(1-.9**j))/(np.sqrt(var[i]/(1-.999**j))+1e-8)
        if j in steps:
            raw=evaluate(u)
            result[j]=(evaluate(v)-raw.mean(),objective(raw),train_start)
    return result

def verify():
    x=np.array([[-1,-1],[-1,1],[1,-1],[1,1]]*2,float);y=x[:,0]!=x[:,1]
    trn=np.arange(8)<4;ev=~trn
    a=neural(x,y,trn,ev,8,17,(20,40))
    yy=y.copy();yy[ev]=~yy[ev]
    b=neural(x,yy,trn,ev,8,17,(20,40))
    for j in a:
        np.testing.assert_array_equal(a[j][0],b[j][0])
        assert a[j][1]<a[j][2]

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
    context=np.c_[mk,ma,ca]
    past=np.c_[mk,ma,ca,xlag,clag]
    pred={"base":q[ev],"ridge":np.clip(q[ev]+.5*fit(live,y,train,np.flatnonzero(ev)),0,1)}
    old=json.loads(Path("experiments-local/worldmacro916/first/metrics.json").read_text())
    assert old["support"]==counts
    exact=summary(t[ev],y[ev],p[ev],dict(base=pred["base"],cross=pred["ridge"]))
    assert exact["scores"]["cross"]=={k:v for k,v in old["matched"]["scores"]["cross"].items() if k!="log_loss_bits"}
    eval_index=np.flatnonzero(ev);track={}
    for name,f in (("live",live),("ages",context),("lag",past)):
        widths=WIDTH if name=="live" else (48,)
        steps=STEPS if name=="live" else (160,)
        for w in widths:
            runs=[neural(f,y,train,eval_index,w,seed,steps) for seed in SEEDS]
            for j in steps:
                pack=np.stack([np.clip(q[ev]+.5*r[j][0],0,1) for r in runs])
                k="cross" if (name,w,j)==("live",48,160) else f"{name}_{w}_{j}"
                pred[k]=pack.mean(0)
                track[k]=dict(
                    train_objectives=[z[j][1] for z in runs],train_objectives_initial=[z[j][2] for z in runs],
                    accuracy_by_seed=[float(tr.ba(tr.confusion(y[ev],v,p[ev]).sum(0))) for v in pack])
    d=summary(t[ev],y[ev],p[ev],pred)
    for k,v in pred.items():
        w=np.clip(v,1e-6,1-1e-6)
        d["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
    result.update(matched=d,training=track,seeds=SEEDS,epochs=STEPS,widths=WIDTH)
    np.savez_compressed(out/"private.npz",t=t[ev],y=y[ev],prior=p[ev],**pred)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
