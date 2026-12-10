"""FR2004 published change codes versus consecutive levels, no value export."""
from decimal import Decimal,InvalidOperation
from hashlib import sha256
import json,urllib.request as req
ROOT="https://markets.newyorkfed.org/api/pd/get/asof/"
PAIRS=[("2014-12-31","2015-01-07"),("2019-12-18","2019-12-25"),("2020-03-18","2020-03-25"),("2021-11-17","2021-11-24")]
KEYS=["PDFTD-USTET","PDFTR-USTET"]
def get(d):
    assert d<"2022-01-01"
    with req.urlopen(ROOT+d+".json",timeout=8) as r:b=r.read(800000)
    x=json.loads(b)["pd"]["timeseries"]
    assert {v["asofdate"] for v in x}=={d}
    y={}
    for v in x:
        k=v["keyid"]
        if k not in KEYS+[n+"C" for n in KEYS]:continue
        try:y[k]=Decimal(v["value"].replace(",",""))
        except InvalidOperation:y[k]=None
    return y,sha256(b).hexdigest()
def compare(a,b):
    l,hl=get(a);r,hr=get(b);w={}
    for k in KEYS:
        v=[l.get(k),r.get(k),r.get(k+"C")]
        w[k]={"all_numeric":None not in v}
        if None not in v:
            e=v[1]-v[0]-v[2]
            w[k].update(matches=e==0,rounded_within_one=abs(e)<=1,sign_matches=(v[1]-v[0]).compare(0)==v[2].compare(0))
    return {"from":a,"to":b,"reply_sha":[hl,hr],"checks":w}
if __name__=="__main__":
    print(json.dumps([compare(a,b) for a,b in PAIRS],indent=2,sort_keys=True))
