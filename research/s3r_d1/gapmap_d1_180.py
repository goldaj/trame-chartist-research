"""Decompose the frozen TWIN error budget across observable volatility groups."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import SOURCE, read, files, confusion, ba
from research.s3r_d1.compass_d1 import daily, cohort, DAY, END
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="f795705cd80b7bd6d4422ac2bcbaa9581440a90c"
TARGET=.70


def trailing(p, ix, lag):
    i=ix[:, None]-lag+np.arange(-20,1)
    assert i.min()>=0 and i.max()<len(p)
    return np.abs(np.round(np.log(p[i[:,1:]]/p[i[:,:-1]]),12)).mean(1)


def assign(x, train, score):
    q=np.quantile(x[train],[.2,.4,.6,.8])
    return np.searchsorted(q,x[score],side="left")


def audit(y,p,prior,g):
    assert set(np.unique(g)).issubset(range(5)) and y.any() and (~y).any()
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    wrong=(p>prior)!=y
    base=1-w[wrong].sum()
    assert abs(base-float(ba(confusion(y,p,prior).sum(0))))<1e-14

    def summary(hit):
        err=float(w[hit&wrong].sum())
        return dict(n=int(hit.sum()),coverage=float(w[hit].sum()),error_mass=err,
            local_ba=float(ba(confusion(y[hit],p[hit],prior[hit]).sum(0))) if
            y[hit].any() and (~y[hit]).any() else None,
            oracle=float(base+err),fraction_of_errors_needed=float((TARGET-base)/err)
            if err else None)

    single=[summary(g==k) for k in range(5)]
    assert sum(x["n"] for x in single)==len(y)
    assert abs(sum(x["error_mass"] for x in single)-(1-base))<1e-14
    return dict(base=float(base),n=len(y),single=single,
                adjacent=[summary((g==k)|(g==k+1)) for k in range(4)])


def check():
    p=np.exp(np.arange(100)**1.5*.001)
    ix=np.arange(35,60)
    before=trailing(p,ix,0)
    p[60:]*=30
    np.testing.assert_array_equal(before,trailing(p*100,ix,0))
    assert np.all(trailing(p,ix,0)>trailing(p,ix,5))
    np.testing.assert_array_equal(assign(np.arange(10),np.arange(10)<5,np.arange(10)>=5),[4]*5)
    y=np.array([True,False]*5)
    prob=np.where(y,.8,.2)
    prob[0]=.2
    r=audit(y,prob,np.full(10,.5),np.arange(10)%5)
    assert r["base"]==.9 and r["single"][0]["oracle"]==1


def run(folder,out,root):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    dt,paths=daily(ts,p)
    ix=cohort(dt)
    # The qualification routine requires 20 days; this audit requires 25.
    # Exclude only ineligible early training histories, without changing TWIN.
    offsets=ix[:,None]+np.arange(-25,1)
    eligible=(offsets[:,0]>=0)&np.all(dt[np.maximum(0,offsets)]==dt[ix,None]+np.arange(-25,1)*DAY,axis=1)
    ix=ix[eligible]
    when=dt[ix+1]
    observed=paths[:,-1]
    x={name:trailing(observed,ix,lag) for name,lag in (("current",0),("five_days_older",5))}
    stored,orig_hash=record(root,38)
    ref_t,y,prior,pred=(stored[k] for k in ("t","y","prior","additive"))
    assert len(ref_t)==1826 and ref_t.max()<END
    joined={name:[] for name in (*x,"row_modulo")}
    years={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        keep=(ref_t>=a)&(ref_t<b)
        np.testing.assert_array_equal(when[score],ref_t[keep])
        np.testing.assert_array_equal(observed[ix[score]+1]>observed[ix[score]],y[keep])
        grids={name:assign(v,train,score) for name,v in x.items()}
        grids["row_modulo"]=np.arange(keep.sum())%5
        years[str(year)]={name:audit(y[keep],pred[keep],prior[keep],g) for name,g in grids.items()}
        for name,g in grids.items(): joined[name].append(g)
    grid={name:np.concatenate(v) for name,v in joined.items()}
    full={name:audit(y,pred,prior,g) for name,g in grid.items()}
    h=sha256()
    for name,g in grid.items():
        h.update(name.encode());h.update(g.astype("<i8").tobytes())
    result=dict(protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=orig_hash,
                numpy=np.__version__,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                assignment_sha256=h.hexdigest(),target=TARGET,pooled=full,years=years)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    for k,v in full.items():
        print(k,v["base"],[(z["n"],round(100*z["error_mass"],3),round(100*z["oracle"],3))
                            for z in v["single"]],[(round(100*z["oracle"],3),
                            round(100*z["fraction_of_errors_needed"],2)) for z in v["adjacent"]])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    args=p.parse_args()
    run(args.data,args.out,args.root)
