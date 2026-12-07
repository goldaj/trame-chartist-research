"""ZEROATOM: separate flat-close probability from up conditional on movement."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record

from research.s3r_exotic.parallax_h1_207 import encode

PROTOCOL="a8ce73f71e7d8d5ff65e8e2db2784e2ed0f3626d"
from research.s3r_exotic.orbit import ridge

def arms(x,z,up,flat):
    np.testing.assert_array_equal(up&flat,False)
    r=ridge(x,z,flat)
    h=ridge(x[~flat],z,up[~flat])
    return {"zeroatom":(1-r)*h,"zero_prior":(1-flat.mean())*h,"direct":ridge(x,z,up)},r


def check():
    t=np.arange(80)*H1
    p=np.exp(np.cumsum(.01*np.sin(np.arange(80)*.8)))
    orig=t[70:71]
    q,ok=encode(orig,t,p)
    assert ok.all()
    p[71:]*=30.
    k,n=encode(orig,t,p*17)
    assert n.all()
    np.testing.assert_array_equal(q,k)
    x=np.arange(200,dtype=float).reshape(20,10)*.03
    sign=np.arange(20)%3
    a,prob=arms(x[:16],x[16:],sign[:16]==2,sign[:16]==1)
    assert ((prob>=0)&(prob<=1)).all()
    assert a["zeroatom"].shape==(4,)
    sign[16:]=0
    b,q=arms(x[:16],x[16:],sign[:16]==2,sign[:16]==1)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    np.testing.assert_array_equal(prob,q)


def run(folder,root,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder); closed=ts+H1
    f,pin=record(root,54)
    t,y,prior,q=(f[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<END
    x,ok=encode(t-H1,closed,p)
    x=np.c_[x,q-prior,(x==0.).mean(1)]
    wanted=np.c_[t-H1,t]
    ix=np.searchsorted(closed,wanted)
    np.testing.assert_array_equal(closed[ix],wanted)
    vals=p[ix]
    flat=vals[:,1]==vals[:,0]
    np.testing.assert_array_equal(vals[:,1]>vals[:,0],y)
    outputs={"cut":q.copy(),**{k:q.copy() for k in ("zeroatom","zero_prior","direct")}}
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    folds={}
    event={}
    for year in range(2017,2022):
        a=int(np.datetime64(str(year),"s").astype(int))
        train=ok&(t<a-20*H1)
        test=ok&(years==year)
        folds[str(year)]={"train_n":int(train.sum()),"test_n":int(test.sum()) if train.sum()>=720 else 0,
                          "exact_flats":int(flat[test].sum())}
        if train.sum()<720:
            continue
        model,pr=arms(x[train],x[test],y[train],flat[train])
        for name,val in model.items():
            outputs[name][test]=(q[test]+val)/2
        event[str(year)]=dict(n=int(test.sum()),constant_brier=float(np.square(flat[train].mean()-flat[test]).mean()),
                              conditional_brier=float(np.square(pr-flat[test]).mean()))
    assert folds["2017"]["test_n"]==0 and folds["2018"]["test_n"]>0
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    boot={}; pooled={}; annual={}
    for n,v in outputs.items():
        co=confusion(y,v,prior)
        blocks=np.array([co[inv==i].sum(0) for i in range(len(months))])
        boot[n]=ba(blocks[draws].sum(1))
        ch=(v>prior)!=(q>prior)
        pooled[n]=dict(ba=float(ba(co.sum(0))),brier=float(np.mean((v-y)**2)),
            changes=int(ch.sum()),mass=float(.5*(ch[y].mean()+ch[~y].mean())))
        annual[n]=[float(ba(co[years==year].sum(0))) for year in range(2017,2022)]
    paired={}
    for n in ("cut","zero_prior","direct"):
        d=boot["zeroatom"]-boot[n]
        paired[n]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),
              lower=float(np.quantile(d,.05/3)),years_won=int((np.array(annual["zeroatom"])>annual[n]).sum()))
    proof={"t":t,"y":y,"prior":prior,**outputs}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=pin,numpy=np.__version__,
        folds=folds,annual=annual,pooled=pooled,paired=paired,
        flat_event=event,flat_count=int(flat.sum()),
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps({"pooled":pooled,"paired":paired,"folds":folds,"event":event},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.out)
