import csv,hashlib,io,json,sys
from pathlib import Path
from datetime import date
from collections import Counter
from decimal import Decimal
p=Path(sys.argv[1])
raw=(p/"nyfed_2019_2021.json").read_bytes()
v=(p/"alfred_20210412_wide.csv").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1"
assert hashlib.sha256(v).hexdigest()=="4212063edc03d2889a79d2dbcc928ab61d1042897601ffc90e109df0cfe9eb46"
R={z["operationDate"]:z for z in json.loads(raw)["repo"]["operations"]
   if (z["operationType"],z["term"],z["auctionStatus"],z["closeTime"])==("Reverse Repo","Overnight","Results","13:15")
   and any(x["securityType"]=="Treasury" for x in z["details"])}
assert len(R)==751
A={z["observation_date"]:Decimal(z["RRPONTSYD_20210412"])
   for z in csv.DictReader(io.StringIO(v.decode())) if z["RRPONTSYD_20210412"] not in ("",".")}
assert "2021-04-02" not in A
def duration(z):
 return (date.fromisoformat(z["maturityDate"])-date.fromisoformat(z["settlementDate"])).days
special={}
late={}
ct=Counter()
st=Counter()
for k,x in sorted(R.items()):
 n=duration(x);decl=x["termCalenderDays"]
 ct[n]+=1;st[f"{n}/{decl}"]+=1
 if x["lastUpdated"].startswith("2023-09-27"):
  special[k]=dict(maturity=x["maturityDate"],duration=n,declared=decl,
   current=str(Decimal(x["totalAmtAccepted"])/10**9),vintage=str(A.get(k)))
 if x["lastUpdated"][:10]!=k:late[k]=n
over=set(A)&set(R)
errs=[k for k in sorted(over) if A[k]!=(Decimal(R[k]["totalAmtAccepted"])/10**9).quantize(Decimal(".001"))]
bounds=("2019-04-15","2021-04-05")
missing=[k for k in sorted(R) if bounds[0]<=k<=bounds[1] and k not in A]
allrows=json.loads(raw)["repo"]["operations"]
diffs={}
for k in errs:
 regular=Decimal(R[k]["totalAmtAccepted"])/10**9
 small=sum((Decimal(z["totalAmtAccepted"])/10**9 for z in allrows if z["operationDate"]==k and z["operationType"]=="Reverse Repo" and z["term"]=="Overnight" and z["auctionStatus"]=="Results" and z["closeTime"]=="10:00"),Decimal(0))
 diffs[k]=dict(regular=str(regular),small=str(small),vintage=str(A[k]),same=(regular+small==A[k]))
print(json.dumps(dict(missing_vintage=missing,exercise_reconciliation=diffs,durations=ct,duration_declared=st,special=special,late=late,matched=len(over),unequal=errs,extra_alfred=sorted(set(A)-set(R))),indent=2))
