import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
from decimal import Decimal
from datetime import datetime,timezone
def load(f,month):
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h
 a=int(datetime(2021,month,1,tzinfo=timezone.utc).timestamp())
 b=int(datetime(2021,month+1,1,tzinfo=timezone.utc).timestamp())
 good={};bad=0;total=0
 with zipfile.ZipFile(f) as q:
    assert q.namelist()==[f.name.replace('.zip','.csv')] and q.infolist()[0].file_size<1000000
    for r in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
        if r[0]=='open_time':continue
        total+=1
        u=int(r[0]);e=int(r[6]);op,hi,lo,cl=map(Decimal,r[1:5]);v=Decimal(r[7]);ag=Decimal(r[10])
        if not (a*1000<=u<b*1000 and u%3600000==0 and e-u==3599999 and 0<lo<=min(op,cl)<=max(op,cl)<=hi and v>=0 and 0<=ag<=v):
             bad+=1;continue
        assert u not in good
        good[u//1000]=None
 return good,dict(sha=h,n=len(good),bad=bad,total=total,expected=(b-a)//3600,missing=(b-a)//3600-len(good)),a,b
root=Path(sys.argv[1]);jul=Path(sys.argv[2])
def p(m):return root/f'ETHUSDT-1h-2021-{m:02d}.zip'
J,j,a,b=load(jul,7);B,bm,_,_=load(p(6),6);E,em,_,_=load(p(8),8)
X={**B,**J,**E}
def support(o,z):return all(i in z for i in range(o-25*3600,o-3600,3600))
print(json.dumps(dict(june=bm,july=j,august=em,join=[max(B)+3600==min(J),max(J)+3600==min(E)],
                     july_d1=sum(support(o,X) for o in range(a,b,86400)),
                     new_basis_days=sum(support(o,X) and not support(o,B|E) for o in range(a,b+2*86400,86400)))))
