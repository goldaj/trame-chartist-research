import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
s=raw.decode()
assert "5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1" in s
pre=s[:s.index('\nout={}')]
exec(compile(pre,str(src),'exec'))
M0={}
windows=[('2005','2009'),('2010','2014'),('2015','2019')]
for lo,hi in windows:
    M0[lo]=np.flatnonzero((o>=np.datetime64(lo))&(t<np.datetime64(hi)))
n=min(map(len,M0.values()))
R0={}
W0=(o>=np.datetime64('2019'))&(t<np.datetime64('2022'))
assert W0.sum()==756
A={}
for lo,_ in windows:
    tr=np.zeros(len(y),bool);tr[M0[lo][-n:]]=True
    assert t[tr].max()<o[W0].min()
    V=R[:,-8:];W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[tr]))))
    Z=np.array([process(w) for w in W.tolist()])
    base=fit(U,tr)
    arms=dict(base=base,strict=fit(np.c_[U,Z[:,0,0]],tr),first=fit(np.c_[U,Z[:,1,0]],tr))
    A[lo]=arms
    R0[lo]=dict(train=int(tr.sum()),start=str(o[tr].min()),end=str(t[tr].max()),
        arms={k:score(W0,v,base>.5) for k,v in arms.items()})
months=np.unique(M[W0]);C=[np.flatnonzero(W0&(M==q)) for q in months]
rng=np.random.default_rng(42);idx=rng.integers(len(C),size=(4096,len(C)))
S=np.stack([np.bincount(y[c].astype(int),minlength=2) for c in C])
den=S[idx].sum(1)
def bs(p):
    u=(p>.5)==y
    v=np.stack([np.bincount(y[c][u[c]].astype(int),minlength=2) for c in C])
    return 100*(v[idx].sum(1)/den).mean(1)
B={}
for k in ("base","strict","first"):
    for older in ('2005','2010'):
        B[older+'_minus_2015_'+k]=np.quantile(bs(A[older][k])-bs(A['2015'][k]),[.025,.975]).tolist()
print(json.dumps(dict(pre2022_rows=len(days),sessions=len(sessions),n_train=n,benchmark='sponsor-close',results=R0,contrasts_pp=B),indent=2))
