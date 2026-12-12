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
        if 2015<=d.year<=2019 and x["10 Yr"] not in ("","N/A"):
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
    def csv_rate(path,pin,column):
        out={}
        for x in csv.DictReader(read(path,pin).decode("utf-8-sig").splitlines()):
            d=datetime.strptime(x["Date"],"%m/%d/%y" if len(x["Date"].split("/")[-1])==2 else "%m/%d/%Y").date()
            assert d.year<=2020 and d not in out
            if x[column] not in ("","N/A"):out[d]=bp(x[column])
        return out
    R=csv_rate("tmp-world-spf-tips-bridge/real.csv","9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c","10 YR")
    assert all(R.get(d)==v for d,v in real.items())
    n.update(csv_rate("tmp-world-nominal-alias/2020.csv","edcf1c8be9622f3cd92eb7de1847aefc3977e2118e2ff9af67f46614a5c306a7","10 Yr"))
    e=[(date.fromisoformat(d)+timedelta(days=1),v) for d,v in [
        ("2017-11-13",220),("2018-02-09",225),("2018-05-11",230),("2018-08-10",220),("2018-11-13",221),
        ("2019-03-22",220),("2019-05-10",220),("2019-08-09",220),("2019-11-15",220),
        ("2020-02-14",220),("2020-05-15",214),("2020-08-14",203),("2020-11-16",212)]]
    all_=[]
    for d in sorted(n.keys()&R.keys()):
        if d.year<2018:continue
        rel,E=max(x for x in e if x[0]<=d)
        all_.append((d,rel,E,n[d]-R[d],n[d]-R[d]-E))
    from itertools import combinations
    out={k:Counter() for k in ("within","adjacent","constant")}
    editions={d:i for i,d in enumerate(sorted(set(x[1] for x in all_)))}
    def add(k,x,y):
        out[k]["pairs"]+=1
        if x==0 or y==0:
            out[k]["tie"]+=1
            if (x==0)!=(y==0):out[k]["different_tie"]+=1
        if x*y<0:out[k]["invert"]+=1
        if x!=y:out[k]["different_value"]+=1
    for a,b in combinations(all_,2):
        x=b[3]-a[3]; y=b[4]-a[4]
        if a[1]==b[1]:
            add("within",x,y)
        if editions[b[1]]-editions[a[1]]==1:
            add("adjacent",x,y)
        add("constant",x,(b[3]-all_[0][2])-(a[3]-all_[0][2]))
    intra=out["within"]; constant=out["constant"]
    assert intra["pairs"]>0 and intra["different_value"]==0 and constant["different_value"]==0
    assert len(all_)==750 and len(editions)==13
    by=[(a,b) for a,b in zip(all_,all_[1:]) if (b[0]-a[0]).days<=4]
    print(json.dumps(dict(sessions=len(all_),editions=len(editions),bins=out, transitions=len(by),
        changes=sum((b[3]-a[3])!=(b[4]-a[4]) for a,b in by),
        changed_sign=sum(s(b[3]-a[3])!=s(b[4]-a[4]) for a,b in by))))
