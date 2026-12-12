from datetime import date
from pathlib import Path
from hashlib import sha256
import json,sys
from calendar_input import session,HOL,D
def go(p):
 b=p.read_bytes()
 assert sha256(b).hexdigest()=='8ef5f77a6bcf145b83ffc3600beffc1f96ee7d3be17ce16d892a7bcb78926c60'
 d={}
 for r in json.loads(b)['refRates']:
    x=date.fromisoformat(r['effectiveDate'])
    v=[r[k] for k in ('percentRate','percentPercentile99','percentPercentile25','percentPercentile75')]
    if 'NA' in v:d[x]=None;continue
    a,b,c,e=map(lambda z:round(100*z),v)
    d[x]=(e-c,b-a)
 for h in (0,.25,.5,1):
    ct=[[0]*3 for _ in range(4)]
    dates=sorted(d)
    for x,y in zip(dates,dates[1:]):
        if d[x] is None or d[y] is None:continue
        origin=session(y,HOL)+D
        select=date(2019,7,1)<=origin+D<date(2020,1,1)
        for k,(a,b) in enumerate(zip(d[x],d[y])):
            al=max(0,a-2*h);au=a+2*h;bl=max(0,b-2*h);bu=b+2*h
            sg=1 if bl>au else -1 if bu<al else 0
            assert not sg or sg==(int(b>a)-int(b<a))
            for z in [k]+([k+2] if select else []):
                ct[z][0]+=(b!=a);ct[z][1]+=bool(sg);ct[z][2]+=1
    print(h,ct)
if __name__=='__main__':go(Path(sys.argv[1]))
