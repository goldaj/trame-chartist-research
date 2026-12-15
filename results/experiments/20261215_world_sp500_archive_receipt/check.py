from pathlib import Path
from hashlib import sha256
from decimal import Decimal
import csv,sys,json

def read(f):
    b=Path(f).read_bytes()
    out={};soft=0
    for i,r in enumerate(csv.reader(b.decode("utf-8-sig").splitlines())):
        if i==0:assert r[0] in ("DATE","observation_date","date");continue
        d,x=r[:2]
        if not "2017-01-03"<=d<="2021-12-31":soft+=1;continue
        assert d not in out
        out[d]=None if x.strip() in ("",".") else Decimal(x)
    return sha256(b).hexdigest(),out,soft

h,A,cut=read(sys.argv[1])
assert h=="6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450"
assert cut==0
O=dict(original_sha256=h,first=min(A),last=max(A),calendar_rows=len(A),numerical=sum(v is not None for v in A.values()),empty=sum(v is None for v in A.values()))
if len(sys.argv)>2:
    h2,B,xc=read(sys.argv[2]);common=A.keys()&B.keys()
    O["recovered"]=dict(sha256=h2,ignored_outside=xc,same_bytes=h2==h,same_values_and_missing=A==B,
        missing_dates=len(A.keys()-B.keys()),extra_dates=len(B.keys()-A.keys()),
        common=len(common),changed_common=sum(A[k]!=B[k] for k in common))
else:
    O["recovered"]=None
print(json.dumps(O,indent=2))
