"""Decode the next sign of three world-token blocks without direction labels."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.token_grammar.worldstate_h1_904 import rows
PROTOCOL="d3e87258710c15f57fce02610fe989f749bdb0c7"


def key(x):
    return x@(3**np.arange(x.shape[1]))


def conditional(k,y,tr_,base):
    n=int(k.max())+1
    counts=np.zeros((n,3),int)
    np.add.at(counts,(k[tr_],y[tr_]),1)
    used=counts[k];ns=used.sum(1)
    q=(used+12*base)/(ns[:,None]+12)
    absent=ns==0
    q[absent]=base[absent]
    return q,ns


def decode(x,y,train,ev,kinds):
    base=np.bincount(y[train],minlength=3)+1
    marginal=np.broadcast_to(base/base.sum(),(len(x),3))
    pred={"marginal":marginal};cover={"marginal":1.0};support={}
    for name,k,prior in kinds:
        z,n=conditional(k,y,train,pred[prior])
        pred[name]=z;cover[name]=float((n[ev]>0).mean());support[name]=int(len(np.unique(k[train])))
    losses={}
    res={}
    for kn,p in pred.items():
        ll=-np.log2(p[ev][np.arange(ev.sum()),y[ev]])
        losses[kn]=ll
        res[kn]=dict(bits=float(ll.mean()),top1=float((p[ev].argmax(1)==y[ev]).mean()),
                     context_known=cover[kn],train_contexts=support.get(kn,1))
    return res,losses


def check():
    k=np.array([0,2,1])
    y=np.array([1,1,1]);a=np.array([True,False,False])
    p=np.array([[.2,.7,.1]]*3)
    q,n=conditional(k,y,a,p)
    assert n.tolist()==[1,0,0]
    np.testing.assert_array_equal(q[~a],p[~a])
    assert q[0,1]>.7
    assert key(np.array([[0,1,2],[2,1,0]])).tolist()==[21,5]


def bounds(t,loss):
    _,g=np.unique(tr.month(t),return_inverse=True)
    b=np.bincount(g)
    draws=np.random.default_rng(20261207).integers(len(b),size=(2000,len(b)))
    diff={}
    for k,v in loss.items():
        if k=="world_suffix":continue
        d=loss["world_suffix"]-v
        m=np.bincount(g,d)
        s=m[draws].sum(1)/b[draws].sum(1)
        diff[k]=dict(delta_bits=float(d.mean()),ci95=np.quantile(s,[.025,.975]).tolist())
    return diff


def run(out):
    check();root=Path(".");f=root/"input"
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
    world=np.column_stack([x[:,:3] for x in true]);current=np.column_stack([x[:,2] for x in true])
    for i,name in enumerate(("BTCUSD","ETHBTC","PAXGUSDT")):
        x=true[i]
        delayed=np.column_stack([z[:,:3] for z in (b,e if i==1 else e1,g if i==2 else g1)])
        if i!=0:
            # For these descriptive rows all non-target inputs get the same delay treatment.
            b1,b1ok=build(ht[bv],hx[bv,3],tr.DAY)
            assert b1ok[valid].all()
            delayed[:,:3]=b1[:,:3]
        kinds=[("own_last",x[:,2],"marginal"),("own_suffix",key(x[:,:3]),"own_last"),
               ("world_last",key(current),"own_last"),
               ("world_suffix",key(world),"own_suffix"),("delayed_suffix",key(delayed),"own_suffix")]
        metrics,l=decode(x,x[:,3],train,ev,kinds)
        m[name]=dict(metrics=metrics,paired=bounds(t[ev],l))
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,ethbtc_pins=epins,paxg_pins=gpins,invalid_paxg=invalid,paxg_zero_volume=zeros,
      n_train=int(train.sum()),n_eval=int(ev.sum()),scores=m,direction_labels_read=False)
    out.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
