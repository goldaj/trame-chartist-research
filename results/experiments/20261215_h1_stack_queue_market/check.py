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
def parse(r,fifo):
    pending=[];closures=[]
    for i,x in enumerate(r,1):
        if not x:continue
        if pending and pending[0][1]!=x:
            j,s=pending.pop(0 if fifo else -1)
            closures.append((i,s*(i-j)/9))
        else:pending.append((i,x))
    return closures,len(pending)
def describe(E):
    if not E:return [0,0],[0,0]
    x=np.array([v for j,v in E]);w=np.arange(1,len(x)+1)
    return [x.mean(),float(x@w/w.sum())],[x.mean(),float(np.sort(x)@w/w.sum())]
def token(a,cl):
    dates=a-H*np.arange(33,-1,-1)
    if not all(j in cl for j in dates):return None
    d=np.diff(np.log([cl[j] for j in dates]))
    r=d[-9:];step=(np.sign(r).astype(int)*(np.abs(r)>np.median(np.abs(d[:-9])))).tolist()
    e,p=parse(step,True);s,k=parse(step,False)
    assert [j for j,v in e]==[j for j,v in s] and p==k
    assert e==[v for v in parse(step+[1,1],True)[0] if v[0]<=9]
    assert s==[v for v in parse(step+[1,1],False)[0] if v[0]<=9]
    f,fs=describe(e);l,ls=describe(s)
    return np.r_[r[-1],sum(r[-3:]),sum(r),sum(np.abs(r)),len(e)/9,p/9,f,l,fs,ls]
a=token(o[60],D)
if a is not None:
    DD=D.copy();DD[t[60]]*=10
    np.testing.assert_equal(token(o[60],DD),a)
    np.testing.assert_allclose(token(o[60],{k:v*5 for k,v in D.items()}),a,atol=1e-12)
F=[token(j,D) for j in o];ok=np.array([v is not None for v in F]);A=np.array([v if v is not None else np.zeros(14) for v in F])
Y=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
M={"CUT":q.copy(),"boundaries":q.copy(),"fifo":q.copy(),"lifo":q.copy(),"ordered":q.copy(),"canonical_sort":q.copy()}
fields={"boundaries":A[:,:6],"fifo":A[:,:8],"lifo":np.c_[A[:,:6],A[:,8:10]],"ordered":A[:,:10],"canonical_sort":np.c_[A[:,:6],A[:,10:]]}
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
