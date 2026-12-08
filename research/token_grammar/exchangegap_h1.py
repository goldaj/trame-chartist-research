"""H1-523: estimate the quote bridge using the past only."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic import quotetriad_h1_242 as qt,pegstress_h1_238 as peg
PROTOCOL="4e5a841345477b408425e12b7a32a7a28fdb888a"
def channel(o,bit,bn,stable):
    want=o[:,None]-np.arange(10,0,-1)*tr.H1
    a,b,c=(qt.exact(v,want) for v in (bit,bn,stable))
    ok=np.isfinite(a+b+c).all(1)&((a>0)&(b>0)&(c>0)).all(1)
    a,b,c=[np.where(ok[:,None],v,1.) for v in (a,b,c)]
    x=np.diff(np.log(b/a),axis=1);g=np.diff(np.log(c),axis=1)
    return x[:,1:],g[:,1:],g[:,:-1],ok
def beta(x,g):
    a=x-x.mean();b=g-g.mean();v=b@b
    return float((a@b)/v) if v>0 else 0.
def glyph(x):
    return np.c_[np.tanh(100*x[:,-1]),np.tanh(100*x[:,-4:].sum(1)),
                 x.sum(1)/np.maximum(abs(x).sum(1),1e-14)]
def check():
    t=np.arange(80)*tr.H1;o=t[[60]]
    a={k:10. for k in t};s={k:np.exp(np.sin(k/tr.H1)*.001) for k in t};b={k:10*s[k]**2 for k in t}
    x,g,l,ok=channel(o,a,b,s);assert ok.all() and abs(beta(x[0],g[0])-2)<1e-11
    np.testing.assert_allclose(x,2*g,atol=1e-12);assert beta(x[0],np.zeros(8))==0
    b[o[0]]=99
    np.testing.assert_allclose((x,g,l),channel(o,{k:v*27 for k,v in a.items()},b,s)[:3],atol=1e-13)
    del s[o[0]-3*tr.H1];assert not channel(o,a,b,s)[3].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,g,l,ok=channel(t-tr.H1,dict(zip(ht,hx[:,3])),qt.binance_source(Path(".")),peg.source(Path(".")))
    arms=("cross","uncorrected","unit","lag")
    pred={k:q.copy() for k in ("base",*arms)};adj=np.zeros(len(t),bool);mo=tr.month(t);betas={}
    loss={k:0. for k in arms}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev;b=beta(x[train,-1],g[train,-1]);betas[str(d)]=b
        for kn,z in (("cross",x-b*g),("uncorrected",x),("unit",x-g),("lag",x-b*l)):
            loss[kn]+=float((z[ev,-1]**2).sum())
            pred[kn][ev]=tr.fit(glyph(z),q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      btc_manifest=qt.BTC_PIN,stable_manifest=peg.PIN,beta_by_month=betas,
      ms_one_hour_gap={k:v/int(adj.sum()) for k,v in loss.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
