from pathlib import Path
import sys
from hashlib import sha256
from datetime import date
from decimal import Decimal
from collections import Counter
import xml.etree.ElementTree as ET

ROOT=Path('rate-treasury-pre2022')
Y=(2015,2016,2017,2021)
BREAK=date(2021,12,6)
def series(path,y,key):
    b=path.read_bytes()
    print(path,sha256(b).hexdigest())
    z={}
    for node in ET.fromstring(b).findall('.//{*}properties'):
        t=date.fromisoformat(node.find('{*}NEW_DATE').text[:10])
        assert t.year==y
        v=node.find('{*}'+key)
        if v is None or v.text is None:continue
        d=Decimal(v.text)*100; assert d.is_finite() and d==int(d) and t not in z
        z[t]=int(d)
    return z
def sign(x):return (x>0)-(x<0)
def main():
    total=Counter()
    years=tuple(map(int,sys.argv[1:])) or Y
    assert set(years)<=set(Y) and len(years)==len(set(years))
    for y in years:
        n=series(ROOT/'nominal'/f'{y}.xml',y,'BC_10YEAR')
        r=series(ROOT/f'{y}.xml',y,'TC_10YEAR')
        dates=sorted(n.keys()&r.keys())
        print(y,'editions',len(n),len(r),len(dates),'mismatches',len(n.keys()^r.keys()))
        dif=Counter()
        for a,b in zip(dates,dates[1:]):
            if a<BREAK<=b:continue
            if any(a<z<b for z in n.keys()^r.keys()):continue
            dn=n[b]-n[a];dr=r[b]-r[a];dc=dn-dr
            dif['transitions']+=1
            dif['N_C_diff']+=sign(dn)!=sign(dc)
            dif['R_C_diff']+=sign(dr)!=sign(dc)
            dif['R_C_opp']+=sign(dr)*sign(dc)==-1
            dif['N_flat_R_C_opp']+=dn==0 and sign(dr)*sign(dc)==-1
        print(y,dict(dif));total.update(dif)
    print('total',dict(total))
if __name__=='__main__':main()
