import csv, hashlib, io, json, sys
from decimal import Decimal
from pathlib import Path
p=Path(sys.argv[1])
raw=(p/"nyfed_2019_2021.json").read_bytes()
v=(p/"alfred_20210913.csv").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1"
assert hashlib.sha256(v).hexdigest()=="d8c29a49946c9d307ad42bb0b5d101faf74fae510bcd85b2c98a87968a285782"
d={e["operationDate"]:Decimal(e["totalAmtAccepted"])/10**9
   for e in json.loads(raw)["repo"]["operations"]
   if (e["operationType"],e["term"],e["auctionStatus"],e["closeTime"])==("Reverse Repo","Overnight","Results","13:15")
   and any(x["securityType"]=="Treasury" for x in e["details"])}
C={}
for r in csv.DictReader(io.StringIO(v.decode())):
 date=r["observation_date"];val=r["RRPONTSYD_20210913"]
 assert "2021-08-16"<=date<="2021-09-10" and date not in C
 if val not in {"","."}:
   C[date]=Decimal(val)
both=set(d)&set(C)
print(json.dumps(dict(n_observed=len(C),matched=len(both),missing_current=sorted(set(C)-set(d)),equal=sum(C[k].quantize(Decimal(".001"))==d[k].quantize(Decimal(".001")) for k in both),
anchors={k:{"vintage":str(C[k]),"current":str(d[k])} for k in ("2021-08-16","2021-09-03","2021-09-10")}),indent=2))
