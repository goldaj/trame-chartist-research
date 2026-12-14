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
R=(o>=1577836800)&(P['t']<1609459200)&np.isin(np.arange(len(o)),np.intersect1d(P['I'],S['I']))
A=np.array([b,P['stash']['long','BIT'],P['stash']['long','KRA'],S['stash']['long']])
print_order=['TWIN','BIT','KRA','SYN']
V=np.full((len(o),2),np.nan)
for i in np.flatnonzero(o>=1577836800-28*86400):
    ks=range(o[i]-25*3600,o[i]-3600,3600)
    if any(j not in P['kbtc'] for j in ks):continue
    v=np.array([P['kbtc'][j] for j in ks])
    V[i]=[sum(v*v),sum(np.abs(v))]
Rel=np.full_like(V,np.nan)
for i in np.flatnonzero(M|R):
    ix=np.flatnonzero((o<o[i])&(o>=o[i]-28*86400)&np.isfinite(V[:,0]))
    if len(ix)>=20: Rel[i]=V[i]/np.median(V[ix],axis=0)
ok=np.all(np.isfinite(Rel),axis=1)
R&=ok;M&=ok
def scores(q,R):
    return float(100*np.mean([np.mean((q==y)[R&(y==c)]) for c in (0,1)]))
def choose(T):
    v=np.array([scores(q,T) for q in A]);j=int(v.argmax()); hit=sum(np.isclose(v,v[j],atol=1e-10,rtol=0))
    return j if hit==1 and v[j]>v[0] else 0
def detail(q):
    R=M&(q!=b)&(q==y); F=M&(q!=b)&(q!=y)
    T=np.array([[sum(m&R&(y==c))-sum(m&F&(y==c)) for c in (0,1)]+[sum(m&(y==c)) for c in (0,1)] for k in np.unique(months[M]) for m in [M&(months==k)]])
    draws=T[np.random.default_rng(42).integers(0,len(T),(4096,len(T)))].sum(1)
    return dict(ba=scores(q,M),repairs=int(sum(R)),harms=int(sum(F)),q05=float(np.quantile(50*np.sum(draws[:,:2]/draws[:,2:],axis=1),0.05)))
out={}
for i,k in enumerate(['square','abs']):
    cl=Rel[:,i]>1
    l,h=choose(R&~cl),choose(R&cl)
    j=np.where(cl,h,l)
    ca=V[:,i]>np.median(V[R,i])
    l0,h0=choose(R&~ca),choose(R&ca)
    ja=np.where(ca,h0,l0)
    out[k]=dict(abs_control=detail(A[ja,np.arange(len(o))]),arms=[print_order[l],print_order[h]],train=[int(sum(R&~cl)),int(sum(R&cl))],test=[int(sum(M&~cl)),int(sum(M&cl))],changes=int(sum(np.diff(j[M])!=0)),**detail(A[j,np.arange(len(o))]))
print(json.dumps(dict(n=int(sum(M)),train=int(sum(R)),selected_fixed=print_order[choose(R)],fixed={n:detail(a) for n,a in zip(print_order,A)},out=out)))
