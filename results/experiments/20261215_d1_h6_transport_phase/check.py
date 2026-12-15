from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
a=s.index('def cut(');b=s.index('def main',a)
s=s[:a]+'''def align(a,b):
    A1=np.sort(a.reshape(4,6),axis=1);B1=np.sort(b.reshape(4,6),axis=1)
    g=float(np.abs(np.sort(a)-np.sort(b)).mean())
    return g,np.abs(A1-B1).mean(1),np.abs(A1-np.roll(B1,2,axis=0)).mean(1)
def token(rows):
    prev,day=rows[:24],rows[24:]
    a=np.log(day[:,3]/day[:,0]);b=np.log(prev[:,3]/prev[:,0])
    g,x,y=align(a,b)
    core=[np.log(day[-1,3]/day[0,0]),np.log(day[:,1].max()/day[:,2].min()),a.std(),
        np.log((day[:,4].sum()+1)/(prev[:,4].sum()+1)),sum(a)-sum(b),g]
    return np.r_[core,x,y]

'''+s[b:]
a=s.index('    a=np.ones');b=s.index('    f=Path',a)
s=s[:a]+'''    a=np.r_[np.repeat(-.01,12),np.repeat(.01,12)]
    g,h,w=align(a,np.roll(a,12))
    assert g==0 and np.all(h>0) and np.all(w==0)
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    X=np.stack([token(a) if k else np.zeros(14) for a,k in zip(A,ok)])
    F={'common':X[:,:6],'aligned':X[:,:10],'rotated':np.c_[X[:,:6],X[:,10:14]]}
'''+s[b:]
needle='w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w'
assert s.count(needle)==1
s=s.replace(needle,'''f0=f[train];Z=(f-f0.mean(0))/np.maximum(f0.std(0),1e-9)
            np.testing.assert_allclose(Z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(Z,q,y,train,ev);P[name]=w''')
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_rotated=ci(h,H['rotated'])")
a=s.index('crossed=int(');b=s.index('scores=scr)',a)
s=s[:a]+'''different=int(sum(np.any(abs(X[ev,6:10]-X[ev,10:14])>1e-12,axis=1))),'''+s[b:]
exec(compile(s,str(src),'exec'))
