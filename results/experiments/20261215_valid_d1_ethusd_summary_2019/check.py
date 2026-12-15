from pathlib import Path
import sys,contextlib,io,hashlib
import numpy as np
import json
p=Path(sys.argv.pop(1))
assert hashlib.sha256(p.read_bytes()).hexdigest()=="56d9d3b1737215f7c10b601754f1ee50fe23aca6e2d235bf551b93083a6f0751"
s=p.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='for yr in (2020,2021):'
assert s.count(needle)==1
s=s.replace(needle,'for yr in (2019,2020,2021):')
"""+needle)
W={};buffers=[]
def grab_frame(f,event,_):
    if event=='line':
        d=f.f_locals
        if len(d.get('P',{}))==5 and all(d['P'] is not a for a in buffers):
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
assert abs(R0['2020']['scores']['common']['ba']-.58792)<1e-5
assert abs(R0['2021']['scores']['common']['ba']-.57464)<1e-5

def stats(years):
    t=np.concatenate([W[j][0] for j in years])
    y=np.concatenate([W[j][1] for j in years]);p=np.concatenate([W[j][2] for j in years])
    B=np.concatenate([W[j][3]['TWIN'] for j in years]);C=np.concatenate([W[j][3]['common'] for j in years])
    ok=(B>p)==y;h=(C>p)==y
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    y0=m.astype('datetime64[Y]').astype(int)+1970
    v=h.astype(int)-ok.astype(int)
    rng=np.random.default_rng(20261215)
    A=np.zeros((1600,2));N=np.zeros((1600,2))
    for j in years:
        months=np.unique(m[y0==j]);S=np.stack([m==k for k in months])
        u=S@np.c_[v*y,v*~y];b=S@np.c_[y.astype(int),(~y).astype(int)]
        J=rng.integers(len(months),size=(len(A),len(months)))
        A+=u[J].sum(1);N+=b[J].sum(1)
    def ba(z):return float((z[y].mean()+z[~y].mean())/2)
    return dict(n=len(t),twin=ba(ok),common=ba(h),ci_pp=np.quantile(100*(A/N).mean(1),[.025,.975]).tolist(),
        repaired=int(sum(h&~ok)),harmed=int(sum(ok&~h)),brier0=float(np.square(B-y).mean()),brier1=float(np.square(C-y).mean()))
print(json.dumps(dict(yearly=R0,pooled_recent=stats([2020,2021]),pooled_all=stats([2019,2020,2021])),indent=2))
