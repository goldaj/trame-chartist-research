"""Additional-month gold-as-separate-feature study with original clock."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.minutelength_h1_814 import gather,fit
import csv
from research.token_grammar.xausyncext_h1_844 import SUMS as OLD,SOURCE
from research.token_grammar.xaubrokerclock_h1_830 import audit
PROTOCOL="d0e16cecaf58ee2903e3ccfb5958ad48ff76d698"
NEW={'2016_03': '9928c1fac4b85af3acb1dddc2b83e31758a1b2eb2f1c07b010989db9f0305189', '2017_02': 'b653fef03cac5032598deffbc590afe33bb0dd882736b75ffbdd5aad46e5b190', '2018_03': '83870d4065f0ca26a4afdec029603b93098c3ad1f1567bdd298fa0f0cdb00b9c', '2019_10': '5796528586f06335d03ab940bc5d2314b35b76751919e3a0c17266f4294b2565', '2021_06': '120591390b227a1a12c09ef77d8c1cdf25149f15139326c6440f6ac136fc825b'}
TRAIN=['2013_04', '2014_10', '2015_09', '2016_03']
MONITOR=['2017_02', '2018_03', '2019_10', '2021_06']
ORIG_TRAIN=['2013_01', '2014_06', '2015_03', '2016_10']
SUMS=({k:OLD[k] for k in ORIG_TRAIN}|NEW)

def source(folder,sums):
    g={}
    for month,sha in sums.items():
        p=folder/f"{month}.csv"
        assert sha256(p.read_bytes()).hexdigest()==sha
        with p.open(newline="") as s:
            r=csv.reader(s);assert next(r)==["timestamp","open","high","low","close"]
            holder={}
            for t,o,h,l,c in r:
                h0,minute=divmod(int(t)//1000,3600)
                assert minute%60==0
                holder.setdefault(h0,[]).append((minute//60,float(h)>float(l),float(c)))
            for h0,rows in holder.items():
                if [j for j,*_ in rows]==list(range(60)) and any(v for _,v,_ in rows[-5:]):
                    g[(h0+1)*3600]=np.log(rows[-1][2])
    return g


def metrics(t,y,p,pp):
    wk=(t//86400+3)//7;groups=np.unique(wk)
    draw=np.random.default_rng(20261209).integers(len(groups),size=(2000,len(groups)))
    rates={};boots={}
    for k,v in pp.items():
        cf=tr.confusion(y,v,p); tab=np.array([cf[wk==m].sum(0) for m in groups])
        rates[k]=dict(ba=float(tr.ba(cf.sum(0))),brier=float(np.mean((v-y)**2)),
                      changed=int(((v>p)!=(pp["base"]>p)).sum()))
        boots[k]=tr.ba(tab[draw].sum(1))
    pairs={}
    for name in ("separate_short","separate_long","gold_long"):
        for ref in ("btc_short","btc_long","cal_long","base"):
            a=boots[name]-boots[ref]
            pairs[name+"-"+ref]=dict(delta=rates[name]["ba"]-rates[ref]["ba"],
                                    ci95=np.nanquantile(a,[.025,.975]).tolist())
    return dict(n=len(t),weeks=len(groups),scores=rates,paired_descriptive=pairs)




def run(out):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    px=np.log(hx[:,3]); past,oo=gather(ht,px,ts,tr.DAY,1);lab=past[:,-1]>past[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(lab[ii],y)
    e=ts-tr.DAY-7*tr.H1; b,bo=gather(ht,px,e,tr.DAY,1);btc=b[:,1]-b[:,0]
    folder=root/"exotic830"
    new_bytes=sum((folder/f"{k}.csv").stat().st_size for k in NEW)
    assert new_bytes<20*1024**2
    source_audit={k:audit(folder/f"{k}.csv",k) for k in NEW}
    gold=source(folder,SUMS)
    old_gold=source(folder,{k:OLD[k] for k in ORIG_TRAIN})
    z=np.array([[gold.get(int(k-j*tr.DAY),np.nan) for j in (2,1,0)] for k in e])
    eligible=np.isfinite(z).all(1)&bo&oo
    oldz=np.array([[old_gold.get(int(k-j*tr.DAY),np.nan) for j in (2,1,0)] for k in e])
    short=(ts<stamp("2017-01-01")-20*tr.DAY)&np.isfinite(oldz).all(1)&bo&oo
    assert short.sum()==48
    long=(ts<stamp("2017-01-01")-20*tr.DAY)&eligible
    goldmonth=tr.month(e).astype(str)
    c=eligible[ii]&np.isin(goldmonth[ii],[m.replace("_","-") for m in MONITOR]);sel=ii[c]
    weeks=len(np.unique((t[c]//86400+3)//7))
    coverage=dict(short=int(short.sum()),long=int(long.sum()),monitor=int(c.sum()),weeks=weeks)
    if c.sum()<40 or weeks<10:
        out.mkdir(parents=True,exist_ok=True)
        (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,fit=False,source=SOURCE,coverage=coverage,new_sha=NEW,requested_train=TRAIN,requested_monitor=MONITOR,new_bytes=new_bytes,source_audit=source_audit),sort_keys=True,indent=2)+"\n")
        return
    assert e[long].max()<e[sel].min()
    clip=lambda a:np.c_[np.nan_to_num(np.tanh(a/.03)),np.nan_to_num(np.sign(np.round(a,12)))]
    old=z[:,1]-z[:,0]; new=z[:,2]-z[:,1]
    projected=(b[:,1]-z[:,2])-(b[:,0]-z[:,1])
    np.testing.assert_allclose(projected[eligible],(btc-new)[eligible],atol=1e-12,rtol=0)
    weekday=(e//tr.DAY+3)%7
    mat=dict(gold=clip(btc-new),btc=clip(btc),lagged=clip(btc-old),
             separate=np.c_[clip(btc),clip(new)],cal=np.c_[np.sin(weekday*2*np.pi/7),np.cos(weekday*2*np.pi/7)])
    pp={"base":q.copy()}
    for label,train in (("short",short),("long",long)):
        for name,x in mat.items():
            k=name+"_"+label
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(x,lab,train,sel),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      input_xau_sha=SUMS,source=SOURCE,fit=True,coverage=coverage,new_sha=NEW,requested_train=TRAIN,requested_monitor=MONITOR,new_bytes=new_bytes,source_audit=source_audit,input_btc_sha=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(long.sum()),
      matched=metrics(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}))
    result["pooled"]={k:dict(ba=float(tr.ba(tr.confusion(y,v,p).sum(0))),brier=float(np.mean((v-y)**2))) for k,v in pp.items()}
    mo=tr.month(t)
    result["monthly"]={}
    for m in np.unique(mo[c]):
        k=c&(mo==m)
        two_classes=y[k].any() and not y[k].all()
        result["monthly"][str(m)]=dict(n=int(k.sum()),ba={a:float(tr.ba(tr.confusion(y[k],v[k],p[k]).sum(0))) if two_classes else None for a,v in pp.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=c,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
