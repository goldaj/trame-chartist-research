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
exec(k.replace(hook,"    DATA.update(t=t[mon],y=y[mon],votes={k:p[mon]>pr[mon] for k,(_,p) in HITS.items()})"),{'__name__':'__main__','DATA':A})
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
exec(e.replace('        R[name]=',"        DATA[name]=(t[test],y[test],q[test]>p[test],S['decaying'][0][test,2:].sum(1)>.5)\n"+'        R[name]='),g)
g['selftest']()
g['evaluate'](B,'H1',c,f)
t=A['t'];y=A['y'];ref=A['votes']['CUT']
for a,b,c,_ in P.values():
    np.testing.assert_array_equal(t,a);np.testing.assert_array_equal(y,b);np.testing.assert_array_equal(ref,c)
V=np.array(list(A['votes'].values()));Z=np.array([v[3] for v in P.values()])
S=np.vstack((V,Z));assert len(S)==7 and len(y)==17520
assert len({r.tobytes() for r in S})==7
assert all(r.any() and (~r).any() for r in S)
assert not any(np.all(a!=b) for i,a in enumerate(S) for b in S[i+1:])

assert np.all(t<1640995200)
names=list(A['votes'])+list(P)
vote=S[[names.index(n) for n in ('aligned','shift12','motion')]]
n=(vote!=ref).sum(0)
age=np.zeros(len(t),int)
for i in range(len(t)):
    if n[i]:
        age[i]=1+(age[i-1] if i and t[i]==t[i-1]+3600 else 0)
bins=np.where(age<=1,0,np.where(age<=3,1,2))
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
train=Y==2020; mon=Y==2021
assert np.max(t[train])<np.min(t[mon]) and sum(mon)==8760
wt=np.where(y,50/sum(y[train]),50/sum(~y[train]))
labels=(ref!=y)
def fit(cells,tar):
    w=np.where(tar,50/sum(tar[train]),50/sum(~tar[train]))
    keys=np.unique(cells[n>0])
    score=[]
    for j in keys:
        I=train&(cells==j)&(n>0)
        count=int(sum(I)); gain=float(np.dot(w[I],np.where(ref[I]!=tar[I],1,-1)))
        score.append(dict(cell=int(j),train=count,gain=gain,activate=bool(count>=75 and gain>0)))
    return score
M=t[mon].astype('datetime64[s]').astype('datetime64[M]')
B=np.asarray([M==m for m in np.unique(M)])
J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
ym=y[mon]; err=labels[mon]
def ba(H):return float(50*(H[ym].mean()+H[~ym].mean()))
def ci(d):
    x=50*((B@(d*ym))[J].sum(1)/(B@ym)[J].sum(1)+(B@(d*~ym))[J].sum(1)/(B@~ym)[J].sum(1))
    return np.quantile(x,[.025,.975]).tolist()
def evaluate(cells):
    config=fit(cells,y)
    altered=y.copy();altered[mon]=~altered[mon]
    assert config==fit(cells,altered)
    active=[x['cell'] for x in config if x['activate']]
    flip=np.isin(cells[mon],active)&(n[mon]>0)
    fixed=err&flip; harmed=(~err)&flip
    hit=(~err)^flip
    d=hit.astype(int)-(~err)
    return dict(score=ba(hit),flips=int(sum(flip)),fixed=int(sum(fixed)),harmed=int(sum(harmed)),
                interval=ci(d),conditional_oracle=ba((~err)|fixed),config=config,activated_labels=active)
base=4*ref.astype(int)+n
out=dict(n=int(sum(mon)),train=int(sum(train)),cut=ba(~err),
         vote_only=evaluate(base),vote_with_age=evaluate(3*base+bins))
print(json.dumps(out,indent=2))
