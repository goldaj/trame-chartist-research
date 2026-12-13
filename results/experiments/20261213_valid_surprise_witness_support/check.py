from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t=d["t"]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
c=Path("exotic54/private_predictions.npz")
assert sha256(c.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
a=np.load(c)
ht,hp,hy=[a[k] for k in ("t","cut","y")]
assert np.all(np.diff(ht)>0) and ht.max()<tr.END
wanted=t[:,None]-tr.DAY+np.arange(-24,0)[None,:]*tr.H1
i=np.minimum(np.searchsorted(ht,wanted),len(ht)-1)
ok=(ht[i]==wanted).all(1)
assert np.all(ht[i[ok]]<t[ok,None]-tr.DAY)
obs,pro=hy[i],hp[i]
m=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()>=90:adj|=ev
before=(obs-pro)[adj]
labels=obs[adj]
place=np.broadcast_to(np.arange(24),before.shape).copy()
for row,(y,p) in enumerate(zip(labels,place)):
    for start in (0,12):
        for label in (False,True):
            inds=np.flatnonzero(y[start:start+12]==label)+start
            p[inds]=inds[::-1]
assert np.array_equal(np.take_along_axis(labels,place,axis=1),labels)
after=np.take_along_axis(before,place,axis=1)
assert np.allclose((before**2).sum(1),(after**2).sum(1))
ix=np.argsort(-abs(before),axis=1,kind="stable")[:,:2]
to=np.take_along_axis(place,ix,axis=1)
a=abs(np.take_along_axis(before,ix,axis=1))
assert np.array_equal(ix>=12,to>=12)
d=((to>=18)*a).sum(1)-((ix>=18)*a).sum(1)
b=np.abs(d)>1e-12
year=t[adj].astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
print(json.dumps(dict(n=len(d),changed=int(b.sum()),up=int((d>1e-12).sum()),down=int((d<-1e-12).sum()),ties=int((np.sort(abs(before),axis=1)[:,-2]==np.sort(abs(before),axis=1)[:,-3]).sum()),years={int(j):[int((year==j).sum()),int(((year==j)&b).sum())] for j in np.unique(year)})))
