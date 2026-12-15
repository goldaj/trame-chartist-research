import sys,hashlib
from pathlib import Path
import numpy as np,json
args=sys.argv.copy()
def load(path,h,argv,transform):
    raw=Path(path).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
    sys.argv=argv.copy();d={};exec(compile(transform(raw.decode()),path,'exec'),d);return d
V=load(args[5],'61f2e2ea25b07898fdc9fe0fb1aad13fcfdf285d6c36cd7fd7295ca75643b8c7',args[:5],lambda s:s.split('\ns=s[s.index("out=',1)[0])
F=load(args[6],'a9ce983dbe0366f6e9428ab15df91d114395d7d6150b5cf5e96264a2455c2fd1',args[:1]+[args[7]]+args[1:4],lambda s:s.replace("exec(compile(q,str(src),'exec'))","exec(compile(q.split(\"out={'n_train'\",1)[0],str(src),'exec'))"))
for k in ('t','o','y','p','base'):np.testing.assert_equal(V[k],F[k])
assert V['t'].max()<1640995200 and set(F['arms'])=={'TWIN','returns','prefix','confirmation','matched'}
O={}
for yr in (2020,2021):
    m=V['years']==yr;p=V['p'][m];y=V['y'][m]
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    Q=np.array([v[m]>p for v in V['arms'].values()]);Q=np.unique(Q,axis=0)
    old=(Q==y).any(0);assert np.all(old|((V['base'][m]>p)!=y))
    hit={k:(z[m]>p)==y for k,z in F['arms'].items()}
    ctrl=old|hit['returns'];a={}
    for k in ('prefix','confirmation','matched','union'):
        v=(hit['prefix']|hit['confirmation']) if k=='union' else hit[k]
        good=v&~ctrl
        a[k]=dict(causal=float(w@v) if k!='union' else None,after_menu=int(sum(v&~old)),after_returns=int(sum(good)),
                  by_class=[int(sum(good&~y)),int(sum(good&y))],oracle=float(w@(v|ctrl)))
    O[yr]=dict(n=int(sum(m)),menu=int(len(Q)),base=float(w@hit['TWIN']),old_oracle=float(w@old),after_returns=float(w@ctrl),arms=a)
print(json.dumps(O,indent=2))
