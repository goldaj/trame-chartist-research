import sys,hashlib,json
from pathlib import Path
import numpy as np
args=sys.argv[1:]
def run(path, argv, substitutions, footer):
    src=Path(path).read_text()
    for a,b in substitutions:
        assert src.count(a)==1
        src=src.replace(a,b)
    sys.argv=[path,*argv]
    g={}
    exec(compile(src+footer,path,'exec'),g)
    return g
P=run(args[0],[args[2],args[3],args[4],args[5]],[("out=dict(train={},test={},pins=PINS)","out=dict(train={},test={},pins=PINS); stash={}"),("  for k,y0 in", "  stash[label,name]=z.copy()\n  for k,y0 in"),("print(json.dumps(out))","")],"")
S=run(args[1],[args[2],args[5],args[6],args[4]],[("out={}","out={}; stash={}"),(" out[name]={'train':int(sum(tr))}"," stash[name]=q['synthetic'].copy()\n out[name]={'train':int(sum(tr))}"),("print(json.dumps(out))","")],"")
assert np.array_equal(P['O'],S['o']) and np.array_equal(P['y'],S['y']) and np.array_equal(P['b'],S['B'])
o,y,b=P['O'],P['y'],P['b']
M=(o>=1609459200)&(o<1640995200)&np.isin(np.arange(len(o)),np.intersect1d(P['I'],S['I']))
E=M&(b!=y)
w=np.where(y,0.5/sum(M&y),0.5/sum(M&~y))
months=P['month']
g=[np.flatnonzero(M&(months==m)&(b==cl)) for m in np.unique(months[M]) for cl in (False,True)]
arms=np.array([P['stash']['near','BIT'],P['stash']['near','KRA'],S['stash']['long']])
resolved=P['t']
ix=np.flatnonzero(M)
out={}
for H in (28,56):
    q=b.copy(); sel=np.full(len(b),-1)
    for i in ix:
        hist=M & (resolved<o[i]) & (o>=o[i]-H*86400)
        if sum(hist)<14:continue
        d=np.sum(arms[:,hist]==y[hist],axis=1)-sum(b[hist]==y[hist])
        hit=np.flatnonzero((d==max(d))&(d>0))
        if len(hit)==1: sel[i]=hit[0]; q[i]=arms[hit[0],i]
    R=M&(q!=b)&(q==y); F=M&(q!=b)&(q!=y)
    T=np.array([[sum(m&R&(y==c))-sum(m&F&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(months[M]) for m in [M&(months==k)]])
    draws=T[np.random.default_rng(42).integers(0,len(T),(4096,len(T)))].sum(1)
    out[H]=dict(ba_pp=100*sum(w*(M&(q==y))),repairs=int(sum(R)),harms=int(sum(F)),route_activation=int(sum(M&(sel>=0))),experts=np.bincount(sel[ix]+1,minlength=4).tolist(),router_changes=int(sum(sel[ix][1:]!=sel[ix][:-1])),q05_delta_pp=float(np.quantile(50*np.sum(draws[:,:2]/draws[:,2:],axis=1),0.05)))
print(json.dumps(dict(n=int(sum(M)),base_pp=100*sum(w*(M&~E)),static_pp=[100*sum(w*(M&(q==y))) for q in arms],out=out)))
