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
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
def vix():
 from csv import DictReader
 from hashlib import sha256
 F={"VIXCLS":"12c41074c6ddbac7c8ded2b7894947821765933abf9acd035a7ef8cfc25ecd57","VXVCLS":"66dfb34f4d37ac9ae782431e52b108751935e81ccdc2318e57f2bfa7723336e4"}
 def read(k):
  path=Path(v)/"experiments-local/world_vix_curve"/(k+".csv")
  assert sha256(path.read_bytes()).hexdigest()==F[k]
  with path.open() as f:
   return {r["observation_date"]:float(r[k]) for r in DictReader(f) if r[k] not in ("",".")}
 a=read("VIXCLS");b=read("VXVCLS");ks=sorted(a.keys()&b.keys())
 assert all("2012-01-01"<=d<="2021-12-31" for d in ks)
 ts=np.array(ks,dtype="datetime64[D]").astype("int64")
 curve=np.array([a[d]>b[d] for d in ks])
 orig=t//86400-1
 at=np.searchsorted(ts,orig-2,side="right")-1
 q=np.maximum(at,0)
 assert np.all(ts[q[at>=0]]<=orig[at>=0]-2)
 fresh=(at>=5)&(orig-ts[q]<=5)
 base=P["twin"]; exp=P["pressure"]; delta=(exp>th)!=(base>th)
 use=fresh&curve[q];late=fresh&curve[np.maximum(0,q-5)]
 return fresh,use,late
def cot():
 from research.s3r_exotic.cotmargin_h1_272 import source,arms,check_arms
 check_arms()
 dates,releases,net,pins=source(Path(v))
 orig=t-86400
 features,fresh,i=arms(orig,np.ones(len(orig)),dates,releases,net)
 q=np.maximum(i,2)
 assert (releases[0][q[fresh]]<=orig[fresh]).all()
 base=P["twin"]; exp=P["pressure"]; delta=(exp>th)!=(base>th)
 use=fresh&(net[q]>net[q-1]);late=fresh&(net[q-1]>net[q-2])
 return fresh,use,late
def peg():
 from research.s3r_exotic.pegstress_h1_238 import source
 from research.s3r_exotic.perpdistance_h1_230 import exact
 tape=source(Path(v))
 orig=t-86400
 keys=orig[:,None]-np.arange(1,49)*3600
 assert (keys<orig[:,None]).all()
 z=exact(tape,keys)
 fresh=np.isfinite(z).all(1)
 def cross(u):return (u.max(1)>=1.0005)&(u.min(1)<=.9995)
 a=z[:,:24];old=z[:,24:]
 use=fresh&cross(a);late=fresh&cross(old)
 spread=fresh&(np.round(np.ptp(a,axis=1),10)>=.001)
 assert not (use&~spread).any()
 base=P["twin"]; exp=P["pressure"]
 return fresh,use,late
def rates():
 from research.s3r_d1.treasury import source
 pins=["526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561","59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736","879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"]
 rows={}
 h=86400
 for yr,sha in zip((2019,2020,2021),pins):
  meta,val=source(Path(v)/"treasury_sources",yr)
  assert meta["sha256"]==sha
  rows.update(val)
 dates=np.array(sorted(rows));vals=np.array([rows[d] for d in dates])
 orig=t-h
 idx=np.searchsorted(dates+3*h,orig,side="right")-1
 q=np.maximum(idx,2)
 w=vals[q[:,None]-np.arange(3)]
 fresh=(idx>=2)&(orig-dates[q]<=8*h)&(dates[q]<int(np.datetime64("2021-12-06","s").astype("int64")))&np.isfinite(w).all((1,2))
 assert np.all(dates[q[fresh]]+3*h<=orig[fresh])
 level=np.diff(w[:,:,2],axis=1)*-1
 slope=-np.diff(w[:,:,2]-w[:,:,0],axis=1)
 assert np.all(np.diff(dates)>0)
 def rank(j):return (np.round(level[:,j],8)>0)&(np.round(slope[:,j],8)>0)
 use=fresh&rank(0);late=fresh&rank(1)
 spread=fresh&(np.round(level[:,0],8)>0)
 base=P["twin"]; exp=P["pressure"]
 return fresh,use,late
