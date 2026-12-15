from pathlib import Path
import numpy as np
from scipy.stats import hypergeom
import sys,contextlib,io,hashlib,runpy,json
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="efa6fbe13c8e08a11fff49f100a8a6b933ac47c5131ea3d6ff521088d0547d45"
grab={};captured_buffers=[]
def capture(f,event,_):
    if event!='line':return capture
    d=f.f_locals
    if len(d.get('P',{}))==10:
        yr=int(d['yr'])
        if yr not in grab and all(d["P"] is not v for v in captured_buffers):
            captured_buffers.append(d["P"])
            m=d['m'];p=d['p'][m]
            grab[yr]=(d['o'][m].copy(),d['y'][m].copy(),p.copy(),{k:v[m]>p for k,v in d['P'].items()},abs(d['q'][m]-p))
    return capture
def trace(f,event,a):
    if event=='call' and f.f_code.co_name=='main' and f.f_code.co_filename.endswith('h1-visibility/check.py'):return capture
    return None
try:
    sys.settrace(trace)
    with contextlib.redirect_stdout(io.StringIO()):runpy.run_path(str(src),run_name='__main__')
finally:sys.settrace(None)
assert set(grab)=={2020,2021}
R={}
for yr,(o,y,p,H,M) in grab.items():
    B=H['CUT'];K=B==y
    assert len(y)==8759 and max(o)<1640995200
    assert np.all(o.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970==yr)
    F={k:v!=B for k,v in H.items()}
    donors=['near_common','near_word','near_bag']
    already=(~K)&np.any([F[k] for k in donors],axis=0)
    avail=~K&~already
    cal=o//604800
    margin=np.searchsorted([.025,.05,.10,.20],M,side='right')
    nc=[int(sum(~y)),int(sum(y))]
    weight=np.where(y,.5/nc[1],.5/nc[0])
    def null(V,case):
        a,b=np.array([1.]),np.array([1.])
        forced=cells=0
        for week in np.unique(cal):
            for side in (False,True):
                for ma in np.unique(case):
                    z=(cal==week)&(B==side)&(case==ma)
                    n=int(sum(z));k=int(sum(z&V));c=int(sum(z&avail))
                    if not k:continue
                    cells+=1;lo=max(0,c+k-n);hi=min(c,k);forced+=lo==hi
                    d=np.zeros(hi+1);d[lo:]=hypergeom.pmf(np.arange(lo,hi+1),n,c,k)
                    if side:a=np.convolve(a,d)
                    else:b=np.convolve(b,d)
        xy=np.arange(len(a))[:,None]*nc[1]+np.arange(len(b))[None,:]*nc[0]
        real=int(sum(avail&V&~y))*nc[1]+int(sum(avail&V&y))*nc[0]
        P=a[:,None]*b[None,:]
        assert abs(P.sum()-1)<1e-10
        return dict(p=float(np.clip(P[xy>=real].sum(),0,1)),expected_pp=float((P*xy).sum()*50/(nc[0]*nc[1])),
                    expected_count=float((P*(np.arange(len(a))[:,None]+np.arange(len(b))[None,:])).sum()),
                    cells=cells,forced=int(forced))
    out={}
    for name in ('day_word','day_bag','day_common'):
        V=F[name];h=H[name]==y;U=avail&V
        out[name]=dict(candidate=float(weight@h),novel=int(sum(U)),novel_by_class=[int(sum(U&~y)),int(sum(U&y))],
                harm=int(sum(K&V)),shared=int(sum(already&V)),n_switch=int(sum(V)),
                oracle=float(weight@(K|already|U)),gain_pp=float(weight@U*100),
                margin_null=null(V,margin),weekly_null=null(V,np.zeros_like(cal)))
    R[str(yr)]=dict(n=len(y),base=float(weight@K),oracle_menu=float(weight@(K|already)),
          residual_errors=int(sum(avail)),results=out)
print(json.dumps(R,indent=2))
