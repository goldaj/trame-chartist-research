from csv import DictReader
from datetime import date
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import json,sys

SERIES=('NFCI','ANFCI','NFCICREDIT')
VINTAGES=('2020-07-01','2020-07-08')
LO,HI=date(2020,5,1),date(2020,6,26)

def table(p,series,vintage):
    with p.open(encoding='utf-8-sig',newline='') as f:
        csv=DictReader(f)
        expect=series+'_'+vintage.replace('-','')
        assert len(csv.fieldnames)==2 and csv.fieldnames[1]==expect, 'Vintage not attested by returned column'
        out={}
        for row in csv:
            d=date.fromisoformat(row[csv.fieldnames[0]])
            assert LO<=d<=HI and d.weekday()==4 and d not in out
            out[d]=Decimal(row[expect])
            assert out[d].is_finite()
    assert len(out)==9
    return out

def compare(a,b):
    assert a.keys()==b.keys()
    dates=sorted(a)
    shifts=[b[t]-a[t] for t in dates]
    da=[a[t1]-a[t0] for t0,t1 in zip(dates,dates[1:])]
    db=[b[t1]-b[t0] for t0,t1 in zip(dates,dates[1:])]
    sign=lambda x:int(x>0)-int(x<0)
    return dict(observations=len(dates),changed=sum(d!=0 for d in shifts),
        mean_absolute_revision=float(sum(map(abs,shifts))/len(shifts)),
        weekly_sign_reclassification=sum(sign(x)!=sign(y) for x,y in zip(da,db)),
        strict_opposite=sum(x*y<0 for x,y in zip(da,db)))

def test():
    u=dict(zip(range(3),map(Decimal,['1','2','3'])))
    v=dict(zip(range(3),map(Decimal,['3','2','2'])))
    assert compare(u,v)=={'observations':3,'changed':2,'mean_absolute_revision':1.0,
                            'weekly_sign_reclassification':2,'strict_opposite':1}

def main():
    test()
    if len(sys.argv)==2 and sys.argv[1]=='--self-test': print('Self-test OK');return
    p=Path(sys.argv[1])
    out={}
    for s in SERIES:
        f=[p/f'{s}-{v}.csv' for v in VINTAGES]
        a,b=[table(path,s,v) for path,v in zip(f,VINTAGES)]
        out[s]=dict(summary=compare(a,b),sha256=[sha256(z.read_bytes()).hexdigest() for z in f])
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
