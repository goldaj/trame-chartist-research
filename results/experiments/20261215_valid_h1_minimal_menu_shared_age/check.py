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

def sigmoid(z):return 1/(1+np.exp(-np.clip(z,-30,30)))
def learner(features,tar):
    tr=train&(n>0)
    X=features[tr]; u=X.mean(0); sig=np.maximum(X.std(0),1e-8)
    Z=np.c_[np.ones(len(t)),(features-u)/sig]
    Xt=Z[tr]; yt=(ref[tr]!=tar[tr])
    wclass=np.where(tar[tr],1/(tar[train].mean()),1/(~tar[train]).mean())
    wclass=wclass/wclass.mean()
    w=np.zeros(Xt.shape[1])
    for _ in range(100):
        p0=sigmoid(Xt@w)
        w-=.25*((Xt.T@((p0-yt)*wclass))/len(Xt)+.10*np.r_[0,w[1:]])
    return sigmoid(Z@w)
M=t[mon].astype('datetime64[s]').astype('datetime64[M]')
B=np.asarray([M==m for m in np.unique(M)],dtype=int)
J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
ym=y[mon]; wrong=(ref!=y)[mon]
def ba(H):return float(50*(H[ym].mean()+H[~ym].mean()))
def ci(d):
    x=50*((B@(d*ym))[J].sum(1)/(B@ym)[J].sum(1)+(B@(d*~ym))[J].sum(1)/(B@~ym)[J].sum(1))
    return np.quantile(x,[.025,.975]).tolist()
def auc(score,truth):
    v=np.sort(score[~truth]);p=score[truth]
    return float((np.searchsorted(v,p,'left')+np.searchsorted(v,p,'right')).mean()/(2*len(v)))
def report(p,threshold):
    flip=(p[mon]>threshold)&(n[mon]>0)
    hit=(~wrong)^flip
    d=hit.astype(int)-(~wrong)
    fixes=wrong&flip
    return dict(threshold=float(threshold),score=ba(hit),flips=int(sum(flip)),fixed=int(sum(fixes)),
                harmed=int(sum(flip&~wrong)),interval=ci(d),conditional_oracle=ba((~wrong)|fixes))
out=dict(n=int(sum(mon)),train=int(sum(train)),cut=ba(~wrong),disagreements=int(sum(n[mon]>0)),result={})
X=np.c_[ref,n]
for name,K in [('vote_only',X),('with_age',np.c_[X,np.log1p(np.minimum(age,8))])]:
    score=learner(K,y)
    altered=y.copy();altered[mon]=~altered[mon]
    np.testing.assert_array_equal(score,learner(K,altered))
    tr=sorted(score[train&(n>0)],reverse=True)
    b=int(np.floor(.05*int(train.sum())))
    threshold=(tr[b-1]+tr[b])/2
    keep=n[mon]>0
    out['result'][name]=dict(AUC=auc(score[mon][keep],wrong[keep]),strict=report(score,.5),budget=report(score,threshold),
                             stress_train_count=int(sum(train&(n>0)&(score>threshold))))
print(json.dumps(out,indent=2))
