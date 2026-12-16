from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,v,p,b=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa"); vv=run(v,"9fcfcd0815d4cd41f0c1122c5b7587e988722e39")
for u,w in zip(xx[:5],vv[:5]):np.testing.assert_array_equal(u,w)
np.testing.assert_array_equal(xx[-1]["twin"],vv[-1]["twin"])
t,y,th,test,av,P=xx
V=vv[-1]
cutoffs=[int(np.datetime64(d,"s").astype("int64")) for d in ("2020-01-01","2021-01-01","2022-01-01")]
train=test&(t>=cutoffs[0])&(t<cutoffs[1])&av
sel=test&(t>=cutoffs[1])&(t<cutoffs[2])&av
assert train.sum()==366 and sel.sum()==365 and t[train][-1]<=t[sel][0]-86400
def fit(menu,y,scope,bit=None,oracle=False):
 d=menu>th
 masks=np.array([4,2,1])@d
 c=d==y
 size=8 if bit is None else 16
 if bit is not None:masks=2*masks+bit
 table=np.zeros(size,int); support=np.bincount(masks[scope],minlength=size)
 weights=np.where(y,.5/y[scope].sum(),.5/(~y[scope]).sum())
 for ix in range(size):
  q=scope&(masks==ix)
  if not oracle and support[ix]<8:continue
  diff=c[1:,q].astype(int)-c[:1,q].astype(int)
  b=(diff*weights[q]).sum(1)
  good=(b>1e-15)&((diff.sum(1)>=2)|oracle)
  if good.any():table[ix]=1+int(np.argmax(np.where(good,b,-1.)))
 return table,masks,support
real=np.stack([P["twin"],P["pressure"],V["median_volume"]])
rot=np.stack([P["twin"],P["rotated"],V["rotated_volume"]])
out={}
mut=y.copy();mut[sel]=~mut[sel]
d=real>th
dis=np.any(d[1:]!=d[:1],axis=0)
gap=np.abs(real[1]-real[2]); mid=np.median(gap[train&dis])
weekend=((t//86400-1+3)%7>=5).astype(int)
menu=real
for name,bit in (("simple",None),("spread",(gap>mid).astype(int)),("weekend",weekend)):
 tab,mask,support=fit(menu,y,train,bit)
 np.testing.assert_array_equal(tab,fit(menu,mut,train,bit)[0])
 oth,_,su=fit(menu,y,sel,bit,oracle=True)
 z=mask[sel];yy=y[sel];threshold=th[sel];m=menu[:,sel]
 q=m[tab[z],np.arange(len(z))];o=m[oth[z],np.arange(len(z))]
 delta0=(m[0]>threshold)==yy
 ts=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.asarray([ts==k for k in np.unique(ts)],dtype=np.int64)
 ix=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 dd=lambda z:z[ix].sum(1)
 def score(q):
  c=(q>threshold)==yy;delta=c.astype(int)-delta0.astype(int)
  bb=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
  return dict(ba=float(50*(c[yy].mean()+c[~yy].mean())),brier=float(((q-yy)**2).mean()),repair=int((c&~delta0).sum()),harm=int((~c&delta0).sum()),interval=np.quantile(bb,[.025,.975]).tolist())
 out[name]=dict(table=tab.tolist(),train_support=support.tolist(),test_support=su.tolist(),test_low_support=int((support[z]<8).sum()),scores={"twin":score(m[0]),"selector":score(q),"mean":score(m.mean(0)),"oracle_mask_DESCRIPTIVE":score(o)})
print(json.dumps(dict(gap_threshold=float(mid),train_gap_n=int((train&dis).sum()),by_arm=out),indent=2))
