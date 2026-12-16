from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,y,z,parent,loader=sys.argv[1:]
def run(file,sha):
 a=Path(file).read_bytes()
 assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==sha
 s=a.decode()
 assert s.count(" out={}")==1
 s=s.replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}")
 s=s.replace('"responses":responses}', '"responses":responses,"capture":capture}')
 got=[]
 def capture(t,y,h,test,avail,p):
  got.append((t,y,h,test,avail,p))
 sys.argv=[file,parent,loader]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
p=run(x,"e9b277378da3837cd9528346afd09453f8e41dd5")
q=run(y,"85444767ad6ed56b616bfae711fc550b47e09a30")
r=run(z,"2b6f2ce3bb816a5cff1f7fec0de1146d015f5bb9")
for e in (q,r):
 for a,b in zip(p[:5],e[:5]):np.testing.assert_array_equal(a,b)
 np.testing.assert_array_equal(p[-1]["cut"],e[-1]["cut"])
t,y,th,test,av,P=p
Q,R=q[-1],r[-1]
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
out={}
keys=("crossing","chiral","phase")
for year in (2020,2021):
 sel=test&av&(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
 yy=y[sel];h=th[sel];base=P["cut"][sel]>h
 real=np.stack([base,P["last_crossing"][sel]>h,Q["oriented"][sel]>h,R["joint"][sel]>h])
 wit=np.stack([base,P["rotated_order"][sel]>h,Q["mirror_local"][sel]>h,R["phase_witness"][sel]>h])
 def metric(d):
  d=np.asarray(list({i.tobytes():i for i in d}.values()))
  assert len(d)==4
  votes=d.sum(0); vot=np.where(votes*2==len(d),base,votes*2>len(d))
  return len(d),vot==yy,(d==yy).any(0)
 count,vr,ar=metric(real); _,vw,aw=metric(wit)
 g=base==yy;delta=ar.astype(int)-aw.astype(int);failed=(real[1:]==yy)&~g
 M=np.array([t[sel].astype("datetime64[s]").astype("datetime64[M]")==i for i in np.unique(t[sel].astype("datetime64[s]").astype("datetime64[M]"))],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 boots=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
 ba=lambda a:float(50*(a[yy].mean()+a[~yy].mean()))
 out[year]=dict(n=int(len(yy)),distinct=count,cut=ba(g),real_vote=ba(vr),witness_vote=ba(vw),real_oracle=ba(ar),witness_oracle=ba(aw),exclusive={k:int((f&(failed.sum(0)==1)).sum()) for k,f in zip(keys,failed)},shared=[int((failed.sum(0)==i).sum()) for i in (2,3)],oracle_ci=np.quantile(boots,[.025,.975]).tolist(),total_repair=int((ar&~g).sum()))
print(json.dumps(out,indent=2))
