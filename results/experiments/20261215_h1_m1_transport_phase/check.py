from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="2715a28f64fa8c8b47c35e7e3fa9297a6cfa5ddb2dd12f926b9f0f139df54f6f"
s=src.read_text()
a=s.index('from itertools import accumulate');b=s.index('A={};previous')
s=s[:a]+'''def align(a,b):
    A1=np.sort(a.reshape(4,15),axis=1)
    B1=np.sort(b.reshape(4,15),axis=1)
    t0=np.abs(A1-B1).mean(1);t1=np.abs(A1-np.roll(B1,2,axis=0)).mean(1)
    g=float(np.abs(np.sort(a)-np.sort(b)).mean())
    return g,t0,t1
a=np.r_[np.repeat(-.01,30),np.repeat(.01,30)]
g,h,w=align(a,np.roll(a,30))
assert g==0 and np.all(h>0) and np.all(w==0)
def token(B,R,previous):
    d=np.diff(R)
    g,h,w=align(d,previous)
    return np.r_[R[-1]-R[0],np.log(max(t[1] for t in B)/min(t[2] for t in B)),
        sum(t[4] for t in B)/60,sum(d)-sum(previous),g,h,w]
'''+s[b:]
s=s.replace('previous=np.abs(np.diff(R)).sum()','previous=np.diff(R)')
s=s.replace('np.zeros(9)','np.zeros(13)')
s=s.replace('dict(common=X[:,:5],event=X[:,:7],swapped=np.c_[X[:,:5],X[:,7:9]])',
            "dict(common=X[:,:5],aligned=X[:,:9],swapped=np.c_[X[:,:5],X[:,9:13]])")
needle='v=q.copy();v[ev]=fit(F,q,y,tr,ev);P[k]=v'
assert s.count(needle)==1
s=s.replace(needle,'''F0=F[tr];Z=(F-F0.mean(0))/np.maximum(F0.std(0),1e-9)
        np.testing.assert_allclose(Z[tr].mean(0),0,atol=1e-8)
        v=q.copy();v[ev]=fit(Z,q,y,tr,ev);P[k]=v''')
s=s.replace('train=int(sum(tr)),scores=scores','train=int(sum(tr)),different=int(sum(np.any(abs(X[ev,5:9]-X[ev,9:13])>1e-12,axis=1))),scores=scores')
exec(compile(s,str(src),'exec'))
