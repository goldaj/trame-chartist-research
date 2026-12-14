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

root=Path(sys.argv[1]);out={};pins={};R=[]
for f in sorted(root.glob('PAXGUSDT-1h-202[01]-??.zip')):
 rows=load(f,pins)
 out[f.name]=measure(rows);R.extend(rows)
assert len({int(r[0]) for r in R})==len(R)
out['aggregate']=measure(R)
out['pins']=pins
print(json.dumps(out))
