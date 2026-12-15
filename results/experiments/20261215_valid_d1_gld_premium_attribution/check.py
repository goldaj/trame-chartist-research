from pathlib import Path
import contextlib,hashlib,io,json,sys,runpy
import numpy as np
p=Path(sys.argv[1]);pin="114baae8b07b849fa6db911037365293588c25cbbb3e0c81967f5027151b552c"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
old=sys.argv
try:
    sys.argv=[str(p),*old[2:]]
    with contextlib.redirect_stdout(io.StringIO()):s=runpy.run_path(str(p))
finally:sys.argv=old
G=s['G'];t,y,p,q,X,Y,ok=[G[k] for k in ('t','y','p','q','X','Y','ok')]
base=q>p;K=base==y
prior_menu=s['U']|s['C']['close_age']
left=~K&~prior_menu
R={k:q.copy() for k in ('close_age','reweighted_common','premium_no_reweight','complete','no_rank','no_level_delta')}
components=np.full((len(y),4),np.nan)
def solve(F,tr,ev):
    A=F[tr];mu=A.mean(0);sd=np.maximum(1,A.std(0));u=(A-mu)/sd;v=(F[ev]-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[tr]-q[tr])/len(u))
    return .5*v*f
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*86400);ev=ok&(Y==yr)
    if sum(tr)<90 or not np.any(ev):continue
    a=solve(X[:,:2],tr,ev).sum(1)
    f=solve(X[:,:5],tr,ev)
    w=f[:,:2].sum(1)
    l=f[:,2:4].sum(1);r=f[:,4]
    b={'close_age':a,'reweighted_common':w,'premium_no_reweight':a+l+r,
       'complete':f.sum(1),'no_rank':w+l,'no_level_delta':w+r}
    for k,j in b.items():R[k][ev]=np.clip(q[ev]+j,0,1)
    components[ev]=np.c_[w-a,f[:,2:]]
np.testing.assert_allclose(R['complete'],G['P']['premium'],rtol=0,atol=1e-14)
np.testing.assert_allclose(R['close_age'],G['P']['close_age'],rtol=0,atol=1e-14)
H={k:(v>p)==y for k,v in R.items()}
novel=left&H['complete'];assert sum(novel)==43
re=H['reweighted_common'];pure=H['premium_no_reweight']
causes=dict(weight_only=int(sum(novel&re&~pure)),prime_only=int(sum(novel&pure&~re)),
  both_sufficient=int(sum(novel&pure&re)),neither_alone=int(sum(novel&~pure&~re)),
  fail_without_rank=int(sum(novel&~H['no_rank'])),fail_without_level_delta=int(sum(novel&~H['no_level_delta'])))
def ba(v):return float((v[y].mean()+v[~y].mean())/2)
stats={k:dict(ba=ba(h),brier=float(np.square(R[k]-y).mean()),coverage=int(sum(h&left)),
        retained_of_43=int(sum(h&novel)),harm=int(sum(~h&K))) for k,h in H.items()}
print(json.dumps(dict(n=len(y),source_pin=pin,causes=causes,mean_abs_probability_pp=(100*np.nanmean(abs(components),axis=0)).tolist(),
 maximum_abs_probability_pp=(100*np.nanmax(abs(components),axis=0)).tolist(),scores=stats),indent=2))
