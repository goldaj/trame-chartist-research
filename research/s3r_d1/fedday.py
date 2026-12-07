"""FEDDAY: decaying daily memory of regular FOMC statements."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from research.s3r_exotic.reckon import record

from research.s3r_exotic.fedpulse import dates, SOURCES, DATES, check as check_h1
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="ef57ef8ccb0496d54add099d406863628a740e8a"
CONTROLS=("additive","shifted","inverted")


def signs(times,prices,events):
    r=np.zeros(len(times))
    m=np.zeros(len(times),dtype=bool)
    for release in events:
        start=int(release.timestamp())
        bound=start+3*H1
        if start not in prices or bound not in prices:
            continue
        d=-(-bound//DAY)*DAY
        ix=(times>=d)&(times<d+7*DAY)
        assert not (m&ix).any()
        r[ix]=np.sign(prices[bound]-prices[start])*(7-(times[ix]-d)//DAY)/7
        m[ix]=True
    return r,m


def check():
    check_h1()
    a=dates()[0]
    s=int(a.timestamp())
    d=-(-(s+3*H1)//DAY)*DAY
    when=d+np.arange(-1,9)*DAY
    p={s:100.,s+3*H1:110.,s+4*H1:109.}
    r,m=signs(when,p,[a])
    assert m.sum()==7 and not m[0] and not m[-1]
    np.testing.assert_array_equal(r[m],np.arange(7,0,-1)/7)
    p[s+4*H1]*=300.
    np.testing.assert_array_equal(signs(when,p,[a])[0],r)
    del p[s+3*H1]
    assert not signs(when,p,[a])[1].any()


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
    out["paired_month"]={k:dict(delta=score["fedday"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["fedday"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["fedday"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    prices=dict(zip(ts+H1,p))
    z,h=record(root,38)
    t,y,prior,base=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<END
    actual,enabled=signs(t-DAY,prices,dates())
    control,ctrl=signs(t-DAY,prices,[d+timedelta(days=7) for d in dates()])
    q={"additive":base, "fedday":np.clip(base+.02*actual,0.,1.),
       "shifted":np.clip(base+.02*control,0.,1.),"inverted":np.clip(base-.02*actual,0.,1.)}
    joined=report(t,y,prior,q)
    assert np.array_equal(q["fedday"][~enabled],base[~enabled])
    assert np.array_equal(q["shifted"][~ctrl],base[~ctrl])
    years=t.astype("datetime64[s]").astype("datetime64[Y]")
    folds={}
    for year in np.unique(years):
        m=years==year
        folds[str(year)]={k:float(ba(confusion(y[m],v[m],prior[m]).sum(0))) for k,v in q.items()}
        folds[str(year)]["coverage"]=[int(enabled[m].sum()),int(ctrl[m].sum())]
    joined["years_positive"]={k:sum(f["fedday"]>f[k] for f in folds.values()) for k in CONTROLS}
    joined["passes"]=min(joined["years_positive"].values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values())
    shifted=(q["fedday"]>prior)!=(base>prior)
    joined["n_changed"]=int(shifted.sum())
    joined["absolute_delta_bound"]=float(.5*(shifted[y].mean()+shifted[~y].mean()))
    proof={"t":t,"y":y,"prior":prior,**q}
    dig=sha256()
    for k,v in proof.items():
        dig.update(k.encode());dig.update(v.tobytes())
    agg={"protocol":PROTOCOL,"source_sha256":SOURCE,"frozen_twin":h,
         "calendar_sha256":sha256(json.dumps(DATES,sort_keys=True).encode()).hexdigest(),
         "sources":SOURCES,"calendar_count":len(dates()),"n_covered":int(enabled.sum()),
         "n_control":int(ctrl.sum()),"annual":folds,"pooled":joined,
         "implementation_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
         "predictions_content_sha256":dig.hexdigest(),"numpy":np.__version__}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(agg,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps(agg,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
