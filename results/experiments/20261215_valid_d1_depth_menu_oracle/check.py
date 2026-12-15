import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(5)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='61f2e2ea25b07898fdc9fe0fb1aad13fcfdf285d6c36cd7fd7295ca75643b8c7'
exec(compile(src.decode().split('\ns=s[s.index("out=',1)[0],"depth/pinned","exec"))
def distinct(q):
    _,i=np.unique(q.T,axis=0,return_index=True)
    return q[:,sorted(i)]
def power(b,y,Q):
    # anchored to b even for votes
    Q=distinct(Q)
    h=b==y
    w=np.where(y,.5/sum(y),.5/sum(~y));assert abs(w.sum()-1)<1e-12
    a=Q==y[:,None];c=a.sum(1)
    vote=np.where(Q.sum(1)*2==Q.shape[1],b,Q.sum(1)*2>Q.shape[1])
    return dict(unique_experts=Q.shape[1],distinct_from_base=int(np.sum(np.any(Q!=b[:,None],axis=1))),
                oracle=float(w[h|a.any(1)].sum()),majority=float(w[vote==y].sum()),
                repairs_histogram=np.bincount(c[~h],minlength=Q.shape[1]+1).tolist(),
                fix=int(sum(~h&(vote==y))),harm=int(sum(h&(vote!=y))))
f=np.array([True,False,True,False]);g=np.array([True,False,False,True]);q=np.stack([g,g],axis=1)
assert power(f,g,q)['unique_experts']==1 and power(f,g,q)['oracle']==1
out={}
names=[k for k in arms if k!='TWIN']
for yr in (2020,2021):
    m=years==yr;Y=y[m];B=base[m]>p[m]
    groups={'logistic':[k for k in names if k.endswith('_0')],
            'trees':[k for k in names if not k.endswith('_0')],
            'depth20':[k for k in names if k.endswith('_20')],
            'depth80':[k for k in names if k.endswith('_80')],
            '2018':[k for k in names if k.startswith('2018-2018')],
            '2019':[k for k in names if k.startswith('2019-2019')],
            '2018-19':[k for k in names if k.startswith('2018-2019')],
            'all':names}
    out[yr]=dict(n=int(sum(m)),groups={k:power(B,Y,np.stack([arms[z][m]>p[m] for z in v],axis=1)) for k,v in groups.items()})
print(json.dumps(out,indent=2))
