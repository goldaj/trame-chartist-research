from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys,numpy as np
PINS=('d5919ed5721883589b12690816da684df69a2d22','dbdaa00565a790f85bd0f9d5342c33a74def7d29')
base,source,parent1,parent2=sys.argv[1:]
taps=[]
for j,(parent,pin) in enumerate(zip((parent1,parent2),PINS)):
 raw=Path(parent).read_bytes()
 assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==pin
 p=raw.decode()
 p=p.replace(" return dict(n=len(i)"," TAP[B['START']]=(t[i],yy,b,seen[i],hit,M,sd[i],abs(q[i]-p[i])>np.median(abs(q[train]-p[train])))\n return dict(n=len(i)")
 A={'__name__':'__replay__','TAP':{}};exec(p,A)
 sys.argv=[parent,base,source];o=StringIO()
 with redirect_stdout(o):A['main']()
 r=json.loads(o.getvalue())
 expected=(((202,191),(177,191)),((204,193),(141,170)))[j]
 for k,dt in enumerate(('2021-01-01','2021-07-01')):
  x=r[dt]['arms']['clock'];assert (x['repair'],x['harm'])==expected[k]
 taps.append(A['TAP'])
out={}
for td,X in taps[0].items():
 t,y,b,aa,sa,M,side,marg=X
 other=taps[1][td];Y=other[1];B=other[2];bb=other[3];sb=other[4]
 assert np.array_equal(t,other[0]) and np.array_equal(y,Y) and np.array_equal(b,B)
 def flips(h):return h!=b
 C=flips(sa['clock']);D=flips(sb['clock'])
 witness=np.logical_or.reduce([flips(o[n]) for o in (sa,sb) for n in ('reverse','bare','global')])
 eligible=aa&bb&~witness
 w=np.where(y,50/y.sum(),50/(~y).sum())*(~b)
 ref=50*(b[y].mean()+b[~y].mean())
 obs=float(w@(eligible&(C|D)))
 key=(2*M.astype(int)+side)*2+marg
 mask=C.astype(int)+2*D
 groups=[np.flatnonzero(eligible&(key==k)) for k in np.unique(key[eligible])]
 rng=np.random.default_rng(20261215);v=np.zeros(1000)
 for g in groups:
  v+=np.asarray([w[g]@(rng.permutation(mask[g])>0) for _ in v])
 unique=lambda c,e:int((~b&c&e).sum())
 out[str(np.datetime64(int(td),'s').astype('datetime64[D]'))]=dict(n=len(t),common=int((aa&bb).sum()),ref=ref,
   size_repairs=unique(C,True),rhythm_repairs=unique(D,True),overlap_repairs=unique(C&D,True),
   witness_ceiling=float(ref+w@witness),union_ceiling=float(ref+w@(C|D|witness)),
   size_only_unique=unique(C&~D,~witness),rhythm_only_unique=unique(D&~C,~witness),
   both_unique=unique(C&D,~witness),common_increment=obs,median=float(np.median(v)),p95=float(np.quantile(v,.95)),at_least=int((v>=obs-1e-12).sum()))
print(json.dumps(out,indent=2))
