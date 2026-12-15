import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));u=src.read_bytes()
assert hashlib.sha256(u).hexdigest()=="d610dbdfebbd7f000db7a52c3effdfc320e26d713ea46414905609a7908cfe25"
s=u.decode();exec(compile(s[:s.index('\nout={}')],str(src),'exec'))
from scipy.special import logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
w0=(o>=np.datetime64('2005'))&(t<np.datetime64('2009'))
w1=(o>=np.datetime64('2010'))&(t<np.datetime64('2014'))
n=min(sum(w0),sum(w1))
def trim(w):
 z=np.zeros(len(y),bool);z[np.flatnonzero(w)[-n:]]=True;return z
a=fit(U,trim(w0));b=fit(U,trim(w1))
d=(a>.5)!=(b>.5)
lr=np.abs(logit(a)); rr=np.abs(logit(b))
T=(o>=np.datetime64('2014'))&(t<np.datetime64('2019'))&d
E=(o>=np.datetime64('2019'))&(t<np.datetime64('2022'))
assert o[E].min()>t[T].max() and sum(E)==756
F=np.c_[lr,rr,np.sign(logit(b)),U[:,3]]
switch={}
for i in [3,4]:
 x=F[:,:i];sc=StandardScaler().fit(x[T])
 q=LogisticRegression(C=.1,max_iter=500).fit(sc.transform(x[T]),((b>.5)==y)[T])
 swap=(q.predict_proba(sc.transform(x))[:,1]>.5)&d;switch[i]=np.where(swap,b,a)
A=dict(old=a,second=b,margin=np.where(rr>lr,b,a),router=switch[3],vol=switch[4],
       oracle=np.where(((a>.5)!=y)&((b>.5)==y),b,a))
R={k:score(E,v,a>.5) for k,v in A.items()}
C=[np.flatnonzero(E&(M==m)) for m in np.unique(M[E])]
bs=np.random.default_rng(42).integers(len(C),size=(4096,len(C)))
base=(a>.5)==y
w=np.stack([np.bincount(y[c].astype(int),minlength=2) for c in C])
den=w[bs].sum(1)
for k,p0 in A.items():
 h=(p0>.5)==y; delta=h.astype(int)-base.astype(int)
 t=np.stack([np.bincount(y[c].astype(int),weights=delta[c],minlength=2) for c in C])
 R[k]['CIpp']=np.quantile(50*(t[bs].sum(1)/den).sum(1),[.025,.975]).tolist()
print(json.dumps(dict(n_train_base=int(n),routing_train=int(T.sum()),monitor=int(E.sum()),monitor_disagreement=int((E&d).sum()),arms=R),indent=2))
