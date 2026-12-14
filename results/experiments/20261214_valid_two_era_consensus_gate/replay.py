from pathlib import Path
import hashlib,json,sys
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
START=1546300800
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def rank(arr,learn):
    s=np.sort(arr[learn])
    return np.searchsorted(s,arr,side='right')/len(s)
def run(root,h,M,D):
    folder,stem,k,dig,step=REFS[h]
    f=root/folder/'private_predictions.npz';assert sha(f)==dig
    with np.load(f) as z:
       t=z['t'];assert (t<1640995200).all() and np.all(np.diff(t)>0)
       B,p=z[k],z['prior']
    b=B>p; warm=t<START; ev=t-step>=START
    assert not np.any(warm&ev)
    known={np.packbits(b[warm]).tobytes(),np.packbits(~b[warm]).tobytes()}
    masks=[];used=[]
    for row in sorted(M['candidates'],key=lambda x:x['id']):
       i=row['id']; spec=D.get(str(i))
       if not spec:continue
       f=root/f'{stem}{i:02d}'/'a/private_predictions.npz'
       assert sha(f)==row['sha256']
       with np.load(f) as z:
          assert np.array_equal(t,z['t']) and np.array_equal(B,z['base']) and np.array_equal(p,z['prior'])
          a=z['adjustable'];margin=z['cross']-z[spec['key']]
       v=np.where(a,margin>0,b);v0=v[warm]
       m=np.packbits(v0).tobytes()
       if m in known or v0.min()==v0.max() or not (a&warm&(margin!=0)).any():continue
       known.update((m,np.packbits(~v0).tobytes()))
       flip=v!=b; masks.append(flip)
       used.append(i)
    V=np.stack(masks);frac=V.mean(axis=0);eligible=V.any(axis=0)
    n_history=24 if h=='H' else 7
    past=np.full(len(t),np.nan)
    for j in range(n_history,len(t)):
       if t[j]-t[j-n_history]==n_history*step:past[j]=frac[j-n_history:j].mean()
    ok=np.isfinite(past);holes=int((ev&~ok).sum()); ev&=ok
    X=np.column_stack([b.astype(float),frac,abs(B-p),past])
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    e=b!=y; o=t-step
    MID=1514764800
    fits=warm&eligible&ok
    dates0=(o>=1483228800)&(t<MID)
    dates1=(o>=MID)&(t<START)
    tr=[fits&dates0,fits&dates1,fits]
    test=ev&eligible;Y=y[ev]
    W=np.zeros(len(y));W[ev]=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    ref=float(W@~e)
    g=np.unique(o[ev].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    blocks=np.random.default_rng(20261214).integers(g.max()+1,size=(2048,g.max()+1))
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    probs=[]
    for q in tr:
       norm=StandardScaler().fit(X[q])
       w=(.5*q.sum()/np.bincount(y[q].astype(int),minlength=2))[y[q].astype(int)]
       model=LogisticRegression(C=.1,max_iter=500,tol=1e-8,solver='liblinear',random_state=20261214).fit(norm.transform(X[q]),e[q],sample_weight=w)
       probs.append(model.predict_proba(norm.transform(X[test]))[:,1])
    p0,p1,p2=probs;mean=(p0+p1)/2; mini=np.minimum(p0,p1)
    out=dict(n=int(ev.sum()),holes=holes,experts=len(V),eligible=int(test.sum()),reference=ref,train=[int(sum(m)) for m in tr],heads_disagree=int(np.sum((p0>.5)!=(p1>.5))),arms={})
    for name,p in (("train2017",p0),("train2018",p1),("pooled",p2),("mean",mean),("both",mini)):
       flip=np.zeros(len(t),bool);flip[test]=p>.5
       d=((b[ev]^flip[ev])==Y).astype(int)-(b[ev]==Y).astype(int)
       accum=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
       ci=np.quantile(.5*(accum[:,blocks].sum(axis=-1)/den[:,blocks].sum(axis=-1)).sum(axis=0),[.025,.975])
       out['arms'][name]=dict(ba=float(ref+W[ev]@d),rep=int(sum(d>0)),harm=int(sum(d<0)),ci=ci.tolist(),brier=float(np.average((p-e[test])**2,weights=W[test])))
    return out
root,reg,maps=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
assert sha(maps)=='429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},allow_nan=False))
