"""SPINE: registered ablations of temporal scales and RIFT channels"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.rift import join,validate_minute_sources,check as check_rift

PROTOCOL="0a877963d8c404fc63b932f992ecfcd834646806"


def indices():
    by_scale=np.arange(12).reshape(3,4)
    return {
        "w5":by_scale[0],"w10":by_scale[1],"w20":by_scale[2],
        "w5_10":by_scale[:2].ravel(),"w10_20":by_scale[1:].ravel(),
        "move":by_scale[:,:2].ravel(),"shape":by_scale[:,2:].ravel(),
        **{name:by_scale[:,j] for j,name in enumerate(("active_return","contrast","flip","rank"))},
    }


def compress(s):
    return {k:s[:,np.r_[ids,12]] for k,ids in indices().items()}


def check():
    check_rift()
    fixture=np.arange(13)[None,:]
    got={k:v[0].tolist() for k,v in compress(fixture).items()}
    want=dict(w5=[0,1,2,3],w10=[4,5,6,7],w20=[8,9,10,11],
              w5_10=list(range(8)),w10_20=list(range(4,12)),
              move=[0,1,4,5,8,9],shape=[2,3,6,7,10,11],
              active_return=[0,4,8],contrast=[1,5,9],flip=[2,6,10],rank=[3,7,11])
    assert got=={k:ids+[12] for k,ids in want.items()}
    t=np.arange(61)*60; p=100+np.arange(61)/100
    v=compress(join(np.array([0]),p[59:60],t,p,p)[0][2])
    p[-1]*=43
    z=compress(join(np.array([0]),p[59:60],t,p,p)[0][2])
    for key in v:
        np.testing.assert_array_equal(v[key],z[key])


def summary(t,y,prior,pred):
    months,g=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}
    boot={}
    for k,p in pred.items():
        c=confusion(y,p,prior)
        blocks=np.array([c[g==i].sum(axis=0) for i in range(len(months))])
        boot[k]=ba(blocks[draws].sum(axis=1))
        score[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-y)**2)),
                      ci95=np.quantile(boot[k],[.025,.975]).tolist())
    comparisons=[(a,b) for a in indices() for b in ("hour","sorted")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(comparisons))) for a,b in comparisons}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    j,k,has=cohort(ts,price,vol)
    t=ts[j[has]]+2*H1
    x=1e4*np.diff(np.log(price[j[has,None]+np.arange(-20,1)]),axis=1)
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    o=fields(x,4)
    hour=np.c_[o,clock(t-H1)[:,:4]]
    (r,_,s),complete,usable=join(ts[j[has]],price[j[has]],mt,mp,mv)
    inputs={"hour":hour,"sorted":np.c_[hour,s],
            **{name:np.c_[hour,v] for name,v in compress(s).items()}}
    all_preds={k:[] for k in ("constant",*inputs)}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in inputs.items():
            pp[name]=ridge(f[train],f[score],y[train])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    pooled["diagnostic"]={}
    for name in indices():
        lower=pooled["lower_corrected"]
        count=sum(f["scores"][name]["ba"]>f["scores"]["hour"]["ba"] for f in folds.values())
        pooled["diagnostic"][name]=dict(years_positive_vs_hour=int(count),fields=len(indices()[name]),
            passes=bool(lower[name+"_vs_sorted"]>-.002 and lower[name+"_vs_hour"]>0 and count>=4))
    proof=dict(t=t,y=y,prior=pri,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(minute_hashes=minute_hashes,folds=folds,pooled=pooled,protocol=PROTOCOL,source_sha256=SOURCE,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest(),
                  numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    for name,f in list(folds.items())+[("pooled",pooled)]:
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f.get("diagnostic",{}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,default=Path("research/data/reference/bitstamp_source_manifest.json"))
    args=p.parse_args()
    run(args.data,args.out,args.manifest)
