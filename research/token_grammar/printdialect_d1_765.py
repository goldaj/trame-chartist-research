"""D1 choice of minute / five-minute roles by previous-day print density."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.rolebraid_d1_759 import fields,pack,check as check_role
from research.token_grammar.phasehandoff_d1_748 import daily_fields
PROTOCOL="ac1c315eae2af679f3148129a8ca97f2974dde8f"

def pick(group,values,y,both=True):
    ids=(0,1) if both else (0,)
    results=[];selection=[]
    for j in ids:
        mask=group==j if both else np.ones(len(group),bool)
        assert mask.sum()>=60
        er=np.mean((values[mask]-y[mask,None])**2,axis=0)
        results.append(dict(n=int(mask.sum()),brier=er.tolist()))
        selection.append(int(0 if er[0]<er[1] else 1))
    return selection,results

def check():
    check_role()
    group=np.repeat([0,1],500)
    y=np.ones(1000)
    x=np.array([[[.8,.4]]*500+[[.6,.9]]*500]).reshape(-1,2)
    assert pick(group,x,y)[0]==[0,1]
    assert pick(group,np.ones_like(x)*.5,y)[0]==[1,1]

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    x1,e1,valid1=fields(mt,mx,end,1);x5,e5,valid5=fields(mt,mx,end,5)
    _s,_a,_b,_c,_d,v=daily_fields(ht,hx,mt,mx,end)
    _u,_j,_k,_l,_m,oldvalid=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    mat=[pack(x1,e1),pack(x5,e5)]
    w=end[:,None]-np.arange(3)[None,:]*tr.DAY
    j=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    pref=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    rng=(pref[j[:,:-1]+1]-pref[j[:,1:]+1])/1440
    exact=(mt[j]==w).all(1)&(np.diff(j,axis=1)==-1440).all(1)
    good=exact&oo&v&oldvalid&valid1&valid5&(mat[0][:,0]>0)&(mat[1][:,0]>0)
    mid=stamp("2015-01-01");high=stamp("2017-01-01")
    train=good&(ts<mid-20*tr.DAY)
    val=good&(ts>=mid)&(ts<high-20*tr.DAY)
    full=good&(ts<high-20*tr.DAY)
    assert ts[train].max()<ts[val].min() and ts[val].max()<t.min()
    pivot=np.median(rng[train,0])
    state=rng[:,0]>pivot
    mu=yy[train].mean()
    iv=np.flatnonzero(val)
    standalone=np.column_stack([np.clip(mu+.5*fit(x,yy,train,iv),0,1) for x in mat])
    counts=np.bincount(state[iv].astype(int),minlength=2)
    if counts.min()<60:
        out.mkdir(parents=True,exist_ok=True)
        (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,fit=False,n_internal_state=counts.tolist(),
          n_exact_monitor=int(good[ii].sum())),sort_keys=True,indent=2)+"\n")
        return
    route,hist=pick(state[iv],standalone,yy[iv])
    universal,control=pick(state[iv],standalone,yy[iv],False)
    ev=good[ii];src=ii[ev]; rr=np.arange(ev.sum())
    dx=np.column_stack([fit(x,yy,full,src) for x in mat])
    pred={"base":q.copy()}
    route=np.array(route)
    primary=route[state[src].astype(int)]
    lag=route[(rng[src,1]>pivot).astype(int)]
    choices=dict(cross=dx[rr,primary],old_state=dx[rr,lag],equal=dx.mean(1),
                 minute=dx[:,0],coarse=dx[:,1],universal=dx[:,universal[0]])
    for k,d in choices.items():
        dest=pred[k]=q.copy()
        dest[ev]=np.clip(q[ev]+.5*d,0,1)
    def rel(v):
        g=(pred["cross"]>p)==y;h=(pred[v]>p)==y
        return dict(repairs=int((g&~h).sum()),degrades=int((~g&h).sum()),changes=int(((pred["cross"]>p)!=(pred[v]>p)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_train=int(train.sum()),n_internal=int(val.sum()),n_full=int(full.sum()),
      n_monitor=int(ev.sum()),route=route.tolist(),internal=hist,universal=universal[0],internal_global=control[0],
      cutoff_print_fraction=float(pivot),monitor_choices=np.bincount(primary,minlength=2).tolist(),route_vs_lag=int((primary!=lag).sum()),
      repairs={k:rel(k) for k in ("base","equal","universal","old_state")},matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pred.items()}),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=ev,**pred)

if __name__=="__main__":
    run(Path(sys.argv[1]))
