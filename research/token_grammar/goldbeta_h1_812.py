"""H1-812: causal beta-neutralized chart tokens; never a trade."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="a1f8be7ce2b65414c1d3adb75ac3e85b7fdac9ce"
def coef(b,g,shrink=1.2):
    b=np.clip(b,-.03,.03);g=np.clip(g,-.01,.01)
    b=b-b.mean();g=g-g.mean()
    return float(np.clip(np.dot(b,g)/max(1e-14,shrink*np.dot(g,g)),-3,3))
def check():
    x=np.arange(20)*.0001-.001
    np.testing.assert_allclose(coef(2*x,x,1),2,atol=1e-12)
    z=np.r_[x,4.];a=coef(2*z[:20],z[:20]);z[-1]=-8
    assert a==coef(2*z[:20],z[:20])
def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    grid=t[:,None]-3*tr.H1-np.arange(16,-1,-1)*tr.H1
    bt,bp,gt,gp,src=ref.build(root)
    b,bo,_=ref.on_grid(grid,bt,bp,0);g,go,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    old,oo,_=ref.on_grid(grid-7*tr.DAY,gt,gp,6*tr.H1)
    cut=(bo&go&oo).all(1);r=lambda z:z[:,-1]-z[:,-2]
    bx,gx,ox=map(r,[b,g,old])
    pred={k:q.copy() for k in ("base","cross","once","usd","shifted","separate")};mo=tr.month(t);adj=np.zeros(len(t),bool);coeff={};flips=0
    bxdesc=ref.desc(b); gdesc=ref.desc(g); fixed=ref.desc(b-g)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        ev=cut&(mo==m);train=cut&(t<start-20*tr.H1)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        beta=coef(bx[train],gx[train]);gamma=coef(bx[train],ox[train])
        coeff[str(m)]=dict(beta=beta,beta_lagged=gamma,training=int(train.sum()))
        r1=b-beta*g;flips+=int((np.sign(np.round(r(r1)[ev],12))!=np.sign(np.round(bx[ev],12))).sum())
        fs=dict(cross=ref.desc(r1),once=fixed,usd=bxdesc,shifted=ref.desc(b-gamma*old),separate=np.c_[bxdesc,gdesc])
        for k,v in fs.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.sum()==10041
    repairs={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,monthly_coeff=coeff,repairs=repairs,sign_flips=flips,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred),**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))
