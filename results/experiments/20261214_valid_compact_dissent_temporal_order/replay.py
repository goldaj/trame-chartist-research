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
    pick={'H':[720,765,747,435,752,653,596,739,743,735],'D':[681,550,437,635,532,612,703,329,589,445]}[h]
    masks=[];used=[]
    for row in sorted(M['candidates'],key=lambda x:x['id']):
       i=row['id']; spec=D.get(str(i))
       if i not in pick:continue
       assert spec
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
    V=np.stack(masks);assert set(used)==set(pick)
    frac=V.mean(axis=0);eligible=V.any(axis=0)
    z=np.full((len(t),6),np.nan)
    for j in range(6,len(t)):
       if t[j]-t[j-6]==6*step:
          z[j]=np.mean(V[:,j-6:j]!=V[:,j,None],axis=0)
    permutation=[0,5,1,4,2,3]
    zp=z[:,permutation];ok=np.isfinite(z).all(axis=1)
    assert np.allclose(z[ok].std(axis=1),zp[ok].std(axis=1)) and np.allclose(z[ok].mean(axis=1),zp[ok].mean(axis=1))
    holes=int((ev&~ok).sum()); ev&=ok
    X=np.column_stack([b.astype(float),frac,abs(B-p)])
    S=np.column_stack([X,z.mean(axis=1),z.std(axis=1)])
    D1=np.column_stack([S,z[:,3:].mean(axis=1)-z[:,:3].mean(axis=1)])
    D0=np.column_stack([S,zp[:,3:].mean(axis=1)-zp[:,:3].mean(axis=1)])
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    e=b!=y;fit=warm&eligible&ok; test=ev&eligible;Y=y[ev]
    W=np.zeros(len(y));W[ev]=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    ref=float(W@~e)
    g=np.unique((t[ev]-step).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    blocks=np.random.default_rng(20261214).integers(g.max()+1,size=(2048,g.max()+1))
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    out=dict(n=int(ev.sum()),holes=holes,experts=used,eligible=int(test.sum()),reference=ref,train=int(fit.sum()),arms={})
    w=(.5*fit.sum()/np.bincount(y[fit].astype(int),minlength=2))[y[fit].astype(int)]
    for name,F in (("current",X),("unordered",S),("chronological",D1),("permuted",D0)):
       norm=StandardScaler().fit(F[fit])
       model=LogisticRegression(C=.1,max_iter=500,tol=1e-8,solver='liblinear',random_state=20261214).fit(norm.transform(F[fit]),e[fit],sample_weight=w)
       pr=model.predict_proba(norm.transform(F[test]))[:,1]
       flip=np.zeros(len(t),bool);flip[test]=pr>.5
       d=((b[ev]^flip[ev])==Y).astype(int)-(b[ev]==Y).astype(int)
       accum=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
       ci=np.quantile(.5*(accum[:,blocks].sum(axis=-1)/den[:,blocks].sum(axis=-1)).sum(axis=0),[.025,.975])
       out['arms'][name]=dict(ba=float(ref+W[ev]@d),rep=int(sum(d>0)),harm=int(sum(d<0)),ci=ci.tolist(),brier=float(np.average((pr-e[test])**2,weights=W[test])))
    return out
root,reg,maps=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
assert sha(maps)=='429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},allow_nan=False))
