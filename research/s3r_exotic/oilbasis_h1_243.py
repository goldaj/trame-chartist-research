"""OILBASIS: H1 overlay on symmetric relative Brent–WTI spread."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="d24aec7b6a6d67ba79dea3b5c5984a0cce660121"
CONTROLS=("additive","brent_only","wti_only")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<720 or not b.any():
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
from research.s3r_exotic.wtidelta_h1_216 import source as wti_source, PIN as WTI_PIN
BRENT_PIN="c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de"


def sym(a,b):
    d=np.abs(a)+np.abs(b)
    return np.round(np.divide(a-b,d,out=np.zeros_like(a),where=d>0.),12)


def arms(o,m,t,b,w):
    j=np.searchsorted(t+10*DAY,o,side="right")-1
    k=np.maximum(j,5)[:,None]-np.arange(6)
    ok=(j>=5)&(o-(t[k[:,0]]+10*DAY)<=5*DAY)
    bp,wp=b[k],w[k]
    def glyph(v):
        e=v[:,0]
        return np.c_[e,e-v[:,1],e-np.median(v[:,1:],axis=1),e*m]
    out={"oilbasis":glyph(sym(bp,wp)),
         "brent_only":glyph(sym(bp,bp[:,-1:])),
         "wti_only":glyph(sym(wp,wp[:,-1:]))}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    np.testing.assert_array_equal(sym(np.array([1.,0.]),np.array([-2.,0.])),[1.,0.])
    t=np.arange(80)*DAY
    a=1.+np.arange(80)*.2
    b=2.+np.arange(80)*.4
    o=np.array([45*DAY-1,45*DAY])
    f,ok=arms(o,np.ones(2),t,a,b)
    assert ok.all() and f["brent_only"][0,0]!=f["brent_only"][1,0]
    a[36:]*=30.; b[36:]*=20.
    z,v=arms(o,np.ones(2),t,a*100,b*100)
    assert v.all()
    for k in f:
        np.testing.assert_array_equal(f[k],z[k])
    assert not arms(o[:1]+10*DAY,np.ones(1),t[:35],a[:35],b[:35])[1].any()


def source(root):
    raw=(root/"brent_sources/DCOILBRENTEU-20150101-20211224.csv").read_bytes()
    assert len(raw)==30781 and sha256(raw).hexdigest()==BRENT_PIN
    data=csv.DictReader(raw.decode("ascii").splitlines())
    assert data.fieldnames==["observation_date","DCOILBRENTEU"]
    pairs=[]
    for row in data:
        day=row["observation_date"]
        assert "2015-01-01"<=day<="2021-12-24"
        q=row["DCOILBRENTEU"]
        if q not in ("","."):
            v=float(q)
            assert np.isfinite(v)
            pairs.append((int(np.datetime64(day,"s").astype(int)),v))
    tb=np.array([t for t,v in pairs],dtype=np.int64)
    b=np.array([v for t,v in pairs])
    assert (np.diff(tb)>0).all()
    tw,w=wti_source(root/"wti_sources")
    ts,i,j=np.intersect1d(tb,tw,assume_unique=True,return_indices=True)
    return ts,b[i],w[j],{"DCOILBRENTEU":BRENT_PIN,"DCOILWTICO":WTI_PIN}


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
    out["paired_month"]={k:dict(delta=score["oilbasis"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["oilbasis"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["oilbasis"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    dates,short,long,pins=source(root)
    inp,eligible=arms(when-H1,10*np.round(base-p_all,12),dates,short,long)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=720:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each monthly score is descriptive; only the pooled comparison bootstraps.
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
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=720 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["oilbasis"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["oilbasis"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(changes[y].mean()+changes[~y].mean()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,external_sha256=pins,matched_sessions=len(dates),folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.out,cli.root)
