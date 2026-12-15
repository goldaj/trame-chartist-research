from pathlib import Path
import hashlib,json
import numpy as np
from research.token_grammar.wickchoir import read
from research.token_grammar.triscope import fit
H=3600;end=1640995200
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
f=Path("exotic54/private_predictions.npz");assert hashlib.sha256(f.read_bytes()).hexdigest()==REF
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","cut")]
o=t-H;assert len(t)==43800 and max(t)<end
z,X=read("H1",Path("input"),H);k=z<end;z,X=z[k],X[k]
assert hashlib.sha256(z.astype("<i8").tobytes()+X.astype("<f8").tobytes()).hexdigest()==PIN
D=dict(zip(z,X[:,3]));np.testing.assert_equal(np.array([D[k]>D[j] for j,k in zip(o,t)]),y)
def parse(r):
    h=1;a=0;events=[]
    for j,c in enumerate(r,1):
        a+=c
        if abs(a)<h:continue
        events.append((j,1 if a>0 else -1));a=0
        h=max(1,(3+sum(abs(x) for x in r[max(0,j-3):j]))//3)
    return events
def token(a,cl):
    dates=a-H*np.arange(36,-1,-1)
    if not all(j in cl for j in dates):return None
    d=np.diff(np.log([cl[j] for j in dates]))
    r=d[-12:];step=(np.sign(r).astype(int)*(1+(np.abs(r)>np.median(np.abs(d[:-12]))))).tolist()
    e=parse(step)
    assert e==[v for v in parse(step+[2,2]) if v[0]<=12]
    age=12-(e[-1][0] if e else 0)
    signs=[s for j,s in e];ord=([0,0]+signs)[-2:];rev=([0,0]+sorted(signs))[-2:]
    return np.r_[r[-1],sum(r[-3:]),sum(r),sum(np.abs(r)),age/12,len(e)/12,
                 sum(signs)/12,ord,ord[0]*ord[1],rev,rev[0]*rev[1]]
a=token(o[60],D)
if a is not None:
    DD=D.copy();DD[t[60]]*=10
    np.testing.assert_equal(token(o[60],DD),a)
    np.testing.assert_allclose(token(o[60],{k:v*5 for k,v in D.items()}),a,atol=1e-12)
F=[token(j,D) for j in o];ok=np.array([v is not None for v in F]);A=np.array([v if v is not None else np.zeros(13) for v in F])
Y=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
M={"CUT":q.copy(),"boundaries":q.copy(),"bag":q.copy(),"ordered":q.copy(),"canonical_sort":q.copy()}
fields={"boundaries":A[:,:6],"bag":A[:,:7],"ordered":A[:,:10],"canonical_sort":np.c_[A[:,:7],A[:,10:]]}
fitted={}
for yr in range(2017,2022):
    boundary=int(np.datetime64(str(yr),"s").astype(int));tr=ok&(t<boundary-48*H);ev=ok&(Y==yr)
    fitted[yr]=[int(sum(tr)),int(sum(ev)) if sum(tr)>=500 else 0]
    if sum(tr)>=500 and ev.any():
        for key,F in fields.items():M[key][ev]=fit(F,q,y,tr,ev)
_,g=np.unique(t//(7*24*H),return_inverse=True)
J=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
rg=np.random.default_rng(20261215);ix=rg.integers(len(J),size=(1000,len(J)));z=J[ix].sum(1)
B=(q>p)==y
def ba(h,a):return float((h[a&y].mean()+h[a&~y].mean())/2)
W={};Hs={}
for key,w in M.items():
    h=(w>p)==y;Hs[key]=h;v=h.astype(int)-B.astype(int)
    N=np.c_[np.bincount(g,weights=v*y),np.bincount(g,weights=v*~y)]
    ci=100*np.quantile((N[ix].sum(1)/z).mean(1),[.025,.975])
    W[key]=dict(ba=ba(h,np.ones(len(y),bool)),brier=float(np.square(w-y).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_pp=ci.tolist(),annual={int(yr):ba(h,Y==yr) for yr in np.unique(Y)})
print(json.dumps(dict(n=len(y),eligible=int(sum(ok)),reference=REF,source=PIN,fit_sizes=fitted,scores=W,
   chronological_vs_sorted_changed=int(sum(Hs["ordered"]!=Hs["canonical_sort"]))),indent=2))
