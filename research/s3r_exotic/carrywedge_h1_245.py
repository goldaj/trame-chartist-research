"""CARRYWEDGE: relative settled BTC and ETH futures funding."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="f5a2fd145e22a1808b1012696dd88445245d1667"
CONTROLS=("additive","btc_only","eth_only")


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


from research.s3r_exotic.ethfunding_source import ARCHIVE,MONTHS,month_source as eth_month
from research.s3r_d1.funding import month_source as btc_month
from research.s3r_exotic.perpdistance_h1_230 import exact
PIN="1bcd003ddb99a3dcde0405f45b30a201d26b0e12f2e231ad41c514995130701b"
PIN_COMMIT="fda70751c07c700965b30fcde2a7f4bb8eb27424"
BTC_PIN="6390ebcad309eecb77070535f849f9de170fe78386659844e0b661055186d2a1"
STEP=8*H1


def arms(origins,btc,eth):
    end=(origins-2*H1)//STEP*STEP
    age=1.-(origins-end-2*H1)/STEP
    want=end[:,None]-np.arange(7)*STEP
    b,e=[exact(j,want) for j in (btc,eth)]
    ok=(np.isfinite(b)&np.isfinite(e)).all(1)
    def glyph(v):
        v=np.round(v,12)
        x=np.clip(10000*v[:,0],-4.,4.)
        return np.c_[x,np.clip(10000*(v[:,0]-np.median(v[:,1:],axis=1)),-4.,4.),
                     np.sign(v).mean(1),x*age]
    out={"carrywedge":glyph(e-b),"btc_only":glyph(b),"eth_only":glyph(e)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    t=np.arange(100)*STEP
    p=np.sin(np.arange(100))*.001
    o=np.array([t[70]+2*H1])
    q=dict(zip(t,p)); r=q.copy()
    f,ok=arms(o,q,r)
    assert ok.all()
    np.testing.assert_array_equal(f["carrywedge"],0.)
    r[t[70]]+=.001
    g,ok=arms(o,q,r)
    assert g["carrywedge"][0,0]>0
    np.testing.assert_array_equal(arms(o-H1,q,r)[0]["carrywedge"],0.)
    r[t[71]]+=.001
    np.testing.assert_array_equal(arms(o,q,r)[0]["carrywedge"],g["carrywedge"])
    del r[t[70]]
    assert not arms(o,q,r)[1].any()
    assert arms(o-H1,q,r)[1].all()


def source(root):
    path=root/"ethfunding-pins-2020-2021.json"
    assert sha256(path.read_bytes()).hexdigest()==PIN
    doc=json.loads(path.read_text())
    path=root/"daily80/metrics.json"
    assert sha256(path.read_bytes()).hexdigest()==BTC_PIN
    bp=json.loads(path.read_text())["sources"]["months"]
    btc={}; eth={}
    for mo in MONTHS:
        ie,e=eth_month(root/"ethfunding_sources",mo,False)
        ib,b=btc_month(root/"funding_sources",mo,False)
        assert ie==doc["months"][mo] and ib==bp[mo]
        assert not btc.keys()&b.keys() and not eth.keys()&e.keys()
        btc.update(b);eth.update(e)
    assert len(eth)==doc["n"] and doc["base_url"]==ARCHIVE
    return btc,eth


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
    out["paired_month"]={k:dict(delta=score["carrywedge"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["carrywedge"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["carrywedge"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    btc,eth=source(root)
    inp,eligible=arms(when-H1,btc,eth)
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
    wins={k:sum(f["scores"]["carrywedge"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["carrywedge"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(changes[y].mean()+changes[~y].mean()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,external_manifest_sha256=PIN,external_manifest_commit=PIN_COMMIT,btc_manifest_sha256=BTC_PIN,source_url=ARCHIVE,n_eth=len(eth),n_btc=len(btc),n_common=len(eth.keys()&btc.keys()),folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
