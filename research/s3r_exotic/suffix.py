"""SUFFIX: compact causal H1 alphabet and context grammar"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

PROTOCOL="793accc8c2e24cf5139b055e259c6331bf93ab98"
BASE=("hour","l1","bag4")


def letters(x):
    path=np.c_[np.zeros(len(x)),np.cumsum(x[:,-5:],axis=1)]
    rank=.5*np.sign(path[:,-1:]-path[:,:-1]).mean(1)
    ratio=np.abs(x[:,-1])/np.maximum(.25,np.median(np.abs(x[:,:-1]),axis=1))
    a=(rank>=-1/6).astype(int)+(rank>1/6)
    b=(ratio>=.5).astype(int)+(ratio>2.)
    return 1+3*a+b


def context(t,letter):
    words=np.zeros((len(t),8),dtype=np.int64)
    words[:,-1]=letter
    good=np.ones(len(t),dtype=bool)
    for lag in range(1,8):
        same=np.r_[np.zeros(lag,dtype=bool),t[lag:]-t[:-lag]==lag*H1][:len(t)]
        good&=same
        words[lag:,-1-lag]=np.where(good[lag:],letter[:-lag],0)
    return words


def keys(words,t,bag):
    daypart=(t//H1)%24//6
    seq=[daypart]
    for k in range(1,9):
        w=words[:,-k:]
        if bag and k>1:
            w=np.c_[np.sort(w[:,:-1],axis=1),w[:,-1]]
        seq.append(daypart*10**k+w@(10**np.arange(k-1,-1,-1)))
    return seq


def update(a,q,y,prior):
    v,ia=np.unique(a,return_inverse=True)
    total=np.bincount(ia)
    positive=np.bincount(ia,weights=y)
    pos=np.minimum(np.searchsorted(v,q),len(v)-1)
    match=v[pos]==q
    n=np.where(match,total[pos],0)
    s=np.where(match,positive[pos],0.)
    return (s+64*prior)/(n+64),dict(words=int(len(v)),found=int(match.sum()))


def model(seq,train,score,y):
    prior=float(y[train].mean())
    result={}
    meta=[]
    for i,k in enumerate(seq):
        prior,m=update(k[train],k[score],y[train],prior)
        meta.append(m)
        if i in (1,4,8):
            result[i]=prior
    return result,meta


def check():
    t=np.array([0,1,2,4,5])*H1
    w=context(t,np.array([1,2,3,4,5]))
    np.testing.assert_array_equal(w[:,-4:],[[0,0,0,1],[0,0,1,2],[0,1,2,3],[0,0,0,4],[0,0,4,5]])
    x=np.arange(100,dtype=float).reshape(5,20)
    old=context(t,letters(x))
    x[-1,:]=-x[-1,:]
    np.testing.assert_array_equal(old[:-1],context(t,letters(x))[:-1])
    aa=np.array([[0,0,0,0,2,3,1,4],[0,0,0,0,1,2,3,4]])
    assert keys(aa,np.zeros(2,dtype=int),True)[4][0]==keys(aa,np.zeros(2,dtype=int),True)[4][1]
    assert keys(aa,np.zeros(2,dtype=int),False)[4][0]!=keys(aa,np.zeros(2,dtype=int),False)[4][1]
    f,m=update(np.array([1,1]),np.array([1,9]),np.array([1.,1.]),np.array([.5,.4]))
    np.testing.assert_array_equal(f,[34/66,.4])
    assert m==dict(words=1,found=1)


def summary(t,y,prior,pred):
    months,g=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}
    boot={}
    for k,p in pred.items():
        c=confusion(y,p,prior)
        blocks=np.array([c[g==i].sum(axis=0) for i in range(len(months))])
        boot[k]=ba(blocks[draws].sum(axis=1))
        score[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-y)**2)),
                      ci95=np.quantile(boot[k],[.025,.975]).tolist())
    comparisons=[("l4",b) for b in BASE]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,price,vol=read("H1",folder)
    j,k,has=cohort(ts,price,vol)
    allx=1e4*np.diff(np.log(price[j[:,None]+np.arange(-20,1)]),axis=1)
    word=context(ts[j]+H1,letters(allx))[has]
    t=ts[j[has]]+2*H1
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    hour=np.c_[fields(allx[has],4),clock(t-H1)[:,:4]]
    seq,bags=keys(word,t-H1,False),keys(word,t-H1,True)
    all_preds={k:[] for k in ("constant","hour","pure4","l1","l4","bag4","l8","bag8")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        anchor=ridge(hour[train],hour[score],y[train])
        ordered,stats=model(seq,train,score,y)
        bag,unordered_stats=model(bags,train,score,y)
        pp={"constant":np.full(score.sum(),prior),"hour":anchor,"pure4":ordered[4],
            **{"l"+str(i):.5*(anchor+ordered[i]) for i in (1,4,8)},
            **{"bag"+str(i):.5*(anchor+bag[i]) for i in (4,8)}}
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),last_training_label=int(t[train].max()),prior=prior,
                               order_stats=stats,bag_stats=unordered_stats)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["l4"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["l4_vs_"+name]>0 for name in BASE)
        and years["bag4"]>=4))
    proof=dict(t=t,y=y,prior=pri,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(folds=folds,pooled=pooled,protocol=PROTOCOL,source_sha256=SOURCE,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest(),
                  numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    for name,f in list(folds.items())+[("pooled",pooled)]:
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f.get("diagnostic",{}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.data,args.out)
