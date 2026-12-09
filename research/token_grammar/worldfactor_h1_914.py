"""Factorized next-sign decoder with context-specific shrinkage."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.token_grammar.worldstate_h1_904 import rows
PROTOCOL="4a18c5a71d0efdf8e073547d05cf506e643e4502"


from research.token_grammar.worldsuffix_h1_911 import key,conditional,check


def blend(base,pairs,weights):
    a=np.log(base)
    for p,w in zip(pairs,weights):
        a+=w[:,None]*(np.log(p)-np.log(base))
    a-=a.max(1,keepdims=True)
    a=np.exp(a)
    return a/a.sum(1,keepdims=True)


def check_extra():
    p=np.array([[.2,.7,.1],[.5,.4,.1]])
    z=blend(p,[p,p],[np.full(2,.5),np.full(2,.5)])
    np.testing.assert_allclose(z,p,atol=1e-14)
    i=np.indices((3,3,3,3)).reshape(4,-1).T
    assert len(np.unique(key(i)))==81


def bounds(t,loss):
    _,g=np.unique(tr.month(t),return_inverse=True)
    b=np.bincount(g)
    draws=np.random.default_rng(20261207).integers(len(b),size=(2000,len(b)))
    diff={}
    for k,v in loss.items():
        if k=="factor_support":continue
        d=loss["factor_support"]-v
        m=np.bincount(g,d)
        s=m[draws].sum(1)/b[draws].sum(1)
        diff[k]=dict(delta_bits=float(d.mean()),ci95=np.quantile(s,[.025,.975]).tolist())
    return diff


def run(out):
    check();check_extra();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    start=int(np.datetime64("2020-01-01","s").astype(int));split=int(np.datetime64("2021-01-01","s").astype(int))
    t=np.arange(start,tr.END,tr.H1);grid=t[:,None]-3*tr.H1+np.arange(-3,2)*tr.H1
    assert grid.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        info,v=load_month(Path("ethphase_sources"),m,False)
        assert info["sha256"]==epins[m] and not (v.keys()&eb.keys())
        eb.update(v)
    gb,gpins,invalid,zeros,_=gold.load(Path("gold803/source"))
    def build(ts,pr,d=0):
        v,ok,_=gold.on_grid(grid-d,ts,pr,0)
        return (np.sign(np.round(np.diff(v,axis=1),12)).astype(int)+1),ok.all(1)
    b,bok=build(ht[bv],hx[bv,3]);e,eok=build(*rows(eb));g,gok=build(*rows(gb))
    e1,xok=build(*rows(eb),tr.DAY);g1,yok=build(*rows(gb),tr.DAY)
    valid=bok&eok&gok&xok&yok
    train=valid&(t+tr.H1<split-20*tr.H1);ev=valid&(t>=split)
    assert train.sum()>=720 and ev.any()
    true=[b,e,g];m={}
    b1,b1ok=build(ht[bv],hx[bv,3],tr.DAY)
    assert b1ok[valid].all()
    prev=[b1,e1,g1]
    recent=json.loads(Path("experiments-local/worldsuffix911/first.json").read_text())
    assert (int(train.sum()),int(ev.sum()))==(recent["n_train"],recent["n_eval"])
    all_key=key(np.column_stack([x[:,:3] for x in true]))
    for i,name in enumerate(("BTCUSD","ETHBTC","PAXGUSDT")):
        x=true[i];y=x[:,3]
        p0=np.bincount(y[train],minlength=3)+1
        marginal=np.broadcast_to(p0/p0.sum(),(len(y),3))
        p1,_=conditional(x[:,2],y,train,marginal)
        own,_=conditional(key(x[:,:3]),y,train,p1)
        full,n=conditional(all_key,y,train,own)
        j0,j1=[j for j in range(len(true)) if j!=i]
        fs=[];old=[];nr=[];no=[];counts={}
        for j in (j0,j1):
            k=key(np.c_[x[:,:3],true[j][:,2]])
            lag=key(np.c_[x[:,:3],prev[j][:,2]])
            p,a=conditional(k,y,train,own)
            r,b=conditional(lag,y,train,own)
            fs.append(p);nr.append(a);old.append(r);no.append(b)
            counts[str(j)]=dict(contexts=int(len(np.unique(k[train]))),
                median_count=float(np.median(a[ev])),seen=float((a[ev]>0).mean()))
        weight=lambda n:[.5*v/(24+v) for v in n]
        pp=dict(own_suffix=own,world_suffix=full,factor_left=fs[0],factor_right=fs[1],
                factor_fixed=blend(own,fs,[np.full(len(y),.5)]*2),
                factor_support=blend(own,fs,weight(nr)),
                delayed_support=blend(own,old,weight(no)))
        loss={k:-np.log2(r[ev][np.arange(ev.sum()),y[ev]]) for k,r in pp.items()}
        s0={k:dict(bits=float(v.mean()),top1=float((pp[k][ev].argmax(1)==y[ev]).mean())) for k,v in loss.items()}
        for k in ("own_suffix","world_suffix"):
            assert abs(s0[k]["bits"]-recent["scores"][name]["metrics"][k]["bits"])<=1e-12
        m[name]=dict(metrics=s0,pair_contexts=counts,full_contexts=int(len(np.unique(all_key[train]))),
                     full_seen=float((n[ev]>0).mean()),paired=bounds(t[ev],loss))
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,ethbtc_pins=epins,paxg_pins=gpins,invalid_paxg=invalid,paxg_zero_volume=zeros,
      n_train=int(train.sum()),n_eval=int(ev.sum()),scores=m,direction_labels_read=False)
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
