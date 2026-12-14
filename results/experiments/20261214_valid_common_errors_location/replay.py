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
    masks=[];active=[];used=[]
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
       flip=v!=b; masks.append(flip);active.append(a)
       used.append(i)
    V=np.stack(masks); A=np.stack(active).any(axis=0)
    eligible=V.any(axis=0);assert np.all(~eligible|A)
    med=np.median(abs(B[warm]-p[warm])); confident=abs(B-p)>med
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    Y=y[ev];W=np.zeros(len(y));W[ev]=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    e=b!=y; repair=e&eligible; common=e&~eligible
    base=float(W@~e)
    assert abs(base+W@e-1)<1e-12
    def cell(m):
       return dict(n=int(m.sum()),true_class=[int(np.sum(m & (y==k))) for k in (False,True)],
          errors=[int(np.sum(m&e&(y==k))) for k in (False,True)],
          corrects=[int(np.sum(m&~e&(y==k))) for k in (False,True)],
          weighted_correct=float(W@(m&~e)),weighted_errors=float(W@(m&e)),
          error_rate=float((W@(m&e))/(W@m)) if m.any() else None)
    arms=dict(inactive=~A,active_unanimous=A&~eligible,dissent=eligible)
    cells={a:{c:cell(ev&v&w) for c,w in (("low",~confident),("high",confident),("all",np.ones(len(t),bool)))} for a,v in arms.items()}
    yrt=(t-step).astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    years={int(yr):{a:cell(ev&v&(yrt==yr)) for a,v in arms.items()} for yr in np.unique(yrt[ev])}
    return dict(n=int(ev.sum()),experts=len(V),reference=base,n_common=int(np.sum(ev&common)),
       n_repair=int(np.sum(ev&repair)),oracle_known=base+float(W@repair),oracle_common_only=base+float(W@common),cells=cells,years=years)
root,reg,maps=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
assert sha(maps)=='429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},allow_nan=False))
