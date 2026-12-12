import csv, json
from datetime import date,timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median
from collections import Counter

def rows(path,pin):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==pin
    return list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))

def bp(x):
    q=Decimal(x)*100
    assert q==int(q)
    return int(q)

def sign(x):
    return int(x>0)-int(x<0)

if __name__=="__main__":
    r=rows("rate-treasury-pre2022/method.csv","d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d")
    n=rows("tmp-world-nominal-alias/2021.csv","1be57e49c63a99f6002431a1030c8fbe539b71066c3eaf14f9f58ddc34492cea")
    from datetime import datetime
    nd={datetime.strptime(z["Date"],"%m/%d/%Y").date():bp(z["10 Yr"]) for z in n}
    e=[(date.fromisoformat(d)+timedelta(days=1),v) for d,v in [
        ("2021-02-12",220),("2021-05-14",230),("2021-08-13",244),("2021-11-15",255)]]
    import xml.etree.ElementTree as X
    raw=Path('rate-treasury-pre2022/2021.xml').read_bytes()
    assert sha256(raw).hexdigest()=='ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'
    real={}
    for node in X.fromstring(raw).iter():
        if node.tag.rsplit('}',1)[-1]!='properties': continue
        z={ch.tag.rsplit('}',1)[-1]:ch.text for ch in node}
        d=date.fromisoformat(z['NEW_DATE'][:10])
        if d<date(2021,12,6) and z.get('TC_10YEAR'):real[d]=bp(z['TC_10YEAR'])
    verification=[]
    for z in r:
        d=datetime.strptime(z["date"],"%m/%d/%Y").date()
        if not e[0][0]<=d<date(2021,12,6) or d not in nd: continue
        if z["nominal_hs_cmt_10yr"] in ("","N/A") or z["real_hs_cmt_10yr"] in ("","N/A"): continue
        N,R=bp(z["nominal_hs_cmt_10yr"]),bp(z["real_hs_cmt_10yr"])
        verification.append(nd[d]==N and real.get(d)==R)
    assert verification and all(verification)
    all_=[]
    for d in sorted(nd.keys()&real.keys()):
        if d<e[0][0]:continue
        N,R=nd[d],real[d]
        pub,E=max((p,v) for p,v in e if p<=d)
        all_.append((d,N,R,pub,E,N-R-E))
    all_.sort()
    counts=Counter(x[3] for x in all_)
    assert len({x[0] for x in all_})==len(all_)
    de=[b[4]-a[4] for a,b in zip(all_,all_[1:])]
    dw=[b[5]-a[5] for a,b in zip(all_,all_[1:])]
    db=[(b[1]-b[2])-(a[1]-a[2]) for a,b in zip(all_,all_[1:])]
    assert all(w==b-e for w,b,e in zip(dw,db,de))
    print(json.dumps(dict(n=len(all_),counts=list(counts.values()),changes=sum(x!=0 for x in de),
                    ages=[min((x[0]-x[3]).days for x in all_),max((x[0]-x[3]).days for x in all_)],
                    both_verified=len(verification),min_w=min(x[5] for x in all_),
                    median_w=median(x[5] for x in all_),max_w=max(x[5] for x in all_),
                    changed_sign=sum(sign(w)!=sign(b) for w,b in zip(dw,db)),
                    opposed_sign=sum(w*b<0 for w,b in zip(dw,db)),published_editions=len(counts))))
