from bisect import bisect_left
from decimal import Decimal
from collections import Counter
import csv,gzip,sys,json
H=3600*10**6
for p in sys.argv[1:]:
    with gzip.open(p,"rt") as f:
        rows=[(int(x["local_timestamp"]),int(x["funding_timestamp"]),Decimal(x["funding_rate"]),Decimal(x["predicted_funding_rate"]),Decimal(x["open_interest"])) for x in csv.DictReader(f)]
    t=[r[0] for r in rows]
    assert t==sorted(t) and t[-1]<1640995200*10**6
    end={}
    for r in rows:
        end[r[1]]=r
    c=Counter()
    for o in range(t[0]//H*H+H,t[-1]+1,H):
        j=bisect_left(t,o)-1
        a=rows[j]; b=end[a[1]]
        assert a[0]<o
        if not (a[1]>o and o-a[0]<=60*10**6): continue
        c["valid_origins"]+=1
        c["last_in_bucket_after_origin"]+=b[0]>=o
        if b[0]<o: continue
        for k,pos in [("funding",2),("predicted",3),("open_interest",4)]:
            c[k+"_value_changes"]+=a[pos]!=b[pos]
            c[k+"_sign_changes"]+=a[pos].compare(0)!=b[pos].compare(0)
        c["gap_sign_changes"]+=(a[3]-a[2]).compare(0)!=(b[3]-b[2]).compare(0)
    print(json.dumps(dict(c),sort_keys=True))
