import sys,json,hashlib,zipfile,io,csv,math,statistics
from pathlib import Path
from collections import defaultdict
A=1638316800000;E=1640995200000;H=3600000
def read(n,name):
 f=Path(sys.argv[n]);h,s=Path(str(f)+'.CHECKSUM').read_text().split();assert s==f.name==name+'-1h-2021-12.zip' and hashlib.sha256(f.read_bytes()).hexdigest()==h
 a={}
 with zipfile.ZipFile(f) as z:
  for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
   if row[0]=='open_time':continue
   k,cl=int(row[0]),int(row[6]);assert A<=k<E and cl<E and k%H==0 and k not in a
   if cl-k==H-1:a[k]=(float(row[1]),float(row[4]))
 return a,h
d,p=read(1,'ETHBTC');e,q=read(2,'ETHUSDT');b,r=read(3,'BTCUSDT')
T=sorted(d.keys()&e.keys()&b.keys())
def sg(x):return int(x>1e-12)-int(x< -1e-12)
def test(pairs):
 ct=defaultdict(lambda:[0,0,0])
 for x,y in pairs:
  k='zero' if sg(x)==0 else '0_to_5' if abs(x)<5 else '5_to_20' if abs(x)<20 else '20_plus'
  a=ct[k];a[0]+=1;a[1]+=int(sg(x)!=sg(y));a[2]+=int(sg(x)*sg(y)<0)
 return dict(ct)
L=lambda a,b:1e4*math.log(a/b)
o=[(L(d[k][1],d[k][0]),L(e[k][1]/b[k][1],e[k][0]/b[k][0])) for k in T]
c=[(L(d[k][1],d[k-H][1]),L(e[k][1]/b[k][1],e[k-H][1]/b[k-H][1])) for k in T if k-H in d and k-H in e and k-H in b]
basis=[abs(L(d[k][1],e[k][1]/b[k][1])) for k in T]
print(json.dumps(dict(pins=[p,q,r],valid=[len(d),len(e),len(b)],n=len(T),close_pairs=len(c),open_to_close=test(o),close_to_close=test(c),med_abs_close_basis_bps=statistics.median(basis),p95_abs_close_basis_bps=statistics.quantiles(basis,n=100,method='inclusive')[94])))
