"""Reproduce the S3-R synthetic pilot: python -m research.s3r_synthetic.run."""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import sys
import time

import numpy as np
import scipy
import sklearn
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from .codecs import encode, episode, OFFSETS, WORLDS

SEEDS = (20261205, 83, 173)
ORIGINS = np.arange(80, 359, 4)
SECTIONS = (12, 14, 10)
ALPHA = .03
GROUPS = 4
ROOT = Path(__file__).parent
REFERENCE = "RAW79"
CONFIG = {"trees":24, "depth":8, "leaf":8, "max_features":1.0, "origins":ORIGINS.tolist(),
          "seeds":SEEDS, "worlds":WORLDS, "episodes":SECTIONS, "length":360,
          "smoothing":ALPHA, "offsets":OFFSETS, "bootstrap_draws":1000}


def sha_array(*arrays):
    h = sha256()
    for a in arrays:
        a = np.asarray(a)
        h.update(str(a.shape).encode())
        h.update(a.astype(a.dtype.newbyteorder("<"), copy=False).tobytes(order="C"))
    return h.hexdigest()


@dataclass
class Panel:
    X: dict[str, np.ndarray]
    y: np.ndarray
    path: np.ndarray


def build_panel(world, seeds, origins=ORIGINS):
    xs = {}
    ys, ids = [], []
    for path, state in enumerate(seeds):
        s = episode(np.random.default_rng(state), world)
        for k, x in encode(s, origins).items():
            xs.setdefault(k, []).append(x)
        ys.append(s.r[origins+1])
        ids.append(np.full(len(origins), path))
    return Panel({k:np.concatenate(v) for k,v in xs.items()}, np.concatenate(ys), np.concatenate(ids))


def split(world, seed, smoke=False):
    a,b,c = (4,4,3) if smoke else SECTIONS
    origins = ORIGINS[::4] if smoke else ORIGINS
    streams = np.random.SeedSequence([seed,WORLDS.index(world)]).spawn(a+b+c)
    return (build_panel(world, streams[:a], origins),
            build_panel(world, streams[a:a+b], origins),
            build_panel(world, streams[a+b:], origins))


def define_target(y):
    q = np.quantile(np.abs(y), (.15,.5,.85))
    if not (np.all(np.diff(q)>0) and q[0]>0):
        raise ValueError("unidentifiable TRAIN class boundaries")
    edges = np.r_[-q[::-1], 0., q]
    cl = np.searchsorted(edges,y,side="right")
    num = np.bincount(cl,minlength=8)
    if np.any(num==0):
        raise ValueError("empty TRAIN class")
    return edges, np.array([np.median(y[cl==i]) for i in range(8)]), num/num.sum()


def tree(seed):
    return ExtraTreesClassifier(n_estimators=CONFIG["trees"], max_depth=CONFIG["depth"],
        min_samples_leaf=CONFIG["leaf"], max_features=CONFIG["max_features"],
        random_state=int(seed), n_jobs=1)


def model_probs(model, x):
    p = np.zeros((len(x),8))
    p[:,model.classes_.astype(int)] = model.predict_proba(x)
    return p


def tree_hash(model):
    arrays = [model.classes_]
    for est in model.estimators_:
        state = est.tree_.__getstate__()
        # Hash explicit fields rather than memory padding in structured dtype.
        arrays.extend(state["nodes"][f] for f in state["nodes"].dtype.names)
        arrays.append(state["values"])
    return sha_array(*arrays)


def fuse(train, test):
    tr,te = (x.reshape(-1,192) for x in (train,test))
    a,b,ss = [],[],[]
    for start in range(0,192,32):
        u,v = (z[:,start:start+32] for z in (tr,te))
        norm=StandardScaler().fit(u)
        pca=PCA(n_components=8,svd_solver="full").fit(norm.transform(u))
        a.append(pca.transform(norm.transform(u)))
        b.append(pca.transform(norm.transform(v)))
        ss.extend((norm.mean_,norm.scale_,pca.mean_,pca.components_))
    return (np.concatenate(a,axis=1).reshape(len(train),-1),
            np.concatenate(b,axis=1).reshape(len(test),-1),sha_array(*ss))


def vq(train,test,seed):
    tr,te = (x.reshape(-1,16) for x in (train,test))
    norm = StandardScaler().fit(tr)
    km = KMeans(n_clusters=16,n_init=3,max_iter=40,random_state=seed).fit(norm.transform(tr))
    out=[]
    for raw, parent in ((tr,train),(te,test)):
        u=norm.transform(raw)
        assignment=km.predict(u)
        eps = u-km.cluster_centers_[assignment]
        state=np.c_[np.eye(16)[assignment],raw.sum(axis=1),raw[:,-1],eps[:,-1],
                    np.linalg.norm(eps,axis=1)]
        out.append(state.reshape(len(parent),-1))
    return (*out,sha_array(norm.mean_,norm.scale_,km.cluster_centers_))


