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
    V=np.stack(masks)
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    e=b!=y
    W=np.zeros(len(y));W[ev]=.5/np.bincount(y[ev].astype(int),minlength=2)[y[ev].astype(int)]
    T=np.zeros(len(y));T[warm]=.5/np.bincount(y[warm].astype(int),minlength=2)[y[warm].astype(int)]
    fitV=V[:,warm].astype(float)
    ref=float(W@~e);train_ref=float(T@~e)
    def greed(wt):
       ids=[];w=wt.copy()
       for _ in range(40):
          scores=fitV@w
          scores[ids]=-1
          i=int(np.argmax(scores));ids.append(i)
          w[V[i,warm]]=0
       return ids+[i for i in range(len(V)) if i not in ids]
    known=greed(T[warm]*e[warm])
    opportunity=greed(np.ones(int(warm.sum())))
    skill=np.argsort(-(fitV@((2*e[warm].astype(int)-1)*T[warm])),kind='stable').tolist()
    klist=[1,3,5,10,20,40,len(V)]
    allvote=V.any(axis=0);full=float(W@(e&allvote))
    tr_full=float(T@(e&allvote))
    valV=V[:,ev];yb=y[ev];eb=e[ev];wt=W[ev]
    def calc(ids):
       row={}
       for k in klist:
          subset=ids[:k]
          m=V[subset].any(axis=0);f=m&e
          maj=V[subset].sum(axis=0)*2>k+1
          assert np.all(~maj|m)
          gain=float(W@f)
          row[k]=dict(oracle=float(ref+gain),train_oracle=float(train_ref+T@f),
            capture=gain/full,train_capture=float(T@f/tr_full),
            repairs=[int((f&ev&(y==c)).sum()) for c in (False,True)],
            majority=float(W@((b^maj)==y)))
       return row
    rng=np.random.default_rng(20261214)
    witnesses={k:[] for k in klist}
    for _ in range(64):
       seq=rng.permutation(len(V))
       for k in klist:
          sub=valV[seq[:k]]
          o=ref+float(wt@(sub.any(axis=0)&eb))
          maj=sub.sum(axis=0)*2>k+1
          witnesses[k].append((o,float(wt@((b[ev]^maj)==yb))))
    rs={k:dict(oracle=np.quantile(np.array(v)[:,0],[.025,.5,.975]).tolist(),majority=np.quantile(np.array(v)[:,1],[.025,.5,.975]).tolist()) for k,v in witnesses.items()}
    return dict(n=int(ev.sum()),train=int(warm.sum()),experts=len(V),reference=ref,train_reference=train_ref,
         order_train_errors=[used[i] for i in known[:40]],order_train_mask=[used[i] for i in opportunity[:40]],order_train_skill=[used[i] for i in skill[:40]],
         error_cover=calc(known),opportunity_cover=calc(opportunity),individual=calc(skill),random=rs)
root,reg,maps=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
assert sha(maps)=='429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},allow_nan=False))
