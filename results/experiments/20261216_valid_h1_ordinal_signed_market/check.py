from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
H=3600
ep=lambda s:int(np.datetime64(s,"s").astype("int64"))
start,cut,end=map(ep,("2018-01-01","2020-01-01","2022-01-01"))
c,a=B["read"]("H1",Path("input"),H); before=c<end;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
origin=t-h;assert h==H and np.all(t<end)
q=origin[:,None]-np.arange(49,0,-1)[None,:]*H
ix,present=B["exact"](c,q)
assert np.all(q<origin[:,None])
d=np.abs(np.diff(np.log(np.maximum(a[ix,3],1e-100)),axis=1))
last=d[:,24:];med=np.median(last,axis=1);old=np.median(d[:,:24],axis=1)
ready=ok&valid&present.all(1)&(med>0)&(old>0)
fit=ready&(t<start)
sc=amp/np.maximum(med,1e-100)
E=np.quantile(sc[fit],[.25,.5,.75])
Y=np.digitize(sc,E)
X=np.digitize(med/np.maximum(old,1e-100),[.8,1.25])

seg=np.cumsum(np.r_[False,np.diff(c)!=H])
def grammar(v,n,mode):
 ids=[];signs=[];lengths=[];previous=0
 for j in range(3,n):
  if seg[j]!=seg[j-1]: previous=j
  if seg[j]!=seg[j-3]:continue
  old=v[j-3:j];now=v[j];pm=v[j-1]
  if mode=="rank":bound=now<min(old) or now>max(old)
  elif mode=="magnitude":bound=abs(now-pm)>(abs(pm-old[1])+abs(old[1]-old[0]))/2+1e-14
  else:bound=c[j]%(3*H)==0
  if bound:
   ids.append(j);signs.append(int(np.sign(now-pm))+1);lengths.append(j-previous)
   previous=j
 return tuple(np.asarray(z,dtype=int) for z in (ids,signs,lengths))
const=np.log(a[:,3])
state={};summary={}
pos,has=B["exact"](c,origin-H)
for mode in ("rank","magnitude","clock"):
 only,sign,length=grammar(const,len(c),mode)
 if mode=="rank":
  for u,v in zip(grammar(np.arcsinh(const),len(c),mode),(only,sign,length)):np.testing.assert_equal(u,v)
 where=int(np.searchsorted(c,ep("2020-01-01")))
 for u,v in zip(grammar(const,where,mode),(only,sign,length)):np.testing.assert_equal(u,v[:len(u)])
 j=np.searchsorted(c[only],origin,side="left")-1
 last=only[np.maximum(j,0)];age=(origin-c[last])//H
 ready &= (j>=0)&has&(seg[pos]==seg[last])&(age>=1)
 i=np.maximum(j,0)
 state[mode]=6*sign[i]+2*np.minimum(np.maximum(age-1,0),2)+ (length[i]>2).astype(int)
 summary[mode]={"n_event":len(only),"median_duration":float(np.median(length))}
fit &= ready
side=(p>thr).astype(np.int64)
states={k:2*z+side for k,z in state.items()}
R=y.astype(float)-p
def walk(ix,state,R,online):
 C=np.full(48,50.);S=np.zeros(48)
 np.add.at(C,state[fit],1)
 np.add.at(S,state[fit],R[fit])
 P=[];prev=-1
 for j in ix:
  assert prev<=origin[j]
  k=state[j]
  P.append(np.clip(p[j]+.5*S[k]/C[k],0,1))
  if online: C[k]+=1;S[k]+=R[j]
  prev=t[j]
 return np.array(P)
out={}
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi)); assert len(ix)>17000
 u=y[ix];cut_ok=(p[ix]>thr[ix])==u
 g=np.unique((origin[ix]-lo)//(7*24*H),return_inverse=True)[1]
 rng=np.random.default_rng(20261216+mi)
 samples=rng.integers(g.max()+1,size=(4000,g.max()+1))
 f=lambda x: np.bincount(g,weights=x)[samples].sum(1)
 nu,nd=f(u),f(~u)
 alt=R.copy();j=len(ix)//2;alt[ix[j:]]=-alt[ix[j:]]
 probs={"CUT":p[ix]}
 for k,z0 in states.items():
  for on in (False,True):
   P=walk(ix,z0,R,on)
   np.testing.assert_equal(P[:j+1],walk(ix,z0,alt,on)[:j+1])
   probs[k+("_online" if on else "_frozen")]=P
 report={}
 for k,P in probs.items():
  pred=P>thr[ix]; hit=pred==u; d0=hit.astype(int)-cut_ok
  ci=50*(f(d0*u)/nu+f(d0*~u)/nd)
  report[k]=dict(ba=float(50*(hit[u].mean()+hit[~u].mean())),Brier=float(((P-u)**2).mean()),repairs=int((d0>0).sum()),harms=int((d0<0).sum()),ci=np.quantile(ci,[.025,.975]).tolist(),pred_up=int(pred.sum()))
 out[str(mi+1)]=dict(n=len(ix),blocks=int(g.max()+1),results=report)
print(json.dumps(dict(train=int(fit.sum()),parsed=summary,test=out),indent=2,allow_nan=False))