def pst(aux,train,test,edges,seed):
    x=aux.X["RAW79"]
    y=np.searchsorted(edges,aux.y,side="right")
    split_ids = np.array_split(np.unique(aux.path),3)
    preds=[]
    for i in (1,2):
        before=np.isin(aux.path,np.concatenate(split_ids[:i]))
        after=np.isin(aux.path,split_ids[i])
        teacher=tree(seed+i).fit(x[before],y[before])
        preds.append(model_probs(teacher,x[after]))
    km=KMeans(n_clusters=8,n_init=3,max_iter=40,random_state=seed).fit(np.concatenate(preds))
    teacher=tree(seed).fit(x,y)
    p,q=(model_probs(teacher,part.X["RAW79"]) for part in (train,test))
    return (np.eye(8)[km.predict(p)],np.eye(8)[km.predict(q)],q,
            sha_array(km.cluster_centers_),tree_hash(teacher))


def matrix(aux,tr,te,edges,seed):
    x,y=tr.X,te.X
    passthrough = ("RAW79","RAW16","F1","P1","E1","REL1","HIER1","B1_RAW","B1",
                   "I1_BASE","I1")
    arms={k:(x[k],y[k]) for k in passthrough}
    for k in ("L1a_CATS","L1a"):
        arms[k]=(np.c_[x["REL1"].reshape(-1,GROUPS,6)[:,:,:3].reshape(len(tr.y),-1),x[k]],
                 np.c_[y["REL1"].reshape(-1,GROUPS,6)[:,:,:3].reshape(len(te.y),-1),y[k]])
    for k in ("L1b_META","L1b_WORD"):
        arms[k]=(np.c_[x["RAW79"],x[k]],np.c_[y["RAW79"],y[k]])
    for w in (12,32,96,192):
        arms[f"CX1_{w}"]=tuple(m["CX1"].reshape(-1,GROUPS,192)[:,:,:w].reshape(len(m["CX1"]),-1)
                              for m in (x,y))
    shallow=arms["CX1_32"]
    arms["CX1_COPIES"]=tuple(np.tile(mat.reshape(-1,GROUPS,32),(1,1,6)).reshape(len(mat),-1) for mat in shallow)
    rng=np.random.default_rng(np.random.SeedSequence([seed,4811]))
    arms["CX1_NOISE"]=tuple(np.concatenate((mat.reshape(-1,GROUPS,32),rng.standard_normal((len(mat),GROUPS,160))),axis=2).reshape(len(mat),-1) for mat in shallow)
    f,g,prep_f=fuse(x["CX1"],y["CX1"])
    arms["CX1_FUSED"]=(f,g)
    f,g,prep_v=vq(x["RAW16"],y["RAW16"],seed)
    arms["V1"]=(f,g)
    f,g,p_direct,prep_p,teacher_hash=pst(aux,tr,te,edges,seed)
    arms["PST1"]=(f,g)
    return arms, {"CX1_FUSED":prep_f,"V1":prep_v,"PST1":prep_p},p_direct,teacher_hash


def scores(p,y,centers,cl,paths):
    forecasts = p @ centers
    prob_up = p[:,4:].sum(axis=1)
    up = y > 0
    right = (prob_up>=.5)==up
    raw_loss = -np.log2(p[np.arange(len(y)),cl])
    distance=np.abs(centers[:,None]-centers[None,:])
    crps=np.sum(p*np.abs(centers[None,:]-y[:,None]),axis=1)-.5*np.einsum("ni,ij,nj->n",p,distance,p)
    amp = p @ np.abs(centers)
    per_path=np.array([raw_loss[paths==k].mean() for k in np.unique(paths)])
    return ({
        "nll_bits":float(raw_loss.mean()),
        "brier_up":float(np.mean((prob_up-up)**2)),
        "ba":float(.5*(right[up].mean()+right[~up].mean())),
        "crps_bps":float(crps.mean()),
        "mae_move_bps":float(np.abs(forecasts-y).mean()),
        "mae_amplitude_bps":float(np.abs(amp-np.abs(y)).mean()),
        "baseline_mae_bps":float(np.abs(y).mean()),
        "prediction_hash":sha_array(p),
    },per_path)


