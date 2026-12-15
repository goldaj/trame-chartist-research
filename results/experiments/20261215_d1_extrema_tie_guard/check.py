import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);s=p.read_text()
needle='    hits=(pred>p[:,None])==y[:,None];'
assert needle in s
s=s.replace(needle,'    globals().update(bundle=(t,y,p,q,a,ok,adj,pred,mo)); return\n'+needle)
z={'__name__':'__main__'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(s,str(p),'exec'),z)
t,y,prior,q,a,ok,adj,P,mo=z['bundle']; n=len(y);assert n==1826
assert np.array_equal(P[:,0],q) and np.all(ok)
h=np.sort(a[:,:,1],axis=1);l=np.sort(a[:,:,2],axis=1)
dist=10000*np.minimum((h[:,-1]-h[:,-2])/h[:,-1],(l[:,1]-l[:,0])/l[:,0])
assert np.all(dist>=0)
A={'TWIN':P[:,0],'OHLC':P[:,1],'dates':P[:,2]}
triggers={}
months=np.unique(mo)
for bp in (1,5):
    m=adj&(dist<bp); c=np.zeros(n,bool)
    for k in months:
        j=np.flatnonzero(adj&(mo==k)); 
        if not len(j):continue
        from math import gcd
        u=next(i for i in [7,11,13,17,1] if gcd(i,len(j))==1)
        c[j]=np.roll(m[j],u);assert sum(m[j])==sum(c[j])
    assert np.all(~m|adj) and np.all(~c|adj)
    triggers[bp]=int(m.sum())
    A['guard'+str(bp)]=np.where(m,P[:,1],P[:,2])
    A['rotate'+str(bp)]=np.where(c,P[:,1],P[:,2])
g=np.searchsorted(months,mo);w=np.where(y,.5/sum(y),.5/sum(~y));base=(q>prior)==y
N=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
sel=np.random.default_rng(20261213).integers(len(months),size=(1000,len(months)))
def b(h):
    x=np.stack([np.bincount(g,weights=h&~y),np.bincount(g,weights=h&y)],axis=1)
    return 100*(x[sel].sum(1)/N[sel].sum(1)).mean(1)
R={};B=b(base)
for k,v in A.items():
    hit=(v>prior)==y
    R[k]=dict(BA=float(w@hit),repairs=int(sum(hit&~base)),harms=int(sum(~hit&base)),CIpp=np.quantile(b(hit)-B,[.025,.975]).tolist())
print(json.dumps(dict(triggers=triggers,arms=R,source_sha=hashlib.sha256(p.read_bytes()).hexdigest()),indent=2))
