"""SYLLABLE: transition factorization and distinct next-token outcomes"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.suffix import letters,context,check as check_suffix

PROTOCOL="fdaee4a128a6f9f009dbc6887137d39af49e6b29"
BASE=("hour","symmetric","unigram")


def histograms(words):
    row=np.arange(len(words))
    count=np.zeros((len(words),81))
    uni=np.zeros((len(words),9))
    for k in range(words.shape[1]):
        a=words[:,k]-1
        good=a>=0
        uni[row[good],a[good]]+=1
        if k+1<words.shape[1]:
            b=words[:,k+1]-1
            keep=good&(b>=0)
            count[row[keep],9*a[keep]+b[keep]]+=1
    count/=np.maximum(1,count.sum(1,keepdims=True))
    uni/=np.maximum(1,uni.sum(1,keepdims=True))
    symmetric=(count.reshape(-1,9,9)+count.reshape(-1,9,9).transpose(0,2,1)).reshape(-1,81)*.5
    return count,symmetric,uni


def categorical(k_train,k_test,target,prior):
    counts=np.bincount(k_train*9+target,minlength=(max(k_train.max(initial=0),k_test.max(initial=0))+1)*9)
    n=counts.reshape(-1,9)[k_test]
    return (n+64*prior)/(n.sum(1,keepdims=True)+64)


def language(word,next_letter,train,score):
    y=next_letter[train]-1
    prior=np.bincount(y,minlength=9)+1
    p=np.repeat((prior/prior.sum())[None,:],score.sum(),axis=0)
    char=word[:,-1]
    markov=categorical(char[train],char[score],y,p)
    pair=10*word[:,-2]+char
    ordered=categorical(pair[train],pair[score],y,markov)
    ordered=np.where((word[score,-2]>0)[:,None],ordered,markov)
    return {"constant":p,"markov":markov,"bigram":ordered}


def token_stats(y,p):
    return {k:dict(n=len(y),top1=float(np.mean(a.argmax(1)==y)),
                        logloss=float(-np.log(a[np.arange(len(y)),y]).mean())) for k,a in p.items()}


def check():
    check_suffix()
    w=np.array([[1,2,3,2],[0,2,0,3]])
    o,s,u=histograms(w)
    assert np.isclose(o[0,1],1/3) and np.isclose(o[0,11],1/3) and np.isclose(o[0,19],1/3)
    assert not o[1].any()
    np.testing.assert_array_equal(histograms(w[:,::-1])[1],s)
    q=categorical(np.array([1,1]),np.array([1,2]),np.array([0,0]),np.full((2,9),1/9))
    np.testing.assert_allclose(q.sum(1),1.)
    np.testing.assert_allclose(q[0,0],(2+64/9)/66)
    np.testing.assert_allclose(q[1],1/9)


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
    comparisons=[("bigram",b) for b in BASE]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,price,vol=read("H1",folder)
    j,k,has=cohort(ts,price,vol)
    allx=1e4*np.diff(np.log(price[j[:,None]+np.arange(-20,1)]),axis=1)
    chars=letters(allx)
    origin=ts[j]+H1
    word=context(origin,chars)[has]
    t=origin[has]+H1
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    ij=np.minimum(np.searchsorted(origin,t),len(origin)-1)
    target=np.where(origin[ij]==t,chars[ij],0)
    hour=np.c_[fields(allx[has],4),clock(t-H1)[:,:4]]
    seq,sym,uni=histograms(word)
    features={"hour":hour,"bigram":np.c_[hour,seq],"symmetric":np.c_[hour,sym],"unigram":np.c_[hour,uni]}
    all_preds={k:[] for k in ("constant",*features)}
    all_token=[]
    all_target=[]
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in features.items():
            pp[name]=ridge(f[train],f[score],y[train])
        lt=score&(target>0)
        lp=language(word,target,train&(target>0),lt)
        classes=target[lt]-1
        all_token.append(lp)
        all_target.append(classes)
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),last_training_label=int(t[train].max()),prior=prior,
                               token_scores=token_stats(classes,lp))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["bigram"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["bigram_vs_"+name]>0 for name in BASE)
        and years["symmetric"]>=4))
    lt=np.concatenate(all_target)
    ls={k:np.concatenate([fold[k] for fold in all_token]) for k in all_token[0]}
    pooled["token_scores"]=token_stats(lt,ls)
    proof=dict(t=t,y=y,prior=pri,**pp,token_labels=lt,**{"language_"+k:v for k,v in ls.items()})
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
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f.get("diagnostic",{}),f["token_scores"])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.data,args.out)
