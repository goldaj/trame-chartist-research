from pathlib import Path
import hashlib,json,sys
import numpy as np
from sklearn.linear_model import LogisticRegression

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
    V=np.stack(masks)
    eligibility=V.any(axis=0)
    fit=warm&eligibility; test=ev&eligibility
    X=np.column_stack([b.astype(float),V.mean(axis=0)])
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    e=b!=y; trainweight=(.5*warm.sum()/np.bincount(y[warm].astype(int),minlength=2))[y.astype(int)]
    Y=y[ev]; w=(.5/np.bincount(Y.astype(int),minlength=2))[Y.astype(int)]
    wg=np.zeros(len(t));wg[ev]=w
    ref=(~e[ev])@w
    g=np.unique((t[ev]-step).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    blocks=np.random.default_rng(20261214).integers(g.max()+1,size=(2048,g.max()+1))
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    out=dict(n=len(Y),fit=int(fit.sum()),eligible=int(test.sum()),reference=float(ref),experts=len(used),arms={})
    for name,penalty,ids in (("majority",None,False),("fraction_l2","l2",False),("individual_l1","l1",True),("individual_l2","l2",True)):
       coef=0; pp=None
       if penalty is None:
          flip=V.sum(axis=0)*2>len(V)+1
       else:
          A=np.column_stack([X,V.T]) if ids else X
          model=LogisticRegression(C=.1,max_iter=500,tol=1e-8,l1_ratio=float(penalty=='l1'),solver='liblinear',random_state=20261214).fit(A[fit],e[fit],sample_weight=trainweight[fit])
          assert model.n_iter_[0]<500
          coef=int(np.count_nonzero(model.coef_[0,2:]))
          pp=model.predict_proba(A[test])[:,1]
          flip=np.zeros(len(t),bool);flip[test]=pp>.5
       d=((b[ev]^flip[ev])==Y).astype(int)-(b[ev]==Y).astype(int)
       accum=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
       ci=np.quantile(.5*(accum[:,blocks].sum(axis=-1)/den[:,blocks].sum(axis=-1)).sum(axis=0),[.025,.975])
       out['arms'][name]=dict(ba=float(ref+w@d),rep=int(sum(d>0)),harm=int(sum(d<0)),ci=ci.tolist(),brier=float(np.average((pp-e[test])**2,weights=wg[test])) if pp is not None else None, n_weight=coef)
    return out
assert np.array_equal(rank(np.array([-1,1,1,3]),np.array([False,True,True,False])),[0,1,1,1])
root,reg,maps=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
assert sha(maps)=='429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},allow_nan=False))
