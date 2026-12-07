"""FIATWEATHER: USD index and inverted euro-rate agreement."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="188d682d000b2bf5c337aef6d6216fba5dc40d59"
CONTROLS=("additive","addonly","delayed")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<90 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():
    t=np.arange(102)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=101
    p=overlay(x,q,t<95,t>=95,use,y)
    assert p[-1]==q[-1]
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(x,q,t<95,t>=95,use,y))
    np.testing.assert_array_equal(q[95:],overlay(x,q,t<10,t>=95,use,y))


import csv
from research.s3r_d1.fxbridge_d1_173 import FX_PIN
from research.s3r_exotic.dollarpulse_h1_211 import source as usd,PIN as USD_PIN


def glyph(x,y):
    return np.c_[x,y,x*y,np.abs(x+y)-np.abs(x-y)]


def arms(o,t,b,e):
    j=np.searchsorted(t+10*DAY,o,side="right")-1
    k=np.maximum(j,10)
    ok=(j>=10)&(o-(t[k]+10*DAY)<=5*DAY)
    f=lambda a,z:np.clip(100*np.round(np.log(a/z),12),-2,2)
    x=f(b[k],b[k-5]); y=f(e[k-5],e[k]); z=f(e[k-10],e[k-5])
    return dict(fiatweather=glyph(x,y),addonly=np.c_[x,y],delayed=glyph(x,z)),ok


def check_arms():
    t=np.arange(80)*DAY
    b=np.exp(np.arange(80)**2*.00001)
    e=np.exp(-np.arange(80)**2*.00002)
    o=np.array([45*DAY-1,45*DAY])
    z,ok=arms(o,t,b,e)
    assert ok.all() and z["fiatweather"][0,0]!=z["fiatweather"][1,0]
    assert not np.array_equal(z["delayed"],z["fiatweather"])
    b[36:]*=30
    e[36:]*=20
    g,matched=arms(o,t,b*11,e*13)
    assert matched.all()
    for k in z:np.testing.assert_array_equal(g[k],z[k])
    assert not arms(o+10*DAY,t[:36],b[:36],e[:36])[1].any()


def source(root):
    raw=(root/"fxb_sources/DEXUSEU-20150101-20211224.csv").read_bytes()
    assert sha256(raw).hexdigest()==FX_PIN
    data=csv.DictReader(raw.decode("ascii").splitlines())
    assert data.fieldnames==["observation_date","DEXUSEU"]
    pairs=[(np.datetime64(r["observation_date"],"s").astype(int),float(r["DEXUSEU"]))
           for r in data if r["DEXUSEU"] not in ("",".")]
    t=np.array([a for a,_ in pairs],dtype=np.int64)
    e=np.array([v for _,v in pairs])
    assert np.all(e>0) and np.all(np.diff(t)>0)
    tb,b=usd(root/"dollar_sources")
    joined,i,j=np.intersect1d(t,tb,assume_unique=True,return_indices=True)
    return joined,b[j],e[i],dict(DTWEXBGS=USD_PIN,DEXUSEU=FX_PIN)


def report(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}; boot={}
    for name,p in pred.items():
        cm=confusion(y,p,prior)
        blocks=np.array([cm[inv==i].sum(0) for i in range(len(months))])
        boot[name]=ba(blocks[draws].sum(1))
        score[name]=dict(ba=float(ba(cm.sum(0))),brier=float(np.mean((p-y)**2)),
                         ci95=np.quantile(boot[name],[.025,.975]).tolist())
    out=dict(n=len(y),scores=score)
    out["paired_month"]={k:dict(delta=score["fiatweather"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["fiatweather"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["fiatweather"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    dates,b,e,pins=source(root)
    inp,eligible=arms(when-DAY,dates,b,e)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=90:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=90 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["fiatweather"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["fiatweather"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,source_pins=pins,common_dates=len(dates),numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
