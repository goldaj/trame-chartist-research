from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
t='w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w'
assert s.count(t)==1
s=s.replace(t,t+'''
            mu=f[train].mean(axis=0);sd=f[train].std(axis=0)
            gstd=(f-mu)/np.maximum(sd,1e-9)
            np.testing.assert_allclose(gstd[train].mean(axis=0),0,atol=2e-6)
            a=f.copy();a[~train]+=100000
            np.testing.assert_equal(a[train].mean(axis=0),mu)
            w=q.copy();w[ev]=tr.fit(gstd,q,y,train,ev);P[name+'_units']=w''')
s=s.replace('ci_rolled=ci(h,H[\'rolled\'])','''ci_rolled=ci(h,H['rolled_units' if k.endswith('_units') else 'rolled']),
                different_common=int(sum(h!=H['common_units' if k.endswith('_units') else 'common'])),
                different_original=int(sum(h!=H[k.removesuffix('_units')])),
                ci_original=ci(h,H[k.removesuffix('_units')])''')
exec(compile(s,str(src),'exec'))
