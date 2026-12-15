from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def file(i,h):
    s=Path(sys.argv[i]).read_bytes()
    assert sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()==h
    return s.decode()
k=file(1,'d36379e4cc53c570f6e37dbd7f8d5658278af0d3')
b=file(2,'10c6180e85ec6d893f128f902da9568d4825835b')
e=file(3,'db398c6201313831583e1eb98004c5a69d975803')
A={}
hook='    print(json.dumps(out,indent=2))'
assert k.count(hook)==1
exec(k.replace(hook,"    DATA.update(t=t[mon],y=y[mon],margin=(q-pr)[mon],votes={k:p[mon]>pr[mon] for k,(_,p) in HITS.items()})"),{'__name__':'__main__','DATA':A})
B={'__name__':'__lib__'}
exec(b,B)
c,f=B['read']('H1',Path('input'),3600)
use=c<B['END'];c,f=c[use],f[use]
assert sha256(c.astype('<i8').tobytes()+f.astype('<f8').tobytes()).hexdigest()==B['PIN']
orig=B['load_all']
def own(*args):
    t,h,y,q,p,test,ok,train,F,amp,ao=orig(*args)
    return t,h,y,q,p,test,ok,train&(t>=1546300800),F,amp,ao
B['load_all']=own
P={}
g={'__name__':'__lib__','DATA':P}
assert e.count('        R[name]=')==1
exec(e.replace('        R[name]=',"        DATA[name]=(t[test],y[test],q[test]>p[test],S['decaying'][0][test,2:].sum(1)>.5,S['decaying'][0][test,2:].sum(1))\n"+'        R[name]='),g)
g['selftest']()
g['evaluate'](B,'H1',c,f)
t=A['t'];y=A['y'];ref=A['votes']['CUT']
for a,b,c,_,_p in P.values():
    np.testing.assert_array_equal(t,a);np.testing.assert_array_equal(y,b);np.testing.assert_array_equal(ref,c)
V=np.array(list(A['votes'].values()));Z=np.array([v[3] for v in P.values()])
S=np.vstack((V,Z));assert len(S)==7 and len(y)==17520
assert len({r.tobytes() for r in S})==7
assert all(r.any() and (~r).any() for r in S)
assert not any(np.all(a!=b) for i,a in enumerate(S) for b in S[i+1:])
native=(V==y).any(0);alt=(np.vstack((ref,Z))==y).any(0);both=native|alt
cons=(V==ref).all(0); flip=(Z!=ref).any(0)
assert np.all(~native<=cons)
ZP=np.array([v[4] for v in P.values()])
assert np.all(np.diff(t)>0)
j1=np.searchsorted(t,t-3600);j24=np.searchsorted(t,t-86400)
valid=(t[j1]==t-3600)&(t[j24]==t-86400)
go=cons&(Z!=ref).any(0)&valid
start=int(np.datetime64('2021-01-01','s').astype(int))
train=go&(t<start-3600)&(np.arange(len(t))>=24)
test=t>=start
eligible=test&go
assert t[train].max()<t[test].min()-3600
T=y!=ref
raw=np.c_[A['margin'],ZP.T-.5]
orient=np.where(ref,-1,1)[:,None]
def lag(h):
   j=j1 if h==1 else j24
   z=np.zeros_like(raw);z[valid]=raw[valid]-raw[j[valid]]; return z
F={'current':raw,'delta_hour':np.c_[raw,lag(1)],'delta_day':np.c_[raw,lag(24)]}
hi=lambda x:1/(1+np.exp(-np.clip(x,-30,30)))
w=np.where(T[train],.5/T[train].mean(),.5/(~T[train]).mean())
ytest=y[test]; refhit=(ref==y)[test]
def ba(h):return float(50*(h[ytest].mean()+h[~ytest].mean()))
out=dict(n=int(sum(test)),train=int(sum(train)),eligible=int(sum(eligible)),cut=ba(refhit),policies={})
M=t[test].astype('datetime64[s]').astype('datetime64[M]')
Zm=np.array([M==j for j in np.unique(M)],int)
ids=np.random.default_rng(20261215).integers(len(Zm),size=(2000,len(Zm)))
D=(Zm@ytest)[ids].sum(1);E=(Zm@~ytest)[ids].sum(1)
for key,f in F.items():
    f=f*orient
    m=f[train].mean(0);sd=np.maximum(f[train].std(0),1e-10)
    X=np.c_[np.ones(len(t)),np.clip((f-m)/sd,-6,6),ref.astype(int)]
    A0=X[train];coef=np.zeros(A0.shape[1]);reg=np.r_[0,np.repeat(.1,len(coef)-1)]
    for _ in range(120):
        coef-=.15*(A0.T@((hi(A0@coef)-T[train])*w)/len(w)+reg*coef)
    prob=hi(X@coef)
    g=(eligible&(prob>.55))[test]
    h=refhit^g;delta=h.astype(int)-refhit
    pp=prob[eligible];yy=T[eligible]
    pair=pp[yy,None]-pp[~yy][None,:]
    auc=float(((pair>0)+.5*(pair==0)).mean())
    out['policies'][key]=dict(ba=ba(h),oracle=ba(refhit|g),auc=auc,moves=int(sum(g)),repair=int(sum(g&~refhit)),
        harm=int(sum(g&refhit)),ci=np.quantile(50*((Zm@(delta*ytest))[ids].sum(1)/D+(Zm@(delta*~ytest))[ids].sum(1)/E),[.025,.975]).tolist())
print(json.dumps(out,indent=2))
