from pathlib import Path
import runpy,sys,hashlib,io,contextlib,json
import numpy as np
p=Path(sys.argv.pop(1))
assert hashlib.sha256(p.read_bytes()).hexdigest()=="0df7f9a5c063d3f32bf44aff95567a5c95b3b0c54765a84b38ef05509d709321"
old=sys.argv[:];sys.argv=[str(p),*old[1:]]
try:
    with contextlib.redirect_stdout(io.StringIO()):W=runpy.run_path(str(p),run_name='__main__')['W']
finally:sys.argv=old
res={};rng=np.random.default_rng(20261215)
for yy in ([2019],[2020],[2021],[2019,2020,2021]):
    t=np.concatenate([W[y][0] for y in yy]);Y=np.concatenate([W[y][1] for y in yy]);p=np.concatenate([W[y][2] for y in yy])
    tab={k:np.concatenate([W[y][3][k] for y in yy]) for k in ['TWIN','marginal','lag_common']}
    H={k:(z>p)==Y for k,z in tab.items()}
    mo=t.astype('datetime64[s]').astype('datetime64[M]');yr=mo.astype('datetime64[Y]').astype(int)+1970
    N=np.zeros((3200,2));A={k:np.zeros_like(N) for k in H}
    for y in yy:
        m=mo[yr==y];S=np.stack([mo==k for k in np.unique(m)])
        U=S@np.c_[Y.astype(int),(~Y).astype(int)]
        J=rng.integers(len(S),size=(len(N),len(S)))
        N+=U[J].sum(1)
        for k,h in H.items():
            B=S@np.c_[(h&Y).astype(int),(h&~Y).astype(int)]
            A[k]+=B[J].sum(1)
    Q={}
    for k,h in H.items():
        by=[float(h[Y].mean()),float(h[~Y].mean())]
        a=(A[k]/N).mean(1)
        Q[k]=dict(ba=float(np.mean(by)),acc=float(h.mean()),hit_by_class=by,
             lower95=float(np.quantile(a,.05)),boot_fraction_ge60=float(np.mean(a>=.6)))
    res['-'.join(map(str,yy))]=dict(n=len(Y),ups=int(Y.sum()),results=Q)
assert abs(res['2020']['results']['lag_common']['ba']-.6054884574224124)<1e-12
print(json.dumps(res,indent=2))
