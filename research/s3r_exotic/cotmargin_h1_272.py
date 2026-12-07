"""COTMARGIN: pre-2022 CFTC publication-clock pilot."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba,read,files
from research.s3r_d1.compass_d1 import DAY,END
from research.s3r_exotic.reckon import record

PROTOCOL="3c59d1d29664de0a1a81ca17b1b0d6704be6a532"
CONTROLS=("additive","clock","old")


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


from datetime import date
from research.s3r_exotic.cftcclock_h1_251 import PIN,parse
from research.s3r_d1.footclock21b_d1_197 import next_ny_day
PINS={
    "daily187":"33ffa350ffaf74d32864171eb9c5bf69fee8135b739ff798c7e4d92441bbc3b8",
    "exotic264":"3cb1edfb216c73f2e641ee6005bbeed8de9c95760f357bd246a6e5f9cc32956a",
    "daily192":"cd440e7386d4a8f6c10ea52ec384a553554c95a9a629b3e270fd3f8bfd965133",
    "daily194":"97e5b874de0579e22da0743c02212ff615942c9759e7a42a8cbae27b4ae9944c",
    "exotic269":"b681d5494cf3a150a1b0354b641f023dd7f135fcbb38c3813fd205f84b6ba4b4",
    "exotic270":"4d348fd563f9c3a045134565d518e1a8113136e5e888934e65d6b359280c3e22",
    "daily197":"c67a20251dfe4e2130855c184e629f9ab6d66e11937c99ed63a1caa539bfab0d",
}


def source(root):
    tape=parse((root/"cot_sources/cme_133741_pre2022.json").read_bytes())
    all_rows={}
    for path,sha in PINS.items():
        b=(root/path/"metrics.json").read_bytes()
        assert sha256(b).hexdigest()==sha
        doc=json.loads(b)
        assert not doc["trained"] and doc["upstream_sha256"]==PIN
        for row in doc["records"]:
            d=date.fromisoformat(row["as_of"])
            assert d in tape and d not in all_rows
            all_rows[d]=row
    assert set(all_rows)==set(tape) and sum(r["status"]=="matched" for r in all_rows.values())==190
    t=np.array([np.datetime64(d,"s").astype(int) for d in tape])
    net=np.array([(l-s)/n for n,l,s in tape.values()])
    rel=[]
    for lag in (1,2):
        sentinel=END+DAY
        rel.append(np.array([min(sentinel,int(next_ny_day(all_rows[d]["edited"],lag).timestamp()))
            if all_rows[d]["status"]=="matched" else sentinel for d in tape]))
        rel[-1][rel[-1]>=END]=sentinel
    return t,rel,net,{"export":PIN,**PINS}


def arm(o,m,t,release,net):
    ix=np.full(len(o),-1)
    for k,published in enumerate(release):
        ix[o>=published]=k
    k=np.maximum(ix,2)
    a=t[k]-t[k-1]
    b=t[k-1]-t[k-2]
    ok=((ix>=2)&(o-t[k]<=14*DAY)&(release[k-1]<=o)&(release[k-2]<=o)&
        (a>=5*DAY)&(a<=8*DAY)&(b>=5*DAY)&(b<=8*DAY))
    clock=np.c_[o-t[k],o-release[k]]/(14*DAY)
    def create(i):
        x,y=net[i],net[i]-net[i-1]
        return np.c_[clock,x,y,x*m,y*m]
    return np.where(ok,ix,-1),dict(clock=clock,cotmargin=create(k),old=create(k-1))


def arms(o,m,t,releases,net):
    ja,aa=arm(o,m,t,releases[0],net)
    jb,ab=arm(o,m,t,releases[1],net)
    ok=(ja>=0)&(jb>=0)
    out={**aa,"late":ab["cotmargin"]}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok,np.where(ok,ja,-1)


def check_arms():
    assert next_ny_day("2021-08-03",1).hour==4 and next_ny_day("2021-12-03",1).hour==5
    t=np.arange(6)*7*DAY
    n=np.arange(6)/10
    a=t+4*DAY
    a[1]=t[3]+4*DAY
    o=np.array([t[2]+5*DAY,t[3]+5*DAY-1,t[3]+5*DAY,t[4]+5*DAY])
    x,ok,i=arms(o,np.ones(4),t,[a,a+DAY],n)
    np.testing.assert_array_equal(ok,[False,False,True,True])
    np.testing.assert_array_equal(i,[-1,-1,3,4])
    np.testing.assert_allclose(x["cotmargin"][2,2:], [.3,.1,.3,.1])
    n[-1]=.9
    z,ok2,i2=arms(o,np.ones(4),t,[a,a+DAY],n)
    np.testing.assert_array_equal(i,i2)
    for k in x: np.testing.assert_array_equal(x[k],z[k])
    a[2]=END+DAY
    assert not arms(o,np.ones(4),t,[a,a+DAY],n)[1].any()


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
    out["paired_month"]={k:dict(delta=score["cotmargin"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["cotmargin"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["cotmargin"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    dates,release,net,pins=source(root)
    inp,eligible,ids=arms(when-H1,10*np.round(base-p_all,12),dates,release,net)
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
    wins={k:sum(f["scores"]["cotmargin"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["n_source_weeks_adjusted"]=int(len(np.unique(ids[adjust])))
    joined["passes"]=bool(joined["scores"]["late"]["ba"]>joined["scores"]["additive"]["ba"] and usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    changes=(pp["cotmargin"]>p0)!=(pp["additive"]>p0)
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
