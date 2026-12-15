import sys,hashlib
from pathlib import Path
import numpy as np,json
args=sys.argv.copy()
def read(path,h,pat,args0):
    q=Path(path).read_bytes().rstrip(b'\n')+b'\n'
    assert hashlib.sha256(q).hexdigest()==h
    sys.argv=args0
    d={};exec(compile(q.decode().split(pat,1)[0],path,'exec'),d);return d
V=read(args[5],'61f2e2ea25b07898fdc9fe0fb1aad13fcfdf285d6c36cd7fd7295ca75643b8c7','\ns=s[s.index("out=',args[:5])
F=read(args[7],'d144a9d13b8f5903d16f08d27f8114b971d2d7bc77de33641e1baf19559c5af0',"out={'n_train'",args[:4]+[args[6]])
for k in ('t','o','y','p','base'):np.testing.assert_equal(V[k],F[k])
def stats(y,B,C,R,Q):
    # C already contains repli base, R is retours sans funding
    assert np.all(~B|C)
    W=np.where(y,.5/sum(y),.5/sum(~y));assert abs(W.sum()-1)<1e-12
    d=~C&Q;u=d&~R
    return dict(base_oracle=float(W[C].sum()),endpoint_oracle=float(W[C|Q].sum()),new_repairs=int(sum(d)),new_repairs_mass=float(W[d].sum()),
      only_after_returns=int(sum(u)),only_after_returns_mass=float(W[u].sum()),new_flip_harms=int(sum(B&~Q)))
mock=np.array([True,False,True,False]);w=np.array([True,False,False,False])
x=stats(mock,w,w,np.array([True,True,False,False]),np.array([True,True,False,True]))
assert x['new_repairs']==2 and x['only_after_returns']==1
O={}
for a,b in [(1609459200,1625097600),(1625097600,1640995200)]:
    m=(V['o']>=a)&(V['o']<b);p=V['p'][m];y=V['y'][m]
    dec=lambda q:q[m]>p
    B=dec(V['base'])
    M=np.stack([dec(v) for v in V['arms'].values()],axis=1)
    C=(M==y[:,None]).any(1)
    R=dec(F['arms']['returns'])==y
    assert np.all(F['arms']['innovation'][~F['ok']]==F['base'][~F['ok']])
    W=np.where(y,.5/sum(y),.5/sum(~y))
    O[a]=dict(n=int(sum(m)),qualified=int(sum(m&V['ok']&F['ok'])),base_ba=float(W[B==y].sum()),
       menu_unique=int(len(np.unique(M.T,axis=0))),arms={k:stats(y,B==y,C,R,dec(F['arms'][k])==y) for k in ('returns','innovation','lag')})
print(json.dumps(O,indent=2))
