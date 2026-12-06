"""LEDGER50: pooled directional audit through D1-49, no training."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import ba

PROTOCOL="38a2a099c938e767ce857c5483076806686b5a5f"
EXCLUDED=(10,20,21,24,44,46)
CYCLES=tuple(i for i in range(1,50) if i not in EXCLUDED)


def digest(x):
    return sha256(x.tobytes()).hexdigest()


def group(probs,prior,anchor):
    values={}
    decisions={}
    for name in (anchor,*[k for k in probs if k!=anchor]):
        z=probs[name]
        h=digest(z)
        k=digest(z>prior)
        values.setdefault(h,[]).append(name)
        decisions.setdefault(k,[]).append(name)
    return list(values.values()),list(decisions.values())


def record(root,n):
    p=root/f"daily{n:02}"
    with np.load(p/"private_predictions.npz",allow_pickle=False) as archive:
        arrays={k:archive[k] for k in archive.files}
    h=sha256()
    for k,v in arrays.items():
        h.update(k.encode())
        h.update(v.tobytes())
    actual=h.hexdigest()
    assert actual==json.loads((p/"metrics.json").read_text())["predictions_content_sha256"],n
    return arrays,actual


def block_scores(call,y,g):
    stats=[]
    for i in np.unique(g):
        q=g==i
        d=call[q]
        target=y[q]
        stats.append(np.c_[(d&target[:,None]).sum(0),np.full(d.shape[1],target.sum()),
                           (~d&~target[:,None]).sum(0),np.full(d.shape[1],(~target).sum())])
    return np.stack(stats)


def boot(x,point,anchor):
    n,c,k=x.shape
    draws=np.random.default_rng(20261206).integers(n,size=(2000,n))
    weights=np.zeros((len(draws),n))
    np.add.at(weights,(np.arange(len(draws))[:,None],draws),1)
    scores=ba((weights@x.reshape(n,-1)).reshape(-1,c,k))
    delta=point-point[anchor]
    d_boot=scores-scores[:,anchor,None]
    r_abs=float(np.quantile(np.max(np.abs(scores-point),axis=1),.95))
    r_diff=float(np.quantile(np.max(np.abs(d_boot-delta),axis=1),.95))
    return dict(blocks=n,abs_radius=r_abs,paired_radius=r_diff,
                max_upper=float(point.max()+r_abs))


def check():
    p={"anchor":np.array([.6,.4,.5]),"duplicate":np.array([.6,.4,.5]),"same_calls":np.array([.9,.1,.2])}
    a,b=group(p,.5,"anchor")
    assert a==[["anchor","duplicate"],["same_calls"]] and b==[["anchor","duplicate","same_calls"]]
    yy=np.array([True,False,True,False])
    c=np.c_[yy,~yy]
    z=block_scores(c,yy,np.array([0,0,1,1]))
    np.testing.assert_array_equal(ba(z.sum(0)),[1.,0.])
    assert boot(z,np.array([1.,0.]),0)==dict(blocks=2,abs_radius=0.,paired_radius=0.,max_upper=1.)


def run(root,out):
    check()
    seed,_=record(root,1)
    t,y,prior=(seed[k] for k in ("t","y","prior"))
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(y)==1826 and np.all(t[:-1]<t[1:]) and set(yr)==set(range(2017,2022))
    probs={}
    hashes={}
    rejected={}
    for n in CYCLES:
        try:
            p,h=record(root,n)
        except (OSError,ValueError,AssertionError,KeyError) as e:
            rejected[str(n)]=[type(e).__name__]
            continue
        hashes[str(n)]=h
        bad=[k for k in ("t","y","prior") if not np.array_equal(seed[k],p[k])]
        if bad:
            rejected[str(n)]=bad
            continue
        for k,v in p.items():
            if k not in ("t","y","prior") and v.shape==y.shape and v.dtype.kind=="f" and np.isfinite(v).all() and (v>=0).all() and (v<=1).all():
                probs[f"{n:02}:{k}"]=v
    anchor="01:compass"
    vectors,calls=group(probs,prior,anchor)
    v_names=[z[0] for z in vectors]
    c_names=[z[0] for z in calls]
    c=np.column_stack([probs[k]>prior for k in c_names])
    by_year=ba(block_scores(c,y,yr))
    utc=t.astype("datetime64[s]").astype("datetime64[M]").astype(int)
    absolute=ba(block_scores(c,y,utc).sum(0))
    assert c_names[0]==anchor
    monthly=boot(block_scores(c,y,utc),absolute,0)
    quarterly=boot(block_scores(c,y,utc//3),absolute,0)
    yearly_up=(by_year>by_year[:,0,None]).sum(0)
    delta=absolute-absolute[0]
    shortlist=(delta>max(monthly["paired_radius"],quarterly["paired_radius"]))&(yearly_up>=4)
    d_out={}
    for i,k in enumerate(c_names):
        d_out[k]=dict(aliases=calls[i],ba=float(absolute[i]),year_ba=by_year[:,i].tolist(),
                      delta=float(delta[i]),years_better=int(yearly_up[i]),
                      monthly_lower=float(delta[i]-monthly["paired_radius"]),
                      quarterly_lower=float(delta[i]-quarterly["paired_radius"]),diagnostic=bool(shortlist[i]))
    other=next(j for j,aliases in enumerate(calls) if "16:additive" in aliases)
    mt=boot(block_scores(c,y,utc),absolute,other)
    qt=boot(block_scores(c,y,utc//3),absolute,other)
    win_t=(by_year>by_year[:,other,None]).sum(0)
    dt=absolute-absolute[other]
    shortlist_t=(dt>max(mt["paired_radius"],qt["paired_radius"]))&(win_t>=4)
    for i,k in enumerate(c_names):
        d_out[k]["vs_twin"]=dict(delta=float(dt[i]),years_better=int(win_t[i]),
                                 monthly_lower=float(dt[i]-mt["paired_radius"]),
                                 quarterly_lower=float(dt[i]-qt["paired_radius"]),
                                 diagnostic=bool(shortlist_t[i]))
    v_out={}
    for i,k in enumerate(v_names):
        v_out[k]=dict(aliases=vectors[i],brier=float(np.mean((probs[k]-y)**2)),
                      brier_year=[float(np.mean((probs[k][yr==a]-y[yr==a])**2)) for a in range(2017,2022)])
    payload=dict(n=len(y),periods=list(range(2017,2022)),cycles=list(CYCLES),rejected=rejected,raw_vectors=len(probs),
                 unique_probabilities=len(v_names),unique_decisions=len(c_names),
                 monthly=monthly,excluded=list(EXCLUDED),quarterly=quarterly,twin_alias=c_names[other],twin_monthly=mt,twin_quarterly=qt,decisions=d_out,probabilities=v_out,
                 protocol=PROTOCOL,upstream_content_sha256=hashes,numpy=np.__version__,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    for key,name in (("decisions","decisions"),("probabilities","probabilities")):
        data=payload.pop(key)
        for k,lo in enumerate(range(0,len(data),50),1):
            partial=dict(list(data.items())[lo:lo+50])
            (out/f"{name}_{k}.json").write_text(json.dumps(partial,indent=2,sort_keys=True)+"\n")
    payload["direction_top"]=sorted(d_out.items(),key=lambda z:-z[1]["ba"])[:10]
    payload["brier_top"]=sorted(v_out.items(),key=lambda z:z[1]["brier"])[:5]
    payload["passes_both"]=[k for k,v in d_out.items() if v["diagnostic"] and v["vs_twin"]["diagnostic"]]
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("counts",len(probs),len(v_names),len(c_names),rejected)
    print("intervals",monthly,quarterly)
    print("best direction",[(k,v["ba"],v["years_better"],v["diagnostic"]) for k,v in sorted(d_out.items(),key=lambda z:-z[1]["ba"])[:12]])
    print("best probabilities",[(k,v["brier"]) for k,v in sorted(v_out.items(),key=lambda z:z[1]["brier"])[:5]])
    print("twin intervals",mt,qt)
    print("diagnostics",[(k,v["aliases"]) for k,v in d_out.items() if v["diagnostic"]])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.root,args.out)
