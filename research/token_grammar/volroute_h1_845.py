"""Two candidate parsers, strictly pre-2017 routing validation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar import seamledger_h1_843 as a
from research.token_grammar import momentseam_h1_841 as b
PROTOCOL="976e1c0fa4a7a8cf90c746daf9cdeccdf4adaf8a"

def pick(group,values,y,both=True):
    ids=(0,1) if both else (0,)
    results=[];selection=[]
    for j in ids:
        mask=group==j if both else np.ones(len(group),bool)
        assert mask.sum()>=500
        er=np.mean((values[mask]-y[mask,None])**2,axis=0)
        results.append(dict(n=int(mask.sum()),brier=er.tolist()))
        selection.append(int(er.argmin()))
    return selection,results

def check():
    a.check();b.check()
    group=np.repeat([0,1],500)
    y=np.ones(1000)
    x=np.array([[[.8,.4]]*500+[[.6,.9]]*500]).reshape(-1,2)
    assert pick(group,x,y)[0]==[0,1]
    assert pick(group,np.ones_like(x)*.5,y)[0]==[0,0]

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    aa,va=a.make(mt,mx,end);bb,vb=b.make(mt,mx,end)
    mat=[aa["full"],bb["full"]]
    past=end[:,None]-np.arange(1,3)*tr.H1
    z=np.minimum(np.searchsorted(ht,past),len(ht)-1)
    rng=np.log(hx[z,1])-np.log(hx[z,2])
    good=(ht[z]==past).all(1)&oo&va&vb&(mat[0][:,0]>0)&(mat[1][:,0]>0)
    mid=stamp("2015-01-01");high=stamp("2017-01-01")
    train=good&(ts<mid-20*tr.H1)
    val=good&(ts>=mid)&(ts<high-20*tr.H1)
    full=good&(ts<high-20*tr.H1)
    assert ts[train].max()<ts[val].min() and ts[val].max()<t.min()
    pivot=np.median(rng[train,0])
    state=rng[:,0]>pivot
    mu=yy[train].mean()
    iv=np.flatnonzero(val)
    standalone=np.column_stack([np.clip(mu+.5*fit(x,yy,train,iv),0,1) for x in mat])
    route,hist=pick(state[iv],standalone,yy[iv])
    universal,control=pick(state[iv],standalone,yy[iv],False)
    ev=good[ii];src=ii[ev]; rr=np.arange(ev.sum())
    dx=np.column_stack([fit(x,yy,full,src) for x in mat])
    pred={"base":q.copy()}
    route=np.array(route)
    primary=route[state[src].astype(int)]
    lag=route[(rng[src,1]>pivot).astype(int)]
    choices=dict(cross=dx[rr,primary],old_state=dx[rr,lag],equal=dx.mean(1),
                 seam=dx[:,0],moment=dx[:,1],universal=dx[:,universal[0]])
    for k,d in choices.items():
        dest=pred[k]=q.copy()
        dest[ev]=np.clip(q[ev]+.5*d,0,1)
    def rel(v):
        g=(pred["cross"]>p)==y;h=(pred[v]>p)==y
        return dict(repairs=int((g&~h).sum()),degrades=int((~g&h).sum()),changes=int(((pred["cross"]>p)!=(pred[v]>p)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_train=int(train.sum()),n_internal=int(val.sum()),n_full=int(full.sum()),
      n_monitor=int(ev.sum()),route=route.tolist(),internal=hist,universal=universal[0],internal_global=control[0],
      cutoff_log_range=float(pivot),monitor_choices=np.bincount(primary,minlength=2).tolist(),route_vs_lag=int((primary!=lag).sum()),
      repairs={k:rel(k) for k in ("base","equal","universal","old_state")},matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pred.items()}),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=ev,**pred)

if __name__=="__main__":
    run(Path(sys.argv[1]))
