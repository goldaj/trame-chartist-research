import sys,json,numpy as np
out={}
for path in sys.argv[1:]:
 f=np.load(path);o=f['origin'];y=f['y'];b=f['base']
 assert o.max()+86400<1640995200 and np.all(np.diff(o)>0)
 a=f['ordinary'];c=f['crossed'];m=f['covered']
 assert not np.any((a[~m]!=b[~m])|(c[~m]!=b[~m]))
 j=o.astype('datetime64[s]').astype('datetime64[M]').astype(np.int64)
 p=a!=y;q=c!=y;d=a!=c
 def ba(v):return float(np.mean([np.mean(v[y==k]==k) for k in (0,1)]))
 def assess(v):
    mask=m&(a==v)&(a!=b)
    g=b^mask
    return {'j_wrong':int(sum(m&(a!=y)&(v!=y))), 'joint_right':int(sum(m&(a==y)&(v==y))),
     'disagree':int(sum(m&(a!=v))), 'base_errors_disagree':int(sum(m&(a!=v)&(b!=y))),
     'consensus_ba':ba(g),'repairs':int(sum(mask&(b!=y))),'harms':int(sum(mask&(b==y)))}
 r=assess(c);group=4*j+2*b+y
 gg=[np.flatnonzero(m&(group==k)) for k in np.unique(group)]
 rng=np.random.default_rng(42);trial=[]
 for _ in range(256):
  v=c.copy()
  for g in gg:v[g]=c[rng.permutation(g)]
  trial.append(assess(v))
 fields=list(r)
 mat=np.array([[a[k] for k in fields] for a in trial])
 out[str(o[0].astype('datetime64[s]').astype('datetime64[Y]'))]=dict(n=len(y),matched=int(sum(m)),native=ba(b),votes=[ba(a),ba(c)],
    conditional_error_coherence=float(np.corrcoef(p[m],q[m])[0,1]),actual=r,null=dict(zip(fields,np.quantile(mat,[.05,.5,.95],axis=0).T.tolist())))
print(json.dumps(out))
