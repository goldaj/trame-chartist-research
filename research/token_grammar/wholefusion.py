"""Locked family-level late fusion of aligned historical predictions."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary

PROTOCOL="48ef688448389408e142ce977e1bca4cb2450bce"
MANIFEST=json.loads(r'''{"H1":{"rythme":[[102,"rhythm"],[151,"poly"]],"marches":[[206,"slipknot"],[245,"carrywedge"],[371,"cross"]],"macro":[[195,"treasury"],[226,"cpiletter"],[229,"workprint"],[267,"bondweave"],[272,"cotmargin"]],"chaine":[[284,"blockbeat"]],"multiechelle":[[327,"cross"],[330,"cross"],[332,"cross"],[367,"cross"]],"geometrie":[[343,"cross"],[369,"cross"],[370,"cross"]],"decoupage_modeles":[[101,"w32s64"],[374,"adaptive_bayes"],[375,"adaptive_reservoir"],[378,"adaptive_real"]]},"D1":{"rythme":[[75,"rhythm"]],"marches":[[59,"basis"],[80,"funding"],[159,"fundingecho"],[290,"cross"]],"macro":[[120,"treasury"],[141,"macrocross"],[151,"cpiwindow"],[155,"policymix"],[198,"cotmargin"]],"chaine":[[76,"blockclock"],[292,"cross"]],"multiechelle":[[251,"cross"],[253,"cross"],[255,"cross"],[287,"cross"]],"geometrie":[[224,"relayvolume"],[230,"loopspool"],[262,"cross"],[288,"cross"],[289,"cross"]],"decoupage_modeles":[[294,"adaptive_bayes"],[295,"adaptive_knn"]]}}''')

def load(root,h,t,y,base,prior):
    z=[]; groups=[]; provenance={}
    for name,pairs in MANIFEST[h].items():
        group=[]
        for i,k in pairs:
            stem=("exotic" if h=="H1" else "daily")+str(i)
            f=root/stem/"private_predictions.npz"
            with np.load(f,allow_pickle=False) as v:
                assert np.array_equal(v["t"],t) and np.array_equal(v["y"],y)
                candidate=v[k]
                th=v["threshold_"+k] if "threshold_"+k in v.files else v["prior"]
                assert all(x.shape==t.shape and np.isfinite(x).all() for x in (candidate,th))
                assert ((candidate>=0)&(candidate<=1)&(th>=0)&(th<=1)).all()
                w=(candidate-th)-(base-prior)
            group.append(len(z));z.append(w)
            provenance[stem]=dict(field=k,sha256=sha256(f.read_bytes()).hexdigest(),
                                  differences=int((np.abs(w)>1e-12).sum()))
        groups.append((name,group))
    return np.column_stack(z),groups,provenance

def standardize(raw,fit):
    s=np.maximum(raw[fit].std(0),.02)
    return np.clip(raw/s,-5.,5.)

def groupmean(x,g):
    return np.column_stack([x[:,ig].mean(1) for _,ig in g])

def crossed(x,g):
    s=groupmean(x,g)
    j,k=np.triu_indices(len(g),1)
    return np.c_[x,np.clip(s[:,j]*s[:,k],-5,5)]

def check():
    tr.check()
    q=np.arange(80)/100
    a=np.stack([q,q*.2,-q,q*.4],axis=1)
    groups=[("alpha",[0,1]),("beta",[2,3])]
    mask=np.arange(80)<50
    z=standardize(a,mask)
    modified=a.copy();modified[50:]*=30
    np.testing.assert_array_equal(z[:50],standardize(modified,mask)[:50])
    assert crossed(z,groups).shape==(80,5) and groupmean(z,groups).shape==(80,2)

def run(root,h,out):
    check()
    rec,ref=(tr.hourly(root,54) if h=="H1" else tr.daily_record(root,38))
    t,y,prior,q=(rec[k] for k in ("t","y","prior","cut" if h=="H1" else "additive"))
    assert len(t)==(43800 if h=="H1" else 1826) and t.max()<tr.END and np.all(np.diff(t)>0)
    x,g,prov=load(root,h,t,y,q,prior)
    older=t-7*tr.DAY
    ix=np.clip(np.searchsorted(t,older),0,len(t)-1)
    ok=t[ix]==older
    delayed=x[ix]
    names=("base","equal","full_linear","family_linear","cross","shift",*[k for k,_ in g])
    prob={k:q.copy() for k in names}
    adjust=np.zeros(len(t),bool)
    month=tr.month(t)
    gap=20*(tr.H1 if h=="H1" else tr.DAY)
    n=720 if h=="H1" else 90
    for m in np.unique(month):
        w=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<w-gap); valid=ok&(month==m)
        if train.sum()<n or not valid.any(): continue
        adjust|=valid
        raw=standardize(x,train)
        g1=groupmean(raw,g)
        prob["equal"][valid]=np.clip(q[valid]+groupmean(x[valid],g).mean(1),0,1)
        prob["full_linear"][valid]=tr.fit(raw,q,y,train,valid)
        prob["family_linear"][valid]=tr.fit(g1,q,y,train,valid)
        prob["cross"][valid]=tr.fit(crossed(raw,g),q,y,train,valid)
        prob["shift"][valid]=tr.fit(crossed(standardize(delayed,train),g),q,y,train,valid)
        for k,ig in g:
            prob[k][valid]=tr.fit(raw[:,ig],q,y,train,valid)
    base=q>prior
    basegood=base==y
    flips={}
    for k,v in prob.items():
        d=(v>prior)!=base
        flips[k]=dict(corrected=int((d&~basegood).sum()),damaged=int((d&basegood).sum()))
    assert adjust.any() and all(np.array_equal(v[~adjust],q[~adjust]) for v in prob.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                horizon=h,reference_sha256=ref,inputs=prov,n_inputs=x.shape[1],families={a:len(b) for a,b in g},
                adjustable=int(adjust.sum()),changes=flips,pooled=summary(t,y,prior,prob),
                matched=summary(t[adjust],y[adjust],prior[adjust],{k:v[adjust] for k,v in prob.items()}))
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=prior,adjustable=adjust,**prob)
    print(json.dumps({k:result[k] for k in ("horizon","n_inputs","families","adjustable","pooled","changes")}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--horizon",choices=("H1","D1"),required=True)
    a=p.parse_args()
    run(a.root,a.horizon,a.out)
