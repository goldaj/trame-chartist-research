import os,sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='77edf5b8d1c4d6fe1f808f6ac9c91d60ba6dde65b9c43947930b4304e6235e60'
s=raw.decode()
i=s.index('dt,px=daily');j=s.index("O={'train'")
s=s[:i]+"""
def pack(K,P,candidate,step):
    global D
    prev=D;D=step
    try:
        o=K[candidate];t=K[candidate+1];y=P[candidate+1]>P[candidate]
        F=[token(u,K,P) for u in o];ok=np.array([v is not None for v in F])
        X=np.array([v if v is not None else np.zeros(17) for v in F])
        tr=ok&(o>=1483228800)&(t<1577836800)
        return tr,ok,t,o,y,X
    finally:
        D=prev
dt,px=daily(ht-H,hx[:,3]);q=cohort(dt)
datasets['BTC_D1']=pack(dt,px[:,-1],q,86400)
q=np.flatnonzero(np.diff(ht)==3600)
datasets['BTC_H1']=pack(ht,hx[:,3],q,3600)
tr,ok,t,o,y,X=datasets['BTC_H1'];assert tr.sum()>26000
assert hashlib.sha256(twin.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(twin);J=np.searchsorted(t,j['t'])
assert np.array_equal(t[J],j['t']) and np.array_equal(y[J],j['y']) and np.array_equal(o[J],t[J]-3600)
b=j['cut'];p=j['prior']
origins=o[J];years=origins.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
assert np.all(ok[J][years>=2020])
A={'CUT':b};D0={'CUT':p}
macro=[k for k in datasets if not k.startswith('BTC')]
for n,names in [('own',['BTC_H1']),('btc_daily',['BTC_D1']),('others',macro),('pooled',macro+['BTC_H1'])]:
    for k,cols in [('base',list(range(5))),('word',list(range(11)))]:
        f=fit(names,cols,X[J]);A[n+'_'+k]=f;D0[n+'_'+k]=.5
        A[n+'_'+k+'_overlay']=expit(logit(np.clip(b,1e-9,1-1e-9))+.25*logit(np.clip(f,1e-9,1-1e-9)));D0[n+'_'+k+'_overlay']=p
"""+s[j:]
exec(compile(s,str(src),'exec'))
