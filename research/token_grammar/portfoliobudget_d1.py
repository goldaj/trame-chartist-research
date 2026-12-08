"""D1-635: seal portfolio using only internal pre-2017 predictions."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import oofseed_d1 as seed
from research.token_grammar.wickchoir import read,summary
PROTOCOL="9d62a6cee1a67f2fe1e95eb451972e568cac2363"
OOF="377ba0fbc72671c4b92cbdf3a108433b95abcf745dcd1ee5fd2ae2fa422f6624"
KEYS=("block","ranks","typed","volume")
def rank(y,p,arms):
    assert set(arms)==set(KEYS)
    rows=[]
    for a in list(combinations(KEYS,1))+list(combinations(KEYS,2)):
        q=np.clip(np.mean([arms[k] for k in a],axis=0),1e-6,1-1e-6)
        loss=-np.mean(y*np.log(q)+(1-y)*np.log1p(-q))
        agr=float(((arms[a[0]]>p)==(arms[a[-1]]>p)).mean()) if len(a)==2 else 0
        rows.append(dict(keys=a,loss=float(loss),agree=agr,penalized=float(loss+.0005*(len(a)+agr))))
    best=lambda key:min(rows,key=lambda a:(a[key],a["keys"]))["keys"]
    return dict(penalized=best("penalized"),unpenalized=best("loss"),scores=rows)
def seal(out):
    f=Path("daily634/a/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==OOF
    with np.load(f,allow_pickle=False) as a:
        t=a["t_train"];assert len(t)==1402 and t.max()<seed.LIMIT and np.all(np.diff(t)>0)
        s=rank(a["y_train"],a["prior_train"],{k:a[k] for k in KEYS})
    w=out/"selection.json";w.write_text(json.dumps(s,sort_keys=True,indent=2)+"\n")
    return s,sha256(w.read_bytes()).hexdigest()
def check():
    y=np.array([0,1,1,0]);p=np.full(4,.5)
    d=dict(ranks=np.where(y,.8,.2),block=np.full(4,.5),typed=np.full(4,.5),volume=np.full(4,.5))
    s=rank(y,p,d);assert s["penalized"]==s["unpenalized"]==("ranks",)
def run(out):
    check();out.mkdir(parents=True,exist_ok=True)
    choice,choicehash=seal(out)
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    target,y,prior,twin=(dt[k] for k in ("t","y","prior","additive"))
    assert len(target)==1826 and target.min()>=seed.LIMIT and target.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    ends=np.flatnonzero((ht%tr.DAY==0)&(np.arange(len(ht))>=23));ix=ends[:,None]-np.arange(23,-1,-1)
    ok=(ht[ix]==ht[ends,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    t,z,f=seed.generate(ht[ends[ok]],hx[ix[ok]],tr.END)
    trn=t<seed.LIMIT-20*tr.DAY
    take=np.searchsorted(t,target);take=np.minimum(take,len(t)-1);adj=t[take]==target
    ev=np.zeros(len(t),bool);ev[take[adj]]=True
    assert trn.sum()>=365 and np.array_equal(t[ev],target[adj]) and np.array_equal(z[ev],y[adj])
    raw={k:seed.estimate(f[k],z,trn,ev) for k in KEYS}
    p=prior.copy();p[adj]=z[trn].mean()
    # Comparable decision agreement uses each model's own threshold; probabilities stay unshifted.
    pred=dict(base=twin.copy())
    raw_members={"+".join(q):np.mean([raw[k] for k in q],axis=0) for q in combinations(KEYS,len(choice["penalized"]))}
    xs={"cross":raw_members["+".join(choice["penalized"])],
        "unpenalized":np.mean([raw[k] for k in choice["unpenalized"]],axis=0),
        "equal":np.mean(list(raw.values()),axis=0),"ranks":raw["ranks"],**{"pool:"+k:v for k,v in raw_members.items()}}
    for k,v in xs.items():
        w=twin.copy();w[adj]=v;pred[k]=w
    # Summary helper takes a single row-wise threshold. Passing mapped decisions at 0/1
    # permits a paired BA bootstrap; Brier is independently restored from actual probabilities.
    dec={k:np.where(v>(prior if k=="base" else p),1.,0.) for k,v in pred.items()}
    est=summary(target,y,np.full(len(target),.5),dec)
    for k,v in pred.items():est["scores"][k]["brier"]=float(np.square(v-y).mean())
    pool=np.array([v["ba"] for k,v in est["scores"].items() if k.startswith("pool:")])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      oof_archive_sha256=OOF,selection_sha256=choicehash,h1_sha256=tr.SOURCE,reference_sha256=ref,
      adjustable=int(adj.sum()),fit_size=int(trn.sum()),fit_last=str(np.datetime64(int(t[trn].max()),"s")),
      same_cardinality_ba_mean=float(pool.mean()),same_cardinality_ba_bounds=[float(pool.min()),float(pool.max())],pooled=est)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=target,y=y,prior=prior,priors_frozen=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
