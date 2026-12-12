import csv
from pathlib import Path
from hashlib import sha256
from datetime import datetime
from decimal import Decimal
import xml.etree.ElementTree as ET
ROOT=Path('rate-treasury-pre2022')
Y=(2015,2016,2017,2021)
CSV={'2010-2019':(160256,'a9278f347b48b819d68f91961e3e1a18431514ae3763ef888cc9f1bdb064b254'),
'2021':(17912,'1be57e49c63a99f6002431a1030c8fbe539b71066c3eaf14f9f58ddc34492cea')}
def rates(root):
    out={}
    for s,(size,fp) in CSV.items():
        path=root/(s+'.csv');raw=path.read_bytes()
        assert len(raw)==size and sha256(raw).hexdigest()==fp
        with path.open(newline='',encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                u=r['Date']; fmt='%m/%d/%Y' if len(u.split('/')[-1])==4 else '%m/%d/%y'
                dt=datetime.strptime(u,fmt).date()
                if dt.year not in Y or not r['10 Yr']:continue
                v=Decimal(r['10 Yr'])*100
                assert v==int(v) and dt not in out
                out[dt]=int(v)
    return out
def xml(path,tag,year):
    b=path.read_bytes();print(path,sha256(b).hexdigest())
    out={}
    for node in ET.fromstring(b).findall('.//{*}properties'):
        d=datetime.fromisoformat(node.find('{*}NEW_DATE').text).date()
        assert d.year==year
        v=node.find('{*}'+tag)
        if v is not None and v.text:
            assert d not in out
            z=Decimal(v.text)*100;assert z==int(z)
            out[d]=int(z)
    return out
def main():
    n=rates(Path('tmp-world-nominal-alias'))
    join={k:v for k,v in n.items() if k.year==2017}
    anchor=xml(ROOT/'nominal/2017.xml','BC_10YEAR',2017)
    assert join==anchor
    for y in Y:
        r=xml(ROOT/f'{y}.xml','TC_10YEAR',y)
        k={d for d in n if d.year==y}
        common=k&r.keys()
        print(y,len(k),len(r),len(common),len(k^r.keys()))
if __name__=='__main__':main()
