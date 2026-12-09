"""D1-727: up-probability from a continuous, thick-tailed target."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import ndtr,stdtr
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="c73f8b63b2598c2606f0ad42fd25b887341462ed"
def check():
    np.testing.assert_array_equal(stdtr(5,np.zeros(4)/np.array([.5,1,1.5,2])),np.full(4,.5))
    assert stdtr(5,2)<ndtr(2)
def fit(t,y,p,q,r,x,ok):
    pred={k:q.copy() for k in ("base","cross","fixed","normal","direct")};adj=np.zeros(len(t),bool);mo=tr.month(t);factors=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        ev=ok&(mo==m);train=ok&(t<start-20*tr.DAY)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        fx=x[train];mu=fx.mean(0);sd=np.maximum(1.,fx.std(0));u=(fx-mu)/sd;v=(x[ev]-mu)/sd
        n=len(u);A=u.T@u/n+.1*np.eye(u.shape[1])
        rr=np.clip(r[train]/.04,-8,8);centre=rr.mean();theta=np.linalg.solve(A,u.T@(rr-centre)/n)
        e=rr-(centre+u@theta);s0=max(.01,float(np.sqrt(.6*np.mean(e**2))))
        f=np.log(abs(e)+.001);phi=np.linalg.solve(A,u.T@(f-f.mean())/n)
        sh=np.exp(np.clip(v@phi,np.log(.5),np.log(2.)));factors.extend(sh.tolist())
        c=centre+v@theta
        for kn,scores in (("normal",ndtr(c/s0)-ndtr(centre/s0)),("fixed",stdtr(5,c/s0)-stdtr(5,centre/s0)),
                          ("cross",stdtr(5,c/(s0*sh))-stdtr(5,centre/s0))):
            pred[kn][ev]=np.clip(q[ev]+.5*scores,0.,1.)
        pred["direct"][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any()
    rr={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()}
    descp=dict(n=int(adj.sum()),repairs=rr,scale_quantiles=np.quantile(factors,[0,.1,.5,.9,1]).tolist(),
       matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    return descp,adj,pred
def run(out):
    check();root=Path(".")
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-2*tr.DAY-np.arange(16,-1,-1)*tr.DAY
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0)
    future,fo,_=ref.on_grid(t[:,None]-np.array([tr.DAY,0]),ht,hx[:,3],0)
    r=np.diff(future,axis=1)[:,0];known=fo.all(1)
    assert known.all() and np.array_equal(r>0,y)
    args=(t,y,p,q,r)
    info,adj,pred=fit(*args,ref.desc(v),ok.all(1)&known)
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    same=(bok&gok).all(1)&known
    usd,ma,up=fit(*args,ref.desc(b),same);gold,ga,gp=fit(*args,ref.desc(b-g),same)
    np.testing.assert_array_equal(ma,ga)
    comparative=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in dict(base=q,cross=gp["cross"],usd=up["cross"],gold_direct=gp["direct"],usd_direct=up["direct"]).items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,native=info,usd=usd,gold=gold,comparative=comparative,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pred,
       **{"gold_"+k:v for k,v in gp.items()},**{"usd_"+k:v for k,v in up.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))
