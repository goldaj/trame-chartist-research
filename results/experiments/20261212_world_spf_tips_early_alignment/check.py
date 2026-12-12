import json,csv
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime,date,timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median

def read(p,pin):
    raw=Path(p).read_bytes()
    assert sha256(raw).hexdigest()==pin
    return raw

def bp(x):
    y=Decimal(x)*100
    assert y==int(y)
    return int(y)

def s(x):return int(x>0)-int(x<0)

if __name__=="__main__":
    n={}
    raw=read("tmp-world-nominal-alias/2010-2019.csv","a9278f347b48b819d68f91961e3e1a18431514ae3763ef888cc9f1bdb064b254")
    for x in csv.DictReader(raw.decode("utf-8-sig").splitlines()):
        d=datetime.strptime(x["Date"],"%m/%d/%y" if len(x["Date"].split("/")[-1])==2 else "%m/%d/%Y").date()
        if 2015<=d.year<=2017 and x["10 Yr"] not in ("","N/A"):
            assert d not in n
            n[d]=bp(x["10 Yr"])
    real={}
    for year,pin in [(2015,"64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1"),
                     (2016,"88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29"),
                     (2017,"a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d")]:
        for node in ET.fromstring(read(f"rate-treasury-pre2022/{year}.xml",pin)).iter():
            if node.tag.rsplit("}",1)[-1]!="properties": continue
            z={ch.tag.rsplit("}",1)[-1]:ch.text for ch in node}
            d=date.fromisoformat(z["NEW_DATE"][:10])
            assert d.year==year and d not in real
            if z.get("TC_10YEAR"):real[d]=bp(z["TC_10YEAR"])
    e=[(date.fromisoformat(d)+timedelta(days=1),v) for d,v in [
        ("2015-02-13",210),("2015-05-15",214),("2015-08-14",215),("2015-11-13",215),
        ("2016-02-12",212),("2016-05-13",220),("2016-08-12",215),("2016-11-14",222),
        ("2017-02-10",230),("2017-05-12",230),("2017-08-11",225),("2017-11-13",220)]]
    all_=[]
    for d in sorted(n.keys()&real.keys()):
        if d<e[0][0]:continue
        rel,E=max(x for x in e if x[0]<=d)
        all_.append((d,rel,E,n[d]-real[d],n[d]-real[d]-E))
    runs=[(a,b) for a,b in zip(all_,all_[1:]) if (b[0]-a[0]).days<=4]
    diff=[(b[3]-a[3],b[4]-a[4]) for a,b in runs]
    same=[b[2]-a[2] for a,b in runs if b[1]!=a[1] and b[1].year==a[1].year]
    print(json.dumps(dict(sessions=Counter(x[0].year for x in all_),editions=len({x[1] for x in all_}),
        ages=[min((x[0]-x[1]).days for x in all_),max((x[0]-x[1]).days for x in all_)],
        W=[min(x[4] for x in all_),median(x[4] for x in all_),max(x[4] for x in all_)],
        changes=sum(a!=b for a,b in diff),total_transitions=len(diff),
        sign_diff=sum(s(a)!=s(b) for a,b in diff),opposed=sum(a*b<0 for a,b in diff),
        same_horizon=[same.count(0),sum(x>0 for x in same),sum(x<0 for x in same)])))
