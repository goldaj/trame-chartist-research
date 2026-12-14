import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
from datetime import datetime,timezone
def start(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
out={}
for yr,dirs in [(2020,[sys.argv[1]]),(2021,sys.argv[2:4])]:
 a,e=start(yr),start(yr+1);v=set();files={};short=0
 for d in dirs:
  for f in sorted(Path(d).glob(f'ETHUSDT-1h-{yr}-??.zip')):
   h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in files
   files[n]=h
   with zipfile.ZipFile(f) as z:
    for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
     if row[0]=='open_time':continue
     k,close=int(row[0]),int(row[6])
     assert a*1000<=k<e*1000 and k%3600000==0
     if close-k!=3599999:short+=1;continue
     assert k not in v
     v.add(k)
 assert len(files)==12
 mat=[[all(k*1000 in v for k in range(d+i*3600-25*3600,d+i*3600-3600,3600)) for i in range(24)] for d in range(a+2*86400,e,86400)]
 out[yr]={"files":files,"candidate_dates":len(mat),"bad_hour_count":(e-a)//3600-len(v),"non_nominal_rows":short,"covered_by_origin_hour":[sum(col) for col in zip(*mat)],"always_admissible":sum(all(r) for r in mat),"at_least_one":sum(any(r) for r in mat)}
print(json.dumps(out))
