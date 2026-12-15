from pathlib import Path
import contextlib,hashlib,io,json,sys,runpy
import numpy as np
p=Path(sys.argv[1]);pin="6173c31f34a28d0fc799e86f8ffa12e27c5b15515e0ca83d90d572cae716f500"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
saved=sys.argv
try:
    sys.argv=[str(p),*saved[2:]]
    with contextlib.redirect_stdout(io.StringIO()):s=runpy.run_path(str(p))
finally:sys.argv=saved
t,o,y,q,p,A=s['t'],s['o'],s['y'],s['q'],s['p'],s['ok']
B=(q>p)==y
w=(o-np.datetime64('1970-01-05','D').astype(int))%7
months=o.astype('datetime64[D]').astype('datetime64[M]')
assert len(y)==1826 and sum(A)==244
def ba(k):return float((B[k&y].mean()+B[k&~y].mean())/2)
def stat(k):
    return dict(n=int(sum(k)),plus=int(sum(k&y)),minus=int(sum(k&~y)),ba=ba(k))
raw={};rng=np.random.default_rng(20261215)
for label,m in dict(active=A,fridays=w==4,friday_not_active=(w==4)&~A,
    prev_day=np.isin(o,o[A&(w==4)]-1),next_day=np.isin(o,o[A&(w==4)]+1),panel=np.ones(len(y),bool)).items():
    raw[label]=stat(m)
    _,g=np.unique(months[m],return_inverse=True)
    M=np.c_[np.bincount(g,weights=y[m]),np.bincount(g,weights=~y[m]),np.bincount(g,weights=y[m]&B[m]),np.bincount(g,weights=~y[m]&B[m])]
    J=np.random.default_rng(20261215).integers(len(M),size=(1200,len(M)));R=M[J].sum(1)
    good=(R[:,:2]>0).all(1);raw[label]['bootstrap_with_two_classes']=int(sum(good));R=R[good]
    raw[label]['ci']=np.quantile(.5*(R[:,2:]/R[:,:2]).sum(1),[.025,.975]).tolist()
Q=np.zeros((4096,4),int)
for mo in np.unique(months):
    for wd in range(7):
        a=np.flatnonzero((months==mo)&(w==wd));n=int(sum(A[a]))
        if not n:continue
        K=np.argpartition(rng.random((4096,len(a))),n-1,axis=1)[:,:n]
        j=a[K];Q[:,0]+=y[j].sum(1);Q[:,1]+=(~y[j]).sum(1)
        Q[:,2]+=(y[j]&B[j]).sum(1);Q[:,3]+=(~y[j]&B[j]).sum(1)
assert np.all(Q[:,:2].sum(1)==244)
Z=.5*(Q[:,2:]/Q[:,:2]).sum(1)
Y=o.astype('datetime64[D]').astype('datetime64[Y]').astype(int)+1970
assert np.isclose(ba(A),.6078933189655172)
annual={str(j):dict(active=stat(A&(Y==j)),fridays=stat((Y==j)&(w==4))) for j in np.unique(Y) if sum(A&(Y==j))}
print(json.dumps(dict(pin=pin,main=raw,active_weekdays=np.bincount(w[A],minlength=7).tolist(),annual=annual,
    null=[float(x) for x in np.quantile(Z,[.025,.5,.975])],null_p_ge=float(np.mean(Z>=ba(A))),null_draws=len(Z)),indent=2))
