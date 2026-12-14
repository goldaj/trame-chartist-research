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
rng=np.random.default_rng(42)
syn=M&(b!=S['stash']['long'])
out={'n':int(sum(M)),'base_pp':float(100*sum(w*(M&~E))), 'arms':{}}
for v in ['BIT','KRA']:
    p=M&(b!=P['stash']['near',v])
    p0=p&E;s0=syn&E
    poss=E&~p0
    null=[]
    for _ in range(1024):
        a=np.zeros(len(o),bool)
        for ix in g:a[ix]=rng.permutation(syn[ix])
        null.append(sum(a&poss))
    out['arms'][v]=dict(parity_repairs=int(sum(p0)), parity_harms=int(sum(p&~E)), synth_repairs=int(sum(s0)), synth_harms=int(sum(syn&~E)), both=int(sum(p0&s0)), synth_only=int(sum(s0&~p0)), oracle_pp=float(100*sum(w*((M&~E)|p0|s0))), placebo=np.quantile(null,[.05,.5,.95]).tolist())
print(json.dumps(out))
