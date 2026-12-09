"""H1-757: weight base forecasts by strictly internal error covariance."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import oofseed_h1 as seed
from research.token_grammar.wickchoir import read,summary
PROTOCOL="e1956e27dd1befc2a9b71845fd34632101f4e1fe"
OOF="3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e"
KEYS=("block","ranks","typed","volume")
def weights(g):
    g=g+.001*np.eye(len(g));best=(np.inf,None)
    for k in range(1,len(g)+1):
        for face in combinations(range(len(g)),k):
            i=list(face);z=np.linalg.solve(g[np.ix_(i,i)],np.ones(k));z/=z.sum()
            if np.min(z)<-1e-12:continue
            w=np.zeros(len(g));w[i]=np.maximum(z,0);w/=sum(w)
            obj=w@g@w
            if obj<best[0]:best=obj,w
    assert np.isclose(best[1].sum(),1)
    return best[1]
def seal(out):
    f=Path("exotic719/a/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==OOF
    with np.load(f,allow_pickle=False) as a:
        t=a["t_train"];assert len(t)==34320 and t.max()<seed.LIMIT and np.all(np.diff(t)>0)
        e=np.column_stack([a[k]-a["y_train"] for k in KEYS])
    g=e.T@e/len(e)
    w=dict(cross=weights(g),diagonal=weights(np.diag(np.diag(g))),equal=np.full(4,.25),ranks=np.array([0,1,0,0]))
    s=dict(keys=KEYS,gram=g.tolist(),weights={k:v.tolist() for k,v in w.items()},
      oof_brier={k:float(v@g@v) for k,v in w.items()},effective={k:float(1/sum(v**2)) for k,v in w.items()})
    f=out/"selection.json";f.write_text(json.dumps(s,sort_keys=True,indent=2)+"\n")
    return w,sha256(f.read_bytes()).hexdigest()
def check():
    np.testing.assert_allclose(weights(np.eye(4)),.25)
    w=weights(np.diag([0.,1.,1.,1.]));assert w[0]>.99 and np.all(w>=0)
def run(out):
    check();out.mkdir(parents=True,exist_ok=True)
    choice,choicehash=seal(out)
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    target,y,prior,cut=(dt[k] for k in ("t","y","prior","cut"))
    assert len(target)==43800 and target.min()>=seed.LIMIT and target.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    t,z,f=seed.generate(ht,hx,tr.END)
    trn=t<seed.LIMIT-20*tr.H1
    take=np.searchsorted(t,target);take=np.minimum(take,len(t)-1);adj=t[take]==target
    ev=np.zeros(len(t),bool);ev[take[adj]]=True
    assert trn.sum()>=8760 and np.array_equal(t[ev],target[adj]) and np.array_equal(z[ev],y[adj])
    raw={k:seed.estimate(f[k],z,trn,ev) for k in KEYS}
    p=prior.copy();p[adj]=z[trn].mean()
    # Comparable decision agreement uses each model's own threshold; probabilities stay unshifted.
    pred=dict(base=cut.copy())
    m=np.column_stack([raw[k] for k in KEYS]);xs={k:m@v for k,v in choice.items()}
    for k,v in xs.items():
        w=cut.copy();w[adj]=v;pred[k]=w
    # Summary helper takes a single row-wise threshold. Passing mapped decisions at 0/1
    # permits a paired BA bootstrap; Brier is independently restored from actual probabilities.
    dec={k:np.where(v>(prior if k=="base" else p),1.,0.) for k,v in pred.items()}
    est=summary(target,y,np.full(len(target),.5),dec)
    for k,v in pred.items():est["scores"][k]["brier"]=float(np.square(v-y).mean())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      oof_archive_sha256=OOF,selection_sha256=choicehash,h1_sha256=tr.SOURCE,reference_sha256=ref,
      adjustable=int(adj.sum()),fit_size=int(trn.sum()),fit_last=str(np.datetime64(int(t[trn].max()),"s")),
      repairs_harms={k:[int(np.sum((v==y)&(dec["base"]!=y))),int(np.sum((v!=y)&(dec["base"]==y)))] for k,v in dec.items()},pooled=est)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=target,y=y,prior=prior,priors_frozen=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

