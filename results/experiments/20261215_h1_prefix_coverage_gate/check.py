import sys,hashlib,io,contextlib,json
from pathlib import Path
import numpy as np
from scipy.special import logit
p0=Path(sys.argv.pop(1));raw=p0.read_bytes()
z={}
with contextlib.redirect_stdout(io.StringIO()):
    from tempfile import TemporaryDirectory
    pre=Path(sys.argv.pop(1)); cancel=Path(sys.argv[1])
    pre_raw=pre.read_bytes(); cancel_raw=cancel.read_bytes()
    assert hashlib.sha256(pre_raw).hexdigest()=='6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc'
    assert hashlib.sha256(cancel_raw).hexdigest()=='ab1c7ea09981808489ed82b9b3abd3767add7e7e870a958f70eebb0ac2865b2f'
    with TemporaryDirectory() as td:
        fixed=Path(td)/'extrema.py'
        fixed.write_bytes(pre_raw.replace(b'29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6',hashlib.sha256(cancel_raw).hexdigest().encode()))
        sys.argv.insert(1,str(fixed))
        base_script=raw.decode().replace('6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc',hashlib.sha256(fixed.read_bytes()).hexdigest())
        exec(compile(base_script,str(p0),'exec'),z)
for year,target in [(2020,.5656464730283528),(2021,.5340277639441062)]:
    A=z['years']==year; hit=(z['arms']['halves'][A]>z['p'][A])==z['y'][A]; yy=z['y'][A]
    assert np.isclose((hit[yy].mean()+hit[~yy].mean())/2,target,rtol=0,atol=1e-12)
v=z['X'][:,12:15]!=0
base=z['arms']['CUT'];pref=z['arms']['halves'];pr=z['p'];y=z['y'];o=z['o'];yr=z['years']
mar=np.abs(logit(base)-logit(pr))
thr=float(np.median(mar[z['tr']]))
R={}
for year in (2020,2021):
    m=yr==year;j=o[m].astype('datetime64[s]').astype('datetime64[M]');_,g=np.unique(j,return_inverse=True)
    b,d,p,Y=base[m],pref[m],pr[m],y[m];b0=(b>p)==Y
    B=np.stack([np.bincount(g,weights=~Y),np.bincount(g,weights=Y)],axis=1)
    w=np.where(Y,.5/Y.sum(),.5/(~Y).sum())
    sel=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)));den=B[sel].sum(1)
    def bs(h):
        Z=np.stack([np.bincount(g,weights=h&~Y),np.bincount(g,weights=h&Y)],axis=1)
        return 100*(Z[sel].sum(1)/den).mean(1)
    ref=bs(b0)
    def report(gate):
        a=np.where(gate,d,b); h=(a>p)==Y
        return dict(n=int(gate.sum()),fix=int(sum(h&~b0)),harm=int(sum(~h&b0)),ba=float(w@h),brier=float(np.mean((a-Y)**2)),CIpp=np.quantile(bs(h)-ref,[.025,.975]).tolist())
    gates=dict(last=v[m,2],two=v[m].sum(1)>=2,margin=v[m,2]&(mar[m]<thr))
    scores={'CUT':report(np.zeros(len(Y),bool)),'full':report(np.ones(len(Y),bool))}
    for name,q in gates.items():
        z=q.copy()
        for k in range(len(B)):
            a=g==k;z[a]=np.roll(q[a],7);assert sum(z[a])==sum(q[a])
        scores[name]=report(q);scores[name+'_rotation']=report(z)
    R[year]=scores
print(json.dumps(dict(prefix_sha256=hashlib.sha256(raw).hexdigest(),threshold=thr,scores=R),indent=2))
