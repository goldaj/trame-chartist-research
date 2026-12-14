from itertools import accumulate
import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def load(ref,sha,key):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert np.all(np.diff(t)>0) and t[-1]<B(2022)
    return t,y.astype(bool),prior,p
from decimal import Decimal
from xml.etree import ElementTree as ET
from datetime import timedelta
DS="{http://schemas.microsoft.com/ado/2007/08/dataservices}"
MP="{http://schemas.microsoft.com/ado/2007/08/dataservices/metadata}"
PINS={
    (2020,True):"116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268",
    (2021,True):"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004",
    (2020,False):"59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736",
    (2021,False):"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"}
def load_rates(folder,real):
    out={}
    for year in (2020,2021):
        p=Path(folder)/(f"{year}.xml" if real else f"yield-{year}.xml")
        d=p.read_bytes()
        assert hashlib.sha256(d).hexdigest()==PINS[year,real]
        for e in ET.fromstring(d).iter(MP+"properties"):
            dt=datetime.fromisoformat(e.findtext(DS+"NEW_DATE")).replace(tzinfo=timezone.utc)
            assert dt.year==year and dt not in out
            fields=[e.findtext(DS+prefix+str(k)+"YEAR") for k in (5,10) for prefix in [("TC_" if real else "BC_")]]
            if all(fields): 
                ll=[100*Decimal(f) for f in fields]
                assert all(x==int(x) for x in ll)
                out[dt]=tuple(map(int,ll))
    return out
def echo(w):
    p=None;c=0
    for i,(a,b) in enumerate(w,1):
        q=(a,b)
        if p:
            k,j,s=p
            if -s in q:p=None;c+=1
            elif q[1-j]==s:return i,j,s,i-k,c
            elif i-k==2:p=None
        elif (a==0)!=(b==0):
            j=0 if a else 1;p=i,j,q[j]
    return 0,-1,0,0,c
from collections import Counter
def sign(x):return int(x>=2)-int(x<=-2)
def main(dr):
    E=load_rates(dr,True);D=sorted(E)
    P=[]
    for a,b in zip(D,D[1:]):
        x=tuple(sign(v-u) for u,v in zip(E[a],E[b])) if (b-a).days<=4 else None
        P.append((b,x))
    ratio=Counter();seen=set();stream=set();stages=[];age=[];years=Counter()
    for i,(date,x) in enumerate(P):
        if x is None:stages=[];continue
        stages.append(x)
        d,j,s,lag,k=echo(stages)
        if d:
            stream.add(date)
            stages=[]
        if i<4:continue
        pack=P[i-4:i+1]
        if any(z is None for d,z in pack):continue
        ratio["windows"]+=1
        w=[z for d,z in pack]
        ratio["simultaneous_any"]+=any(x==y!=0 for x,y in w)
        ratio["one_field_any"]+=any((x==0)!=(y==0) for x,y in w)
        d,j,s,lag,k=echo(w)
        if d:
            event=pack[d-1][0];seen.add(event)
            assert event<=date
            ratio["scan_echo_windows"]+=1
            ratio["scan_late_since_close"]+=event<date
            age.append((date-event).days)
    for d in seen:years[str(d.year)+":scan"]+=1
    for d in stream:years[str(d.year)+":continuous"]+=1
    print(json.dumps(dict(metrics=ratio,unique_scan=len(seen),continuous=len(stream),intersection=len(stream&seen),
        scan_delay_days=Counter(age),years=years),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
