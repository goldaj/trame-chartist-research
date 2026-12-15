from datetime import datetime, timezone
from pathlib import Path
import numpy as np,sys,json,hashlib
a=[]
for yr,s in zip((2019,2020,2021),sys.argv[2:]):
 b=Path(s).read_bytes()
 blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 assert blob in ["b2cd89caf5efced2b421ae16e15b6faeb8c89647","c31bf656e678c61d1db451fc60a3d5387135dd0b","9667ec491245ae62ddb2ee2870cc3a005bd76416"]
 v=json.loads(b)['releases'];assert len(v)==12
 for row in v:
  p=datetime.fromisoformat(row['release']+'T'+row['scheduled_utc']).replace(tzinfo=timezone.utc)
  assert p.year==yr and p.hour in (12,13) and p.minute==30
  a.append((int(p.timestamp())//86400+1)*86400)
a=np.array(a);assert len(a)==36 and np.all(np.diff(a)>0)
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(p);t=j['t'];o=t-86400
assert len(o)==1826 and max(t)<1640995200 and np.all(np.diff(o)>0) and np.all(o%86400==0)
Y=j['y'].astype(bool);errors=(j['additive']>j['prior'])!=Y
wt=np.where(Y,50/sum(Y),50/sum(~Y));base=float(wt[~errors].sum())
res={'base':base,'editions':len(a),'origins':len(t),'results':{}}
for k in (1,3,7):
 for delay in (0,7):
  active=np.isin(o,np.concatenate([a+(delay+i)*86400 for i in range(k)]))
  A=float(wt[active&errors].sum())
  res['results'][str(k)+'+'+str(delay)]=dict(n=int(sum(active)),errors=int(sum(active&errors)),oracle=base+A,half=base+A/2)
print(json.dumps(res,indent=2))
