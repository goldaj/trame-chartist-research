from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
clock=json.loads(Path(sys.argv[1]).read_text());raw=Path(sys.argv[2]).read_bytes()
assert sha256(raw).hexdigest()=="767e29102bf5b7e70a60d6c0868b2b779e2a2caeea7f55856c5d32892d35a269"
dd={}
for r in json.loads(raw):
    a=r["report_date_as_yyyy_mm_dd"][:10];c=r["cftc_contract_market_code"];n=int(r["open_interest_all"])
    dd.setdefault(a,{})[c]=n
rows=[x for x in clock if x["gate"]<"2022-01-01"]
value=lambda x:[dd[x["observed"]][j] for j in ("133741","133742")]
ds=[]
for x,y in zip(rows,rows[1:]):
    a,b=[n-m for m,n in zip(value(x),value(y))]
    ds.append((a*50,b))
def parse(d):
    f=None;out=[];opens=0
    for i,(big,micro) in enumerate(d):
        if f is None:
            if big*micro<0:
                f=[i,(micro>0)-(micro<0),min(abs(big),abs(micro))]
                opens+=1
            continue
        f[2]-=f[1]*micro
        if f[2]<=0:
            out.append((i,i-f[0]+1,f[1]));f=None
        elif i-f[0]==3:f=None
    return opens,out
sign=lambda x:(x>0)-(x<0)
actual=parse(ds);witness=parse([(sign(a),sign(b)) for a,b in ds])
for d,(_,output) in ((ds,actual), ([(sign(a),sign(b)) for a,b in ds],witness)):
    for i in range(len(d)+1):assert parse(d[:i])[1]==[z for z in output if z[0]<i]
common=len({t[0] for t in actual[1]}&{t[0] for t in witness[1]})
print(json.dumps(dict(n=len(ds),events_actual=len(actual[1]),opens_actual=actual[0],events_count=len(witness[1]),
    opens_count=witness[0],same_dates=common,
    actual_lengths=dict(Counter(x[1] for x in actual[1])),count_lengths=dict(Counter(x[1] for x in witness[1]))),sort_keys=True))
print(json.dumps(dict(same_full=len(set(actual[1]) & set(witness[1])))))
