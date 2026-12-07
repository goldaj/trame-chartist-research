"""CPILETTER: acceleration from archived BLS release headlines."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_exotic.reckon import record
PROTOCOL="7efd3ee6b5f94f536d3ef89187d874bbeeb7aab3"
CONTROLS=("additive","raw","priorprint")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<144 or not b.any():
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


from datetime import datetime
from zoneinfo import ZoneInfo
from research.s3r_exotic.cpiletter_source import parse,ARCHIVE

URL=ARCHIVE
PIN="4fa39bb404546a881ac631ab395e69ee854fa81305335102f7115f07b7fdc717"
PIN_COMMIT="bfa1ff4aaba757dd3ba8e340e8cf76e7c7ec6f5f"

def ready(day,hm):
    return int(datetime.fromisoformat(day+"T"+hm).replace(tzinfo=ZoneInfo("America/New_York")).timestamp())+90*60


def points(rows):
    by_month={int(np.datetime64(v["day"],"M").astype(int)):v for v in rows}
    assert len(by_month)==len(rows)
    out=[]
    for m in sorted(by_month):
        if not all(j in by_month for j in range(m-4,m+1)):
            continue
        a=np.array([by_month[j]["headline_pct"] for j in range(m-4,m+1)])
        v=by_month[m]
        out.append((ready(v["day"],v["time_et"]),[a[-1]-np.median(a[1:4]),a[-1],a[-2]-np.median(a[:3])]))
    return np.array([t for t,_ in out]),np.clip(np.array([a for _,a in out]),-2.,2.)


def source(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==PIN
    doc=json.loads(raw)
    assert len(doc["rows"])==56
    return points(doc["rows"])


def arms(origins,t,p,release):
    ts,z=release
    i=np.searchsorted(ts,origins,"right")-1
    j=np.maximum(i,0)
    age=origins-ts[j]
    ok=(i>=0)&(age>=0)&(age<72*H1)
    early=ok&(age<24*H1)
    late=ok&~early
    inp={k:np.c_[early,late,np.where(ok,z[j,col],0.),early*z[j,col]]
         for col,k in enumerate(("cpiletter","raw","priorprint"))}
    return inp,{k:ok.copy() for k in inp}


def check_arms():
    for clause,val in (("increased 0.3 percent",.3),("declined 0.2 percent",-.2),("was unchanged",0.)):
        raw=("embargoed until 8:30 a.m. (EST) January 18, 2017 ----- The Consumer Price Index for All Urban Consumers "
             "(CPI-U) "+clause+" in December on a seasonally adjusted basis.").encode()
        out,why=parse(raw,"2017-01-18")
        assert why is None and out["headline_pct"]==val
    assert (ready("2021-01-13","08:30")%DAY)==15*H1
    assert (ready("2021-08-11","08:30")%DAY)==14*H1
    rows=[dict(day=f"2019-{m:02d}-10",time_et="08:30",headline_pct=m*.1) for m in range(1,7)]
    rel=points(rows)
    assert len(rel[0])==2 and len(points(rows[:2]+rows[3:])[0])==0
    q=rel[0][0]
    origins=np.array([q-1,q,q+24*H1,q+72*H1])
    a,ok=arms(origins,None,None,rel)
    np.testing.assert_array_equal(ok["cpiletter"],[False,True,True,False])
    b,_=arms(origins,None,None,(np.r_[rel[0],q+80*DAY],np.vstack([rel[1],[1.,2.,3.]])))
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])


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
    out["paired_month"]={k:dict(delta=score["cpiletter"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["cpiletter"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["cpiletter"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root,private):
    check()
    check_arms()
    release=source(private)
    ts=p=None
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,ts,p,release)
    adjust={k:np.zeros(len(when),dtype=bool) for k in inp}
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n={k:int((train&v).sum()) for k,v in eligible.items()}
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            if n[k]>=144:
                adjust[k] |= score&eligible[k]
            pp[k]=overlay(f,base,train,score,eligible[k],full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":{k:int((score&v).sum()) for k,v in eligible.items()},
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    mask=adjust["cpiletter"]
    focused=report(when[mask],y[mask],p0[mask],{k:v[mask] for k,v in pp.items()})
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust[k]],pp["additive"][~adjust[k]])
    annual={}
    for year in range(2017,2022):
        test=(when>=int(np.datetime64(str(year),"s").astype(int)))&(when<int(np.datetime64(str(year+1),"s").astype(int)))
        annual[str(year)]={k:float(ba(confusion(y[test],p[test],p0[test]).sum(0))) for k,p in pp.items()}
    wins={k:sum(v["cpiletter"]>v[k] for v in annual.values()) for k in CONTROLS}
    joined["years_positive"]=wins
    joined["annual_ba"]=annual
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["cpiletter"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":mask,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,source_meta_sha256=PIN,source_pin_commit=PIN_COMMIT,qualified_marker_count=len(release[0]),source_url=URL,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible={k:int(v.sum()) for k,v in eligible.items()},eligible_mass=float(.5*(eligible["cpiletter"][y].mean()+eligible["cpiletter"][~y].mean())),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible={k:int(v.sum()) for k,v in eligible.items()},eligible_mass=float(.5*(eligible["cpiletter"][y].mean()+eligible["cpiletter"][~y].mean()))),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root,cli.private)