def run_cohort(inputs):
    world,seed,smoke=inputs
    a,b,c=split(world,seed,smoke)
    edges,centers,prior=define_target(b.y)
    y=np.searchsorted(edges,b.y,side="right")
    cl=np.searchsorted(edges,c.y,side="right")
    start=time.perf_counter()
    arms,prep,p_direct,teacher_hash=matrix(a,b,c,edges,seed)
    prep_seconds=time.perf_counter()-start
    results={}
    path_scores={}
    def append(k,p,dim,seconds,state):
        p=(1-ALPHA)*p+ALPHA*prior[None,:]
        s,path_scores[k]=scores(p,c.y,centers,cl,c.path)
        results[k]={**s,"dimensions":dim,"fit_and_predict_s":round(seconds,5),
                    "model_hash":state,"prefit_hash":prep.get(k)}
    append("PRIOR",np.tile(prior,(len(c.y),1)),0,0.,sha_array(prior))
    norm=StandardScaler().fit(b.X["LAG12"])
    start=time.perf_counter()
    lr=LogisticRegression(C=1.,max_iter=500,random_state=seed).fit(norm.transform(b.X["LAG12"]),y)
    append("LAG12_LOGIT",model_probs(lr,norm.transform(c.X["LAG12"])),12,time.perf_counter()-start,
           sha_array(lr.classes_,lr.coef_,lr.intercept_,norm.mean_,norm.scale_))
    for k,(x,z) in arms.items():
        start=time.perf_counter()
        m=tree(seed).fit(x,y)
        probs=model_probs(m,z)
        seconds=time.perf_counter()-start
        append(k,probs,int(x.shape[1]),seconds,tree_hash(m))
    append("PST_DIRECT",p_direct,79,0.,teacher_hash)
    base=path_scores[REFERENCE]
    for k in results:
        results[k]["episode_delta_nll"]=(path_scores[k]-base).tolist()
    return {"world":world,"seed":seed,"n_aux":len(a.y),"n_train":len(b.y),"n_test":len(c.y),
            "edges_bps":edges.tolist(),"centers_bps":centers.tolist(),
            "target_train_hash":sha_array(b.y),"target_test_hash":sha_array(c.y),
            "prepare_all_arms_s":round(prep_seconds,5),"arms":results}


def summarize(cohorts,smoke=False):
    out={}
    for world in dict.fromkeys(x["world"] for x in cohorts):
        sub=[row for row in cohorts if row["world"]==world]
        rng=np.random.default_rng(5503+WORLDS.index(world))
        n=len(sub[0]["arms"][REFERENCE]["episode_delta_nll"])
        picks=rng.integers(0,n,(CONFIG["bootstrap_draws"],len(sub),n))
        rows={}
        for key in sub[0]["arms"]:
            reps=[r["arms"][key] for r in sub]
            diff=np.array([d["episode_delta_nll"] for d in reps])
            draws=np.take_along_axis(diff[None,:,:],picks,axis=2).mean(axis=(1,2))
            row={metric:float(np.mean([d[metric] for d in reps])) for metric in
                 ("nll_bits","brier_up","ba","crps_bps","mae_move_bps","mae_amplitude_bps","baseline_mae_bps","fit_and_predict_s")}
            row.update({"dimensions":reps[0]["dimensions"],"delta_Raw79":float(diff.mean()),
                        "stage":"exploratoire" if key.startswith(("PST","I1")) else "qualif",
                        "ci95_Raw79":np.quantile(draws,(.025,.975)).tolist()})
            rows[key]=row
        out[world]=rows
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--smoke",action="store_true")
    parser.add_argument("--jobs",type=int,default=1)
    args=parser.parse_args()
    worlds=("shape",) if args.smoke else WORLDS
    seeds=SEEDS[:1] if args.smoke else SEEDS
    work=[(w,s,args.smoke) for w in worlds for s in seeds]
    start=time.perf_counter()
    if args.jobs==1:
        cohorts=[run_cohort(x) for x in work]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            cohorts=list(pool.map(run_cohort,work))
    out={"status":"smoke" if args.smoke else "synthetic-only","config":CONFIG,
         "runtime":{"python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__,
                    "sklearn":sklearn.__version__,"wall_s":round(time.perf_counter()-start,3)},
         "sources_sha256":{p.name:sha256(p.read_bytes()).hexdigest() for p in (ROOT/"PROTOCOL.md",ROOT/"run.py",ROOT/"codecs.py")},
         "cohorts":cohorts,"summary":summarize(cohorts,args.smoke)}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(out,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",encoding="utf-8")
    print(f"{out['status']} {len(cohorts)} cohortes, {sum(len(x['arms']) for x in cohorts)} lignes, {out['runtime']['wall_s']:.3f}s")


if __name__=="__main__":
    main()
