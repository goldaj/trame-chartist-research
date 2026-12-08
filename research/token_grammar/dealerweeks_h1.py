"""Verify bounded historic NY Fed dealer observations, preserving no values in results."""
import argparse,json,re
from collections import Counter
from decimal import Decimal,InvalidOperation
from datetime import date
from hashlib import sha256
from pathlib import Path
DATES=["2019-10-02","2020-10-07","2021-10-06"]
URL="https://markets.newyorkfed.org/api/pd/get/asof/"
PROTOCOL="767a269a85abb5879e600bc973c58bb00f39bec6"
FIELDS={"asofdate","keyid","value"}

def sha(b):return sha256(b).hexdigest()

def read(b,d):
    if not b or len(b)>524288:raise ValueError("taille absente ou excessive")
    body=json.loads(b); raw=body.get("pd",{}).get("timeseries")
    if not isinstance(raw,list) or not raw:raise ValueError("liste timeseries absente")
    seen=set(); extra=set(); invalid=Counter()
    for x in raw:
        if not isinstance(x,dict) or not FIELDS.issubset(x):raise ValueError("champs essentiels absents")
        if x["asofdate"]!=d:raise ValueError("date d'observation différente")
        key=x["keyid"]
        if not isinstance(key,str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,120}",key):raise ValueError("clé invalide")
        if key in seen:raise ValueError("clé dupliquée")
        seen.add(key);extra.update(x.keys()-FIELDS)
        if x["value"] is None:invalid["null"]+=1;continue
        try:
            if not Decimal(str(x["value"])).is_finite():invalid["non_finite"]+=1
        except InvalidOperation:invalid["non_numeric"]+=1
    return seen,dict(rows=len(raw),nonnumeric=dict(invalid),extra_point_fields=sorted(extra),envelope_fields=sorted(body.keys()),
            pd_fields=sorted(body["pd"].keys()),time_or_vintage_field_present=any(
                re.search("publish|release|vintage|revis|updated|time",s,re.I) for s in extra | set(body.keys()) | (set(body["pd"])-{"timeseries"})))

def check():
    d=DATES[0];r={"asofdate":d,"keyid":"SAMPLE-0","value":"1.0"}
    wrap=lambda x:json.dumps({"pd":{"timeseries":x}}).encode()
    assert read(wrap([r]),d)[0]=={"SAMPLE-0"}
    for rows,ds in (([r,r],d),([r],DATES[1])):
        try:read(wrap(rows),ds)
        except ValueError:pass
        else:raise AssertionError("invalid test accepted")

def run(folder):
    check();reports={};keys={}
    for d in DATES:
        assert date.fromisoformat(d).weekday()==2
        f=folder/f"{d}.json";b=f.read_bytes() if f.exists() else b""
        row=dict(source=URL+d+".json",sha256=sha(b),bytes=len(b),passed=False)
        try:
            k,v=read(b,d);keys[d]=k;row.update(v,passed=True)
        except (ValueError,TypeError,AttributeError) as e:
            row["reason"]=str(e)[:100]
        reports[d]=row
    allkeys=set.union(*keys.values()) if keys else set()
    intersection=set.intersection(*keys.values()) if keys else set()
    return dict(cycle="H1-451",fit=False,protocol=PROTOCOL,results=reports,
                controls=["wrong_date","duplicate"],union_keys=len(allkeys),common_keys=len(intersection),
                keys_not_common={d:len(k-intersection) for d,k in keys.items()},
                implementation_sha256=sha(Path(__file__).read_bytes()))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    print(json.dumps(run(p.parse_args().folder),indent=2,sort_keys=True))
