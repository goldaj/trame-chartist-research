import hashlib,json
from pathlib import Path
import numpy as np
P=Path('daily39/private_predictions.npz')
assert hashlib.sha256(P.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
DAY=86400
with np.load(P) as z:
    t,y,p,s=(z[k].reshape(-1) for k in ('t','y','additive','prior'))
assert len(y)==1826 and len(t)==len(p)==len(s)==len(y) and np.all(np.diff(t)==DAY)
assert t[-1]<1640995200 and set(y)=={0,1}
base=p>s

def moves(t,y,base):
    out=np.zeros((3,len(y)))
    for i in range(len(y)):
        r=int(np.searchsorted(t,t[i]-DAY))
        if r<60:
            continue
        def gaps(a,b):
            alive=y[a:b]; d=base[a:b]
            neg=(alive==0); pos=~neg
            if min(neg.sum(),pos.sum())<10:
                return 0.,0.
            fp=(neg & d).sum(); fn=(pos & ~d).sum()
            return fp/neg.sum()-fn/pos.sum(),2*(fp-fn)/60
        out[0,i],out[1,i]=gaps(r-60,r)
        if r>=120:
            out[2,i]=gaps(r-120,r-60)[0]
    return 0.025*out

dd=moves(t,y,base)
for test_i in [60,61,62,121,300,1825]:
    y2=y.copy(); y2[test_i-1:]=1-y2[test_i-1:]; b2=base.copy(); b2[test_i-1:]=~b2[test_i-1:]
    assert np.array_equal(dd[:,:test_i+1],moves(t,y2,b2)[:,:test_i+1])
a=np.tile([0,0,1,1],30)
bb=np.tile([False,True,False,True],30)
tt=np.arange(120)*DAY
assert moves(tt,a,bb)[0,-1]==0
assert moves(tt,a,~a.astype(bool))[0,-1]==0
assert moves(tt,a,np.ones(120,dtype=bool))[0,-1]==0.025
months=(t.astype('datetime64[s]').astype('datetime64[M]')).astype(int)
uniq,mi=np.unique(months,return_inverse=True)
rng=np.random.default_rng(413)
sampling=rng.integers(len(uniq),size=(3000,len(uniq)))
n=np.stack([np.bincount(mi,weights=y==c) for c in [0,1]])
nb=n[:,sampling].sum(axis=-1)
assert np.all(nb)
def compare(q,d,ref,cl):
    raw=d==y; good=ref==y
    delta=raw.astype(int)-good
    dn=np.stack([np.bincount(mi,weights=delta*(y==c)) for c in [0,1]])
    x=((dn[:,sampling].sum(axis=-1)/nb).mean(axis=0))*100
    return dict(ba=float(np.mean([raw[y==c].mean() for c in [0,1]])*100),
      brier=float(np.mean((q-y)**2)),net_counts=[[int(np.sum((y==c)&raw&~good)),int(np.sum((y==c)&~raw&good))] for c in [0,1]],
      delta_ci=np.quantile(x,[.025,.975]).tolist(),adjusted=int(cl))
out={'twin':compare(p,base,base,0)}
for nm,m in zip(('dual','raw','delayed'),dd):
    q=np.clip(p-m,0,1)
    out[nm]=compare(q,q>s,base,np.count_nonzero(m))
print(json.dumps(out,sort_keys=True))
