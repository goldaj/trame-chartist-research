from pathlib import Path
import sys,contextlib,io,hashlib
import numpy as np
import json
p=Path(sys.argv.pop(1))
assert hashlib.sha256(p.read_bytes()).hexdigest()=="56d9d3b1737215f7c10b601754f1ee50fe23aca6e2d235bf551b93083a6f0751"
s=p.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,'''s=s.replace("for yr in (2020,2021):","for yr in (2019,2020,2021):")
assert s.count("F=feat(J)")==1
s=s.replace("F=feat(J)", """orig=feat(J)['common'];lagwanted=wanted-tr.DAY
    k=np.minimum(np.searchsorted(ts,lagwanted),len(ts)-1)
    lagok=(ts[k]==lagwanted).all(1);ok&=lagok
    J1=J.copy();J1[:,:,1]=A[k,1]
    assert np.all(k[ok,-1]<j[ok,-1])
    lag=feat(J1)['common']
    F=dict(btc=orig[:,[0,2,4]],eth=orig[:,[1,3,5]],marginal=orig[:,:6],common=orig,
           lag_marginal=lag[:,:6],lag_common=lag)""")
s=s.replace("ci_shift=ci(h,H['shift']),ci_unsigned=ci(h,H['unsigned'])",
            "ci_btc=ci(h,H['btc']),ci_lag=ci(h,H['lag_common'])")
a=s.index("different=int(");b=s.index("scores=scr)",a)
s=s[:a]+"active_lag=int(sum(ev)),"+s[b:]
'''+needle)
W={};buffers=[]
def grab_frame(f,event,_):
    if event=='line':
        d=f.f_locals
        if len(d.get('P',{}))==7 and all(d['P'] is not a for a in buffers):
            yr=d['yr'];m=d['m'];buffers.append(d['P'])
            W[yr]=(d['t'][m],d['y'][m],d['p'][m],{k:v[m].copy() for k,v in d['P'].items()})
    return grab_frame
def trace(f,event,a):
    if event=='call' and f.f_code.co_name=='main' and f.f_code.co_filename.endswith('d1-volume-phase/check.py'):return grab_frame
    return None
try:
    sys.settrace(trace)
    with contextlib.redirect_stdout(io.StringIO()) as out:exec(compile(s,str(p),'exec'))
finally:sys.settrace(None)
R0=json.loads(out.getvalue())['results']
assert set(W)=={2019,2020,2021}
for j,(t,y,p,P) in W.items():
    assert np.all(t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==j)
    h=(P['common']>p)==y
    assert abs(float((h[y].mean()+h[~y].mean())/2)-R0[str(j)]['scores']['common']['ba'])<1e-12
def stats(years):
    t=np.concatenate([W[j][0] for j in years])
    y=np.concatenate([W[j][1] for j in years]);p=np.concatenate([W[j][2] for j in years])
    B={k:np.concatenate([W[j][3][k] for j in years]) for k in W[years[0]][3]}
    D={k:(q>p)==y for k,q in B.items()}
    m=t.astype('datetime64[s]').astype('datetime64[M]');yr=m.astype('datetime64[Y]').astype(int)+1970
    def ci(a,b):
        d=a.astype(int)-b.astype(int);rng=np.random.default_rng(20261215)
        A=np.zeros((1600,2));N=np.zeros((1600,2))
        for j in years:
            months=np.unique(m[yr==j]);S=np.stack([m==k for k in months])
            u=S@np.c_[d*y,d*~y];b=S@np.c_[y.astype(int),(~y).astype(int)]
            J=rng.integers(len(months),size=(len(A),len(months)))
            A+=u[J].sum(1);N+=b[J].sum(1)
        return np.quantile(100*(A/N).mean(1),[.025,.975]).tolist()
    def ba(z):return float((z[y].mean()+z[~y].mean())/2)
    return dict(n=len(t),scores={k:dict(ba=ba(h),brier=float(np.square(B[k]-y).mean()),
       ci_twin=ci(h,D['TWIN']),ci_btc=ci(h,D['btc']),ci_lag=ci(h,D['lag_common']),
       repaired=int(sum(h&~D['TWIN'])),harmed=int(sum(D['TWIN']&~h))) for k,h in D.items()})
print(json.dumps(dict(yearly=R0,pooled_all=stats([2019,2020,2021])),indent=2))
