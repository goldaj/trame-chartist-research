import sys,json,numpy as np
samples=[]
for path in sys.argv[1:]:
 f=np.load(path);o=f['origin'];y=f['y'];b=f['base']
 assert o.max()+86400<1640995200 and np.all(np.diff(o)>0)
 a=f['ordinary'];c=f['crossed'];m=f['covered']
 assert not np.any((a[~m]!=b[~m])|(c[~m]!=b[~m]))
 v=b^(m&(a==c)&(a!=b))
 Z=np.column_stack([y==0,y==1,(v==y)&(y==0),(v==y)&(y==1),(b==y)&(y==0),(b==y)&(y==1)])
 samples.append((o,Z))
assert samples[0][0].max()<samples[1][0].min()
def vals(x):
 x=np.atleast_2d(x)
 p=.5*(x[:,2:4]/x[:,:2]).sum(1)
 b=.5*(x[:,4:6]/x[:,:2]).sum(1)
 return np.c_[p,b,p-b]
def stat(o,Z):
 s=Z.sum(0)
 months=o.astype('datetime64[s]').astype('datetime64[M]')
 leave=vals(np.array([Z[months!=k].sum(0) for k in np.unique(months)]))
 return dict(n=len(o),class_n=s[:2].tolist(),recalls=(s[2:4]/s[:2]).tolist(),base_recalls=(s[4:6]/s[:2]).tolist(),point=vals(s)[0].tolist(),leave_months_minmax=np.quantile(leave,[0,1],axis=0).T.tolist())
out=dict(years={})
for j,(o,Z) in enumerate(samples,2020):out['years'][j]=stat(o,Z)|{'blocks':{}}
out['joined']={'point':vals(sum(Z.sum(0) for o,Z in samples))[0].tolist(),'blocks':{}}
for f in ('7d','14d','month'):
 boots=[]
 for j,(o,Z) in enumerate(samples,2020):
    bin=o.astype('datetime64[s]').astype('datetime64[M]') if f=='month' else (o-o[0])//(86400*(7 if f=='7d' else 14))
    blocks=np.array([Z[bin==k].sum(0) for k in np.unique(bin)])
    b=blocks[np.random.default_rng(42+31*j).integers(0,len(blocks),(8192,len(blocks)))].sum(1)
    assert np.all(b[:,:2]>0)
    out['years'][j]['blocks'][f]={'n':len(blocks),'q05_q50_q95':np.quantile(vals(b),[.05,.5,.95],axis=0).T.tolist()}
    boots.append(b)
 out['joined']['blocks'][f]={'q05_q50_q95':np.quantile(vals(sum(boots)),[.05,.5,.95],axis=0).T.tolist(),'change_in_gain':np.quantile(vals(boots[1])[:,2]-vals(boots[0])[:,2],[.05,.5,.95]).tolist()}
print(json.dumps(out))
