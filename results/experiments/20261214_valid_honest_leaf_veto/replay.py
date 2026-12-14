from pathlib import Path
import hashlib,json,sys
import numpy as np
from sklearn.tree import DecisionTreeClassifier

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
    b=B>p; MID=1514764800; o=t-step; warm=(o>=1483228800)&(t<MID); ev=o>=START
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
    ALL=np.stack(masks)
    w=np.ones(int(warm.sum()));M0=ALL[:,warm].astype(float);pick=[]
    for _ in range(10):
       scores=M0@w;scores[pick]=-1
       j=int(np.argmax(scores));pick.append(j);w[ALL[j,warm]]=0
    V=ALL[pick];frac=V.mean(axis=0);eligible=V.any(axis=0)
    past=np.full(len(t),np.nan)
    for j in range(6,len(t)):
       if t[j]-t[j-6]==6*step:past[j]=frac[j-6:j].mean()
    ok=np.isfinite(past);holes=int((ev&~ok).sum()); ev&=ok
    X=np.column_stack([b.astype(float),frac,abs(B-p),past])
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    e=b!=y;fit=warm&eligible&ok; test=ev&eligible;Y=y[ev]
    cal=(o>=MID)&(t<START)&ok
    assert t[fit].max()<o[cal].min() and t[cal].max()<o[ev].min()
    w=(.5*fit.sum()/np.bincount(y[fit].astype(int),minlength=2))[y[fit].astype(int)]
    model=DecisionTreeClassifier(max_leaf_nodes=8,min_samples_leaf=80 if h=='H' else 25,random_state=20261214).fit(X[fit],e[fit],sample_weight=w)
    proba=np.zeros(len(t));leaf=np.full(len(t),-1)
    proba[ok]=model.predict_proba(X[ok])[:,1];leaf[ok]=model.apply(X[ok])
    proposal=eligible&ok&(proba>.5)
    leaves=np.unique(leaf[fit&proposal])
    rng=np.random.default_rng(20261214)
    def scoring(mask):
       g=np.unique(o[mask].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
       blocks=rng.integers(g.max()+1,size=(2048,g.max()+1))
       yy=y[mask]
       den=np.stack([np.bincount(g,weights=(yy==s)) for s in (False,True)])
       wt=.5/np.bincount(yy.astype(int),minlength=2)[yy.astype(int)]
       def stat(fl):
          d=fl[mask].astype(int)*(2*e[mask].astype(int)-1)
          accum=np.stack([np.bincount(g,weights=d*(yy==s)) for s in (False,True)])
          ci=np.quantile(.5*(accum[:,blocks].sum(axis=-1)/den[:,blocks].sum(axis=-1)).sum(axis=0),[.025,.05,.975])
          return dict(ba=float(wt@(~e[mask])+wt@d),rep=int(sum(d>0)),harm=int(sum(d<0)),ci=ci.tolist(),months=int(np.unique(g[fl[mask]]).size))
       return stat
    audit=scoring(cal);evaluator=scoring(ev)
    checks={int(i):audit(proposal&(leaf==i)) for i in leaves}
    qualified=[i for i,v in checks.items() if v["months"]>=3 and v["ci"][1]>0]
    accept=proposal&np.isin(leaf,qualified)
    majority=V.sum(axis=0)*2>len(V)+1
    return dict(n=int(ev.sum()),holes=holes,fit=int(fit.sum()),cal=int(cal.sum()),experts=[used[i] for i in pick],
          leaves=len(np.unique(leaf[fit])),proposal_leaves=len(leaves),qualified=qualified,checks=checks,
          test=dict(reference=evaluator(np.zeros(len(t),bool)),no_veto=evaluator(proposal),veto=evaluator(accept),majority=evaluator(majority)))
root,reg,maps=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
assert sha(maps)=='429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},allow_nan=False))
