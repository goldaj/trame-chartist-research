import csv,io,zipfile,sys,json,hashlib
from pathlib import Path
from collections import defaultdict
from decimal import Decimal
import numpy as np
root=Path(sys.argv[1]);files=sorted(root.glob('USDCUSDT-1h-202[01]-??.zip'))
assert len(files)==24
agg=defaultdict(list);pins={};key=set()
for f in files:
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h
 pins[n]=h
 year=int(n[12:16]);month=int(n[17:19])
 assert year in [2020,2021] and 1<=month<=12
 with zipfile.ZipFile(f) as z:
  for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
   if row[0]=='open_time':continue
   t,cl=int(row[0]),int(row[6]);assert 1577836800000<=t<1640995200000 and cl<1640995200000 and t%3600000==0
   if cl-t!=3599999:continue
   assert t not in key;key.add(t)
   op,hi,lo,en=map(Decimal,row[1:5]);ntr=int(row[8]);assert 0<lo<=min(op,en)<=max(op,en)<=hi and ntr>=0
   q=(op==en,lo==hi,float(10000*(hi-lo)/op),ntr)
   agg[str(year)].append(q);agg[str(year)+'S'+str(1+(month>6))].append(q)
out={}
for p,z in agg.items():
 a=np.array(z);is0=a[:,0]==1;flat=a[:,1]==1;move=is0&~flat
 def q(indices,k):return np.quantile(a[indices,k],[.25,.5,.75]).tolist() if sum(indices)>0 else None
 out[p]=dict(n=len(a),neutral=int(is0.sum()),neutral_nonflat=int(move.sum()),flat=int(flat.sum()),
       neutral_range_bps=q(move,2),neutral_ntr=q(is0,3),nonneutral_ntr=q(~is0,3),flat_ntr=q(flat,3))
print(json.dumps(dict(metrics=out,pins=pins)))