base=P["twin"]; exp=P["pressure"]
D={k:f() for k,f in {"vix":vix,"cot":cot,"peg":peg,"rates":rates}.items()}
fresh=np.logical_and.reduce([d[0] for d in D.values()])
uses={k:fresh&d[1] for k,d in D.items()}
count=np.stack(list(uses.values())).sum(0)
old_count=np.stack([fresh&d[2] for d in D.values()]).sum(0)
use=fresh&(count>=2);late=fresh&(old_count>=2)
assert (count[~fresh]==0).all() and (old_count[~fresh]==0).all()
source="from pathlib import Path\nfrom hashlib import sha1\nimport json,sys,numpy as np\np,b=sys.argv[1:]\nparent=Path(p).read_bytes()\nassert sha1(f\"blob {len(parent)}\\0\".encode()+parent).hexdigest()==\"df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b\"\ns=parent.decode()\ns=s.replace('Fm,av=minute_days(t,Path(\"input\"))','Fm,av=hour_features(B,c,a,t,h)')\nassert 'Fm,av=hour_features(B,c,a,t,h)' in s\ns=s[:s.index(\" pivot=9*side\")]+''' pivot=6*side+2*(Fm[:,0]+1)+Fm[:,1]\n codes={\"same_hour\":pivot,\"precedence\":3*pivot+Fm[:,2]+1,\"mirror\":3*pivot+Fm[:,3]+1}\n pred={\"twin\":p}\n for k,raw in codes.items():\n  pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,\"online\")\n out={}\n for year in (2020,2021):\n  sel=(t>=ep(f\"{year}-01-01\"))&(t<ep(f\"{year+1}-01-01\"))\n  yy=y[sel]; th=thr[sel]; ref=p[sel]>th\n  groups=t[sel].astype(\"datetime64[s]\").astype(\"datetime64[M]\")\n  M=np.array([groups==k for k in np.unique(groups)],int)\n  I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)\n  sc={}\n  for k,q in pred.items():\n   pp=q[sel]; d=pp>th; good=d==yy\n   ci={}\n   for comp in (\"twin\",\"mirror\"):\n    pb=pred[comp][sel]; base=(pb>th)==yy\n    diff=good.astype(int)-base.astype(int); loss=(pb-yy)**2-(pp-yy)**2\n    bs=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))\n    ci[comp]=dict(ba=np.quantile(bs,[.025,.975]).tolist(),brier=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())\n   sc[k]=dict(ba=50.*float(good[yy].mean()+good[~yy].mean()),brier=float(((pp-yy)**2).mean()),repair=int(((d!=ref)&good).sum()),harm=int(((d!=ref)&~good).sum()),ci=ci)\n  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_change=int((sel&avail&(Fm[:,2]!=Fm[:,3])).sum()),scores=sc)\n print(json.dumps({\"train_n\":int(initial.sum()),\"years\":out},indent=2))\nif __name__==\"__main__\":main()\n'''\ndef upper(a):\n z=np.sort(a)[-7]\n return a>z\ndef lead(v,a):\n return int(np.sign(int((v[:-1]&a[1:]).sum())-int((a[:-1]&v[1:]).sum())))\ndef encode(r):\n v=upper(r[:,4]);a=upper(np.log(r[:,1]/r[:,2]))\n return int(np.sign(np.log(r[-1,3]/r[0,0]))),int((v&a).sum()>=2),lead(v,a),lead(np.roll(v,8),a)\ndef hour_features(B,c,a,t,h):\n rows,ok=B[\"gather\"](c,a,t-h)\n assert h==86400 and np.all(t%h==0) and rows.shape[1]==48\n out=np.array([encode(r[-24:]) if good else (0,0,0,0) for r,good in zip(rows,ok)])\n return out,ok\nz=np.zeros(24,bool);w=np.zeros(24,bool);z[[1,8,14]]=True;w[[2,9,15]]=True\nassert lead(z,w)==1 and lead(w,z)==-1 and lead(np.roll(z,8),w)!=1\nassert not upper(np.ones(24)).any()\nsys.argv=[p,b]\nexec(compile(s,\"<pinned_D1_online_parent>\",\"exec\"),{\"__name__\":\"__main__\",\"hour_features\":hour_features})\n"
source=source.replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}",1)
source=source.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
out2=[]
def capture(*row):out2.append(row)
sys.argv=["volume.py",p,b]
exec(compile(source,"<volume_precedence_frozen>","exec"),{"__name__":"__main__","capture":capture})
tt,yy,hh,te,aa,Q=out2[0]
for f,g in ((tt,t),(yy,y),(hh,th),(te,test),(aa,av),(Q["twin"],base)):
 np.testing.assert_array_equal(f,g)
