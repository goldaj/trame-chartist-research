import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
R={};pins={}
for f in sorted(Path(sys.argv[1]).glob('USDCUSDT-1h-2021-??.zip')):
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h
 pins[n]=h
 with zipfile.ZipFile(f) as z:
  for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
   if row[0]=='open_time':continue
   k,cl=int(row[0]),int(row[6]); assert 1609459200000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
   if cl-k!=3599999:continue
   hi,lo,c,b,q,bb,bq=[D(row[k]) for k in (2,3,4,5,7,9,10)]
   if b<=0 or q<=0:continue
   assert 0<=bb<=b and 0<=bq<=q and k//1000 not in R
   R[k//1000]=(hi,lo,c,2*bb/b-1,2*bq/q-1)
assert len(pins)==12
sg=lambda a:int(a>0)-int(a<0)
out={'pins':pins,'hours':len(R),'buy_sign_diff_base_quote':sum(sg(x[-1])!=sg(x[-2]) for x in R.values()),'bands':{}}
for points in (1,5):
 a=D(points)/10000; t=D('.4');dates={}
 metric=Counter()
 for k,(hi,lo,c,b,q) in sorted(R.items()):
  near=abs(c-1)<=a
  contained=max(abs(hi-1),abs(lo-1))<=a
  flow=abs(b)>=t;dir=sg(b) if flow else 0
  if near:
   metric['near_close']+=1;metric['near_and_strong']+=int(flow)
   metric['inside_all_hour']+=int(contained)
   metric['inside_and_strong']+=int(contained and flow)
   metric['left_band_and_strong']+=int(not contained and flow)
  if flow:metric['strong']+=1
  if near and flow and all(k-j*3600 in R and abs(R[k-j*3600][2]-1)<=a and abs(R[k-j*3600][3])>=t and sg(R[k-j*3600][3])==dir for j in (1,2)):
   metric['strong_same_sign_three_consecutive']+=1
  dr=dates.setdefault(k//86400,[])
  dr.append((near,flow))
 for rows in dates.values():
  if len(rows)!=24:continue
  metric['days_complete']+=1
  metric['days_all_near']+=int(all(x for x,_ in rows))
  metric['days_all_near_some_strong']+=int(all(x for x,_ in rows) and any(f for _,f in rows))
  metric['days_all_near_six_strong']+=int(all(x for x,_ in rows) and sum(f for _,f in rows)>=6)
 out['bands'][str(points)]=dict(metric)
print(json.dumps(out))
