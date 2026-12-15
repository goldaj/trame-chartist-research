from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
import openpyxl
NY=ZoneInfo("America/New_York")
def local(x):return datetime.fromtimestamp(int(x),timezone.utc).astimezone(NY)
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
assert local(utc("2020-01-15T15:00:00")).hour==10
assert local(utc("2020-07-15T14:00:00")).hour==10
def load(p,sha):
    p=Path(p); assert sha256(p.read_bytes()).hexdigest()==sha
    with np.load(p) as x:return dict(x)
a=load(sys.argv[1],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=load(sys.argv[2],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
t=a['t'];origin=t-3600
assert len(t)==43800 and (t%3600==0).all() and (np.diff(t)>0).all() and max(t)<utc("2022-01-01")
p=Path(sys.argv[3])
assert sha256(p.read_bytes()).hexdigest()=="5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1"
book=openpyxl.load_workbook(p,read_only=True,data_only=True)
sheet=book['US GLD Historical Archive']
assert next(sheet.values)[:2]==('Date','Closing Price')
n=0
for (s,) in sheet.iter_rows(min_row=2,max_col=1,values_only=True):
    d=datetime.strptime(s,'%d-%b-%Y').date()
    if d.year>=2022:break
    n+=1
days=set()
for s,v in sheet.iter_rows(min_row=2,max_row=n+1,max_col=2,values_only=True):
    d=datetime.strptime(s,'%d-%b-%Y').date()
    assert d.year<=2021
    if 2020<=d.year and v!='US Holiday':
        assert d.weekday()<5
        days.add(d)
book.close()
li=[local(x) for x in origin]
slots={d:set() for d in days}
for stamp,v in zip(origin,li):
    if v.date() in slots and datetime.fromtimestamp(int(stamp),timezone.utc).year==v.year:
        slots[v.date()].add(v.hour)
required=set(range(2,8))|set(range(10,16))|set(range(18,24))
complete={d for d,s in slots.items() if required<=s}
known=np.array([v.date() in complete for v in li])
h=np.array([v.hour for v in li])
masks={"session":known&(h>=10)&(h<16),"early":known&(h>=2)&(h<8),"late":known&(h>=18),"all":np.ones(len(t),bool)}
assert sum(masks['session'])==sum(masks['early'])==sum(masks['late'])
V=np.stack([b[k]>a['prior'] for k in ('min15','min5','only_h1')])
U=a['cut']>a['prior'];Y=a['y'];dx=(V!=U).any(0)
out={'paired_days':len(complete),'excluded_edge_dates':len(days-complete)}
for yr in (2020,2021):
    m=(origin>=utc(f"{yr}-01-01"))&(origin<utc(f"{yr+1}-01-01"))
    y=Y[m];hit=U[m]==y;w=np.where(y,.5/sum(y),.5/sum(~y))
    score=float(w@hit);gap=.6-score
    rec={}
    for k,j in masks.items():
        valid=j[m]
        f=dx[m]&valid
        R=f&~hit; A=f&hit
        wr=float(w@R); wh=float(w@A)
        # With capture p and harmful activation fraction q, needed p=(gap+q*wh)/wr.
        assert wr>0
        rec[k]=dict(hours=int(sum(valid)),disagree=int(sum(f)),repairs=int(sum(R)),would_harm=int(sum(A)),
                    available_repair_mass=wr,available_harm_mass=wh,
                    oracle=score+wr, free_inversion_oracle=score+float(w@(valid&~hit)),
                    repair_frac_to_60=[gap/wr,(gap+.1*wh)/wr])
    out[yr]=dict(n=int(len(y)),cut=score,windows=rec)
print(json.dumps(out,indent=2))