ref=base>th;d1=exp>th;d2=Q["precedence"]>th
r1=np.where(fresh,d1,ref);r2=np.where(fresh,d2,ref)
maj=(ref.astype(float)+r1+r2)>1.5
possible=fresh&((ref!=r1)|(ref!=r2))
from hashlib import sha256
source=Path(v)/"world_rrp_total/nyfed_2019_2021.json"
db=source.read_bytes()
assert sha256(db).hexdigest()=="ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1"
rows=[(z["operationDate"],z["totalAmtAccepted"]/1e9) for z in json.loads(db)["repo"]["operations"] if z["operationType"]=="Reverse Repo" and z["term"]=="Overnight" and z["auctionStatus"]=="Results" and z.get("closeTime")=="13:15" and z.get("details",[{}])[0].get("securityType")=="Treasury"]
rows.sort()
assert len(rows)==len(dict(rows))==751 and all("2019-01-01"<=d<="2021-12-31" for d,_ in rows)
v0=dict(rows)
for day,value in {"2021-06-16":520.942,"2021-06-17":755.800,"2021-06-18":747.121,"2021-06-30":991.939}.items():assert abs(v0[day]-value)<.001
dates=np.array([v[0] for v in rows],dtype="datetime64[D]")
a=np.array([v[1] for v in rows])
orig=(t//86400-1).astype("datetime64[D]")
j=np.searchsorted(dates+1,orig,side="right")-1
q=np.maximum(j,10)
assert (dates[q[j>=10]]+1<=orig[j>=10]).all()
age=(orig-dates[q]).astype(int)
same=(dates[q].astype("datetime64[M]")==dates[q-10].astype("datetime64[M]"))
breaks=(dates[q-10]<np.datetime64("2021-06-17"))&(dates[q]>=np.datetime64("2021-06-17"))
allowed=possible&maj&(j>=10)&(age>=1)&(age<=5)&same&~breaks
def jump(x):
 d=a[x]-a[x-5]
 return (d>20)&(d/np.maximum(a[x-5],1)>.10)
rules={"twin":ref,"majority":maj,"rrp":maj^(allowed&jump(q)),"late":maj^(allowed&jump(q-5)),"availability_only":maj^allowed}
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
records={z["operationDate"]:z for z in json.loads(db)["repo"]["operations"] if z["operationType"]=="Reverse Repo" and z["term"]=="Overnight" and z["auctionStatus"]=="Results" and z.get("closeTime")=="13:15" and z.get("details",[{}])[0].get("securityType")=="Treasury"}
last=np.array([datetime.fromisoformat(records[s]["lastUpdated"]).replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc).timestamp() for s,_ in rows])
cut=t-86400
mask=(last[q]<cut)&(last[q-5]<cut)
late_mask=(last[q-5]<cut)&(last[q-10]<cut)
rules["rrp_audit"]=maj^(allowed&mask&jump(q))
rules["late_audit"]=maj^(allowed&late_mask&jump(q-5))
out={}
for year,expect in ((2020,62.67543189114815),(2021,52.072943579883436)):
 sel=test&av&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 Y=y[sel];ref0=ref[sel];baseGood=ref0==Y
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 out[year]=dict(total=int(sel.sum()),active=int((sel&allowed).sum()),excluded_current=int((sel&allowed&~mask).sum()),excluded_late=int((sel&allowed&~late_mask).sum()),models={})
 for k,z in rules.items():
  g=z[sel]==Y;delta=g.astype(int)-baseGood.astype(int);ch=z[sel]!=maj[sel]
  ba=float(50*(g[Y].mean()+g[~Y].mean()))
  if k=="majority":assert abs(ba-expect)<1e-10
  bs=50*(dd(M@(delta*Y))/dd(M@Y)+dd(M@(delta*~Y))/dd(M@~Y))
  out[year]["models"][k]=dict(ba=ba,ci=np.quantile(bs,[.025,.975]).tolist(),repairs=int((ch&g).sum()),harms=int((ch&~g).sum()),n_events=int(len(np.unique(q[sel][ch]))))
print(json.dumps(out,indent=2))
