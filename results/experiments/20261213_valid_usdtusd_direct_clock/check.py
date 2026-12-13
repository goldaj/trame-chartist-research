from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import json,sys,math
D=86400000
def t(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp()*1000)
def main(file):
    b=Path(file).read_bytes();r=json.loads(b);start,end=t('2020-03-13'),t('2020-03-18')
    assert isinstance(r,list) and all(isinstance(z,list) and len(z)==6 for z in r)
    times=[z[0] for z in r]
    assert times==sorted(set(times)) and all(isinstance(x,int) and start<=x<end and x%D==0 for x in times)
    assert all(0<min(o,c,lo,h,v) and lo<=min(o,c)<=max(o,c)<=h and all(map(math.isfinite,(o,c,h,lo,v))) for _,o,c,h,lo,v in r)
    d=[(b[2]>a[2])-(b[2]<a[2]) for a,b in zip(r,r[1:]) if b[0]-a[0]==D]
    print(json.dumps({"pair":"tUSTUSD","expected":5,"accepted":len(r),"missing":5-len(r),"consecutive":len(d),"increases":d.count(1),"decreases":d.count(-1),"unchanged":d.count(0),"sha256":sha256(b).hexdigest(),"receipt_time_verified":False},indent=2))
if __name__=="__main__":main(sys.argv[1])