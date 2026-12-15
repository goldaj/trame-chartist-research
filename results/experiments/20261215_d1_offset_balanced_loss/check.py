from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="b5322d23724fcac9a2133b78f6a9886d5d1c799104fe87a4a07eee8d285e9670"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='        def ci(a,b):'
assert s.count(needle)==1
s=s.replace('from scipy.stats import rankdata','from scipy.stats import rankdata\\nfrom scipy.optimize import minimize\\nfrom scipy.special import expit,logit')
s=s.replace('dict(uniform=np.ones(len(ar)),large=L,small=2-L,perm=P0)','dict(uniform=np.ones(len(ar)))')
s=s.replace(needle,'''        clipped=np.clip(q,1e-9,1-1e-9);pred0=logit(clipped)
        p0=logit(np.clip(p,1e-9,1-1e-9))
        np.testing.assert_allclose(expit(pred0),q,atol=1.1e-9,rtol=0)
        method={}
        for name in ('balanced','ordinal'):
            z0=pred0[train]-(p0[train] if name=='balanced' else 0)
            ww=np.where(Y,.5/Y.mean(),.5/(1-Y.mean())) if name=='balanced' else np.ones(len(Y))
            assert abs(ww.mean()-1)<1e-12
            def objective(coef):
                g=z0+u@coef
                return float(np.mean(ww*(np.logaddexp(0,g)-Y*g))+.05*(coef@coef)),u.T@(ww*(expit(g)-Y))/len(u)+.1*coef
            f=minimize(objective,np.zeros(u.shape[1]),method='BFGS',jac=True,tol=1e-9)
            assert f.success or np.linalg.norm(f.jac)<1e-7
            w=q.copy();w[ev]=expit(pred0[ev]+.5*(v@f.x));P[name]=w
            method[name]=dict(train_loss=float(f.fun),norm=float(np.linalg.norm(f.x)))
        def ci(a,b):''')
s=s.replace("ci_perm=ci(h,H['perm']),ci_uniform=ci(h,H['uniform'])","ci_uniform=ci(h,H['uniform']),ci_ordinary=ci(h,H['ordinal'])")
s=s.replace("weight_changed=int(sum(L!=P0)),min_weight=float(L.min()),max_weight=float(L.max()),","method=method,")
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))

