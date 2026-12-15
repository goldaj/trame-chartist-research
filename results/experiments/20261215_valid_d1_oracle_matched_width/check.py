import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(5)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='61f2e2ea25b07898fdc9fe0fb1aad13fcfdf285d6c36cd7fd7295ca75643b8c7'
exec(compile(src.decode().split('\ns=s[s.index("out=',1)[0],"depth/pinned","exec"))
from itertools import combinations
names=[k for k in arms if k!='TWIN'];assert len(names)==9
A={k:[] for k in ('all','same_capacity','same_train','balanced')}
for g in combinations(names,3):
    q=[k.rsplit('_',1) for k in g]
    a=len({k for k,_ in q});b=len({k for _,k in q})
    D=[]
    for yr in (2020,2021):
        m=years==yr;p0=p[m];Y=y[m];B=base[m]>p0
        W=np.where(Y,.5/sum(Y),.5/sum(~Y))
        Q=np.stack([arms[z][m]>p0 for z in g],axis=1)
        assert np.unique(Q.T,axis=0).shape[0]==3
        h=(B==Y)|(Q==Y[:,None]).any(1);v=Q.sum(1)>=2
        D.append((float(W[h].sum()),float(W[v==Y].sum())))
    A['all'].append(D)
    if a==1:A['same_train'].append(D)
    if b==1:A['same_capacity'].append(D)
    if a==b==3:A['balanced'].append(D)
assert [len(v) for v in A.values()]==[84,3,3,6]
O={}
for k,v in A.items():
    X=np.asarray(v)
    O[k]=dict(n=len(v),both60=int(np.sum((X[:,:,0]>=.60).all(1))),oracle=np.quantile(X[:,:,0],[0,.5,1.],axis=0).tolist(),
              vote=np.quantile(X[:,:,1],[0,.5,1.],axis=0).tolist())
print(json.dumps(O,indent=2))
