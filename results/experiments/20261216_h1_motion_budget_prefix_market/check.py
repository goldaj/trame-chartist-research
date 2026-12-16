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
move=np.r_[0,np.diff(np.log(a[:,3]))]
M=np.r_[np.zeros(23),np.median(np.lib.stride_tricks.sliding_window_view(abs(move),24),axis=1)]
seg=np.cumsum(np.r_[False,np.diff(c)!=H])
def parse(end,mode):
 ids=[];states=[];dur=[];sg=[];B0=0.;laststart=0;S=0.;Q=0.;factor=4.
 for j in range(24,end):
  if seg[j]!=seg[j-1]:B0=0.;S=Q=0.;factor=4.
  if B0<=0:
   if seg[j]!=seg[j-24] or M[j]<=0 or (mode=="clock" and c[j]%(4*H)!=0):continue
   B0=factor*M[j];laststart=j;S=Q=0.;continue
  S+=abs(move[j]);Q+=move[j];dur0=j-laststart
  if (mode=="clock" and dur0==4) or (mode!="clock" and S>=B0):
   bin0=int(dur0>2)+int(dur0>4)+int(dur0>8)
   over=int(S>1.25*B0)
   ids.append(j);states.append(2*bin0+over);dur.append(dur0);sg.append(int(np.sign(Q))+1)
   factor=3. if abs(Q)<=.5*S else 5.
   if mode!="adaptive":factor=4.
   B0=factor*M[j];S=Q=0.;laststart=j
 return tuple(np.asarray(z,dtype=int) for z in (ids,states,sg,dur))
state={}
summary={}
pos,has=B["exact"](c,origin-H)
for mode in ("adaptive","fixed","clock"):
 only,raw,s,du=parse(len(c),mode)
 prefix_end=int(np.searchsorted(c,ep("2020-01-01")))
 prior=parse(prefix_end,mode)
 for x,y0 in zip((only,raw,s,du),prior):np.testing.assert_equal(x[:len(y0)],y0)
 previous=np.searchsorted(c[only],origin,side="left")-1
 last=only[np.maximum(previous,0)]
 hot=(previous>=0)&has&(seg[last]==seg[pos])
 ready &=hot
 state[mode]=8*s[np.maximum(previous,0)]+raw[np.maximum(previous,0)]
 if mode=="adaptive":state["unsigned"]=raw[np.maximum(previous,0)]
 summary[mode]=dict(closed=len(du),duration_median=float(np.median(du)),duration_p90=float(np.quantile(du,.9)))
fit &= ready
side=(p>thr).astype(np.int64)
states={k:2*z+side for k,z in {"ratio":X,**state}.items()}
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
