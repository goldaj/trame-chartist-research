import sys,json,hashlib,zipfile,io,csv
from collections import Counter
from pathlib import Path
from decimal import Decimal as D
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def load(f,registry):
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hash(f)==h
 registry[n]=h
 with zipfile.ZipFile(f) as z:
  return [r for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))) if r[0]!='open_time']
eps=D('0.00000002')
def sign(x):return int(x>0)-int(x<0)
def measure(rows):
 ct=Counter()
 for r in rows:
  assert int(r[0])<1640995200000 and int(r[6])<1640995200000
  ct['rows']+=1
  if int(r[6])-int(r[0])!=3599999:ct['non_nominal']+=1;continue
  hi,lo,b,q,bb,bq=[D(r[k]) for k in (2,3,5,7,9,10)]
  assert hi>=lo>0
  for label,v,w in [('total',b,q),('buy',bb,bq),('sell',b-bb,q-bq)]:
   if v<0 or w<0:ct[label+'_negative']+=1
   if v==0:ct[label+'_zero']+=1
   err=max(lo*v-w,w-hi*v)
   if err>0:ct[label+'_strict']+=1
   if err>eps:ct[label+'_outside_tol']+=1
  if sign(2*bb-b)!=sign(2*bq-q):ct['dominance_diff_base_quote']+=1
 return dict(ct)
root20,root21,july,octzip,octrest=map(Path,sys.argv[1:])
pins={};out={}
for year,paths in [(2020,sorted(root20.glob('ETHUSDT-1h-2020-??.zip'))),(2021,sorted(root21.glob('ETHUSDT-1h-2021-??.zip'))+sorted(july.glob('ETHUSDT-1h-2021-07.zip')))]:
 assert len(paths)==12
 R=[row for f in paths for row in load(f,pins)]
 assert len({int(r[0]) for r in R})==len(R)
 out[str(year)]=measure(R)
z=load(octzip,pins);assert hash(octrest)=='0f5a96e1d60673f3414dd97648954c4b3dfc3f190a686e69ea2d39cfcf7cec71'
r=json.loads(octrest.read_text());assert len(z)==len(r)==744 and [int(x[0]) for x in z]==[int(x[0]) for x in r]
zsign=lambda t:[sign(2*D(t[9])-D(t[5])),sign(2*D(t[10])-D(t[7]))]
out['oct2019']={'zip':measure(z),'rest':measure(r),'dominance_difference_zip_rest':sum(zsign(x)!=zsign(y) for x,y in zip(z,r))}
out['pins']=pins
print(json.dumps(out))
