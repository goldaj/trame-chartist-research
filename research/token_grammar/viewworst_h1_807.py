"""H1-807: minimax per origin instead of per training era."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.venueinvariant_h1_801 import fit
from research.token_grammar.wickchoir import read,summary
PROTOCOL="f0dba16d10b49f4efb94d0006ea1dbbdd2f8d41a"
TEMP=.005
def objective(w,a,b,r):
    e,f=a@w-r,b@w-r;g,h=e**2/TEMP,f**2/TEMP
    j=np.logaddexp(g,h);s=np.exp(g-j)
    return TEMP*np.mean(j-np.log(2.))+.1*(w@w),2*((a.T@(s*e)+b.T@((1-s)*f))/len(a)+.1*w)
def worst(a,b,r):
    if np.array_equal(a,b):return fit(a,b,r,True),0
    q=minimize(objective,fit(a,b,r,weight=1),args=(a,b,r),jac=True,method="L-BFGS-B",
       options=dict(maxiter=60,ftol=1e-12,gtol=1e-7))
    assert q.success,q.message
    return q.x,int(q.nit)
def check():
    a=np.linspace(-.75,.9,45).reshape(15,3);b=np.sin(a);r=np.cos(a[:,0])-.5;w=np.ones(3)*.07
    val,grad=objective(w,a,b,r)
    dd=np.eye(3)*1e-6
    est=np.array([(objective(w+v,a,b,r)[0]-objective(w-v,a,b,r)[0])/2e-6 for v in dd])
    np.testing.assert_allclose(grad,est,rtol=1e-6)
    np.testing.assert_allclose(worst(a,a,r)[0],fit(a,a,r,True),atol=1e-12)
    z=np.ones((1,1))
    assert objective(np.array([1.]),z,-z,np.zeros(1))[0]>1
def run_pair(t,y,p,q,a,b,ok):
    pred={k:q.copy() for k in ("base","cross","augment","penalty","single")}
    alt={k:v.copy() for k,v in pred.items()};adj=np.zeros(len(t),bool);mo=tr.month(t);iters=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        ev=ok&(mo==m);train=ok&(t<start-20*tr.H1)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        mid=(a[train]+b[train])*.5; mu=mid.mean(0);sd=np.maximum(1.,mid.std(0))
        aa,bb=(a[train]-mu)/sd,(b[train]-mu)/sd
        av,bv=(a[ev]-mu)/sd,(b[ev]-mu)/sd
        rr=y[train]-q[train]
        ww,i=worst(aa,bb,rr);iters.append(i)
        for k,w in (("cross",ww),("augment",fit(aa,bb,rr,weight=1)),("penalty",fit(aa,bb,rr,weight=4)),("single",fit(aa,bb,rr,True))):
            pred[k][ev]=np.clip(q[ev]+.5*(av@w),0,1)
            alt[k][ev]=np.clip(q[ev]+.5*(bv@w),0,1)
    assert adj.any()
    runstats={k:dict(worst_brier=float(np.maximum((v[adj]-y[adj])**2,(alt[k][adj]-y[adj])**2).mean()),
       diff=float(abs(v[adj]-alt[k][adj]).mean()),
       repairs=int(np.sum(((v>p)==y)&((q>p)!=y))),harms=int(np.sum(((v>p)!=y)&((q>p)==y)))) for k,v in pred.items()}
    result=dict(stats=runstats,iterations=iters,eligible=int(ok.sum()),n=int(adj.sum()),
       matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    return result,adj,pred
def run(out):
    check();root=Path(".")
    dt,baseline=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-3*tr.H1-np.arange(16,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0)
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    _old,lok,_=ref.on_grid(grid-7*tr.DAY,gt,gp,6*tr.H1)
    u=ref.desc(b);r,a,k=run_pair(t,y,p,q,ref.desc(v),u,(ok&bok).all(1))
    gr,ga,gk=run_pair(t,y,p,q,u,ref.desc(b-g),(bok&gok&lok).all(1))
    assert gr["n"]==10041
    res=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),temperature=TEMP,
       h1_sha256=tr.SOURCE,reference_sha256=baseline,venue=r,gold=gr,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(res,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,venue_adjustable=a,gold_adjustable=ga,**k,**{"gold_"+n:v for n,v in gk.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))
