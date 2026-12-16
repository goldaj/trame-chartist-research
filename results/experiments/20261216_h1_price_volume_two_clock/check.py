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

price=np.r_[0,np.diff(np.log(a[:,3]))];volume=a[:,4]
seg=np.cumsum(np.r_[False,np.diff(c)!=H])
jp=np.arange(25,len(c))
oldp=np.median(np.lib.stride_tricks.sliding_window_view(abs(price),24)[1:-1],axis=1)
oldv=np.median(np.lib.stride_tricks.sliding_window_view(volume,24)[1:-1],axis=1)
assert len(jp)==len(oldp)==len(oldv)
enough=(seg[jp]==seg[jp-25])&(oldp>0)&(oldv>0)&np.isfinite(oldv)
pr=abs(price[jp])/np.maximum(oldp,1e-100);vr=volume[jp]/np.maximum(oldv,1e-100)
train_c=enough&(c[jp]>=ep("2017-01-01"))&(c[jp]<start)
assert int(train_c.sum())<=8760
p_thr,v_thr=(float(np.quantile(score[train_c],2/3)) for score in (pr,vr))
pe=jp[enough&(pr>p_thr)];ve=jp[enough&(vr>v_thr)]
ip=np.searchsorted(c[pe],origin,side="left")-1
iv=np.searchsorted(c[ve],origin,side="left")-1
ivlag=np.searchsorted(c[ve],origin-7*24*H,side="left")-1
pp=pe[np.maximum(ip,0)];vv=ve[np.maximum(iv,0)];vl=ve[np.maximum(ivlag,0)]
pre,has=B["exact"](c,origin-H);past,past_has=B["exact"](c,origin-7*24*H-H)
ready &= has&past_has&(ip>=0)&(iv>=0)&(ivlag>=0)&(seg[pp]==seg[pre])&(seg[vv]==seg[pre])&(seg[vl]==seg[past])
assert (c[pp][ready]<origin[ready]).all() and (c[vv][ready]<origin[ready]).all() and (c[vl][ready]+7*24*H<origin[ready]).all()
sg=(np.sign(price[pp])+1).astype(int)
def st(voltime,order=True):
 d=np.sign(c[pp]-voltime).astype(int)+1
 age=(origin-np.maximum(c[pp],voltime))>2*H
 core=2*sg+age.astype(int)
 return 3*core+(d if order else 0)
state={"order":st(c[vv]),"ablate":st(c[vv],False),"lagged":st(c[vl]+7*24*H)}
summary=dict(price_impulses=len(pe),volume_impulses=len(ve),price_cut=p_thr,volume_cut=v_thr,train_eligible=int(train_c.sum()),same_time=int((ready&(c[pp]==c[vv])).sum()))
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
