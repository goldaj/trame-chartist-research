import sys,json
import numpy as np
from pathlib import Path
from hashlib import sha1,sha256
file0,model,loader=sys.argv[1:]
b=Path(file0).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="eb6733787e8164808bbdfa8a0364ad5d81c9d146"
s=b.decode().replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}",1)
s=s.replace('"responses":responses}', '"responses":responses,"capture":capture}')
out0=[]
def capture(*v):out0.append(v)
sys.argv=[file0,model,loader]
exec(compile(s,file0,"exec"),{"__name__":"__main__","capture":capture})
assert len(out0)==1
t,y,th,test,avail,P=out0[0]
b=Path(loader).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t0,h,y0,p,thr,test0,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
assert h==3600
j,v=B["exact"](t,t[:,None]-np.arange(24,0,-1)*h)
ready=(v&valid[j]).all(1)&valid
fit=tr&ready
assert (t[j[ready]]<=t[ready,None]-h).all()
cuts=np.quantile(amp[fit],[.25,.5,.75])
mag24=np.median(amp[j],axis=1)
clim=np.quantile(mag24[fit],[1/3,2/3])
tod=((t-h)//3600%24)//8
for u,v in [(t0,t),(y0,y),(P["cut"],p),(th,thr),(test,test0)]:np.testing.assert_equal(u,v)
j0,v=B["exact"](t,t-7*24*h)
assert (t[j0[v]]<t[v]).all()
state=np.digitize(mag24,clim)
r=(P["recovery"]>th)
ref=(P["cut"]>th)
R=r!=ref
out={}
for yr,expected in [(2020,55.968912293414384),(2021,54.12924641510345)]:
 yr0=(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))&test
 g=r[yr0]==y[yr0];yy=y[yr0]
 assert abs(50*(g[yy].mean()+g[~yy].mean())-expected)<1e-10
 m=yr0&ready&avail&v&ready[j0]
 yy=y[m];G=(ref[m]==yy); D=R[m]
 w=np.where(yy,50./yy.sum(),50./(~yy).sum())
 months=t[m].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 dd=lambda z:(M@z)[I].sum(1)
 tab={}
 for nm,ctx in [("recent",state[m]),("week_lag",state[j0][m])]:
  tab[nm]=[]
  for q in range(3):
   sw=D&(ctx==q)
   A=sw&~G;B0=sw&G
   delta=A.astype(int)-B0.astype(int)
   ci=50*(dd(delta*yy)/dd(yy)+dd(delta*~yy)/dd(~yy))
   tab[nm].append(dict(n=int((ctx==q).sum()),switch=int(sw.sum()),repair=int(A.sum()),harm=int(B0.sum()),
    gain=float(w@delta),oracle=float(w@(A|G)),ci=np.quantile(ci,[.025,.975]).tolist()))
 out[yr]=dict(n=int(m.sum()),cut=float(w@G),table=tab)
print(json.dumps(out,indent=2))
