from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="72c3252b901673cfafeda84b4d9aeb18b7f3658c2543b2c69ee8f784895e377f"
s=src.read_text()
needle="        for k,r in data.items():"
assert s.count(needle)==1
s=s.replace(needle,"        approx={}\n"+needle)
needle="w=q.copy();w[E]=expit(log(q[E])+.25*(log(W)-log(z.mean())));P[k]=w"
assert s.count(needle)==1
s=s.replace(needle,needle+'''
            W0=model(U[train],r,U[train],k!='binary')
            V0=np.c_[np.ones(train.sum()),U[train]]
            V1=np.c_[np.ones(E.sum()),U[E]]
            f=np.linalg.lstsq(V0,log(W0),rcond=None)[0];aff=V1@f
            if k=='binary':
                np.testing.assert_allclose(aff,log(W),rtol=0,atol=1e-10)
            delta=aff-log(W)
            approx[k]=dict(rms=float(np.sqrt(np.square(delta).mean())),max=float(np.abs(delta).max()))
            w=q.copy();w[E]=expit(log(q[E])+.25*(aff-log(z.mean())));P[k+'_affine']=w''')
s=s.replace("ci_permuted=ci(h,S['permuted'])","ci_permuted=ci(h,S['permuted']),different_exact=int(sum(h!=S[k.removesuffix('_affine')])),ci_exact=ci(h,S[k.removesuffix('_affine')])")
s=s.replace("active=int(E.sum()),","active=int(E.sum()),deviation=approx,")
exec(compile(s,str(src),'exec'))
