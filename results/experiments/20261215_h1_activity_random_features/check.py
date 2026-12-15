import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9160e8f12574acbe9897bea57b26c986c26f386c57c146db056c8ed186820579'
s=raw.decode()
s=s.replace("exec(compile(a,str(src),'exec'))", """
i=a.index('for k,i in');j=a.index("out={'n_train'")
a=a[:i]+RFF+a[j:]
exec(compile(a,str(src),'exec'))
""")
RFF='''
from time import process_time
rng=np.random.default_rng(20261215)
d=17
W=rng.normal(size=(d,128))/np.sqrt(d)
phase=rng.uniform(0,2*np.pi,size=128)
fit_seconds={}
for name,cols in [('clock',[*range(2),*range(2,17)]),('activity',[*range(2),*range(32,47)])]:
    assert len(cols)==d
    Z=X[:,cols];sc=StandardScaler().fit(Z[tr]);Z=np.clip(sc.transform(Z),-5,5)
    F=np.cos(Z@W+phase)
    for k in (0,16,128):
        arm=name+'_'+str(k);start=process_time()
        U=np.c_[Z,F[:,:k]*np.sqrt(2/k)] if k else Z
        model=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(U[tr],y[tr])
        q=base.copy();a0=model.predict_proba(U[ok])[:,1]
        q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a0,1e-9,1-1e-9))-logit(y[tr].mean())))
        arms[arm]=q
        fit_seconds[arm]=process_time()-start
'''
s=s.replace("a=a[:i]+RFF+a[j:]","a=a[:i]+RFF+a[j:]; a=a.replace(\"'source_pins':pins\",\"'source_pins':pins,'fit_cpu_s':fit_seconds\")")
exec(compile(s,str(src),'exec'))
