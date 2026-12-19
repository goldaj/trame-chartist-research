from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
from itertools import accumulate
import json
import subprocess
from urllib.parse import urlencode

base=int(datetime(2017,5,10,tzinfo=timezone.utc).timestamp())
expected="72f217b5da6ce5a43bd50497f1b0819c75dc77aeaa6f3d2a6e6fd8d9335843ca"
url="https://www.bitstamp.net/api/v2/ohlc/btcusd/?"+urlencode({"step":60,"limit":480,"start":base,"end":base+479*60})
r=subprocess.run(["curl","-sS","--max-time","12","-w","\n%{http_code}",url],capture_output=True,check=False)
raw,sep,http=r.stdout.rpartition(b"\n")
print(json.dumps({"curl":r.returncode,"http":http.decode() if sep else None,"exact_octets":r.returncode==0 and sha256(raw).hexdigest()==expected}))
if r.returncode or http!=b"200" or sha256(raw).hexdigest()!=expected:
    raise SystemExit(2)

def run(data):
    d=json.loads(data)["data"]
    bars=d["ohlc"]
    assert d["pair"]=="BTC/USD" and [int(x["timestamp"]) for x in bars]==list(range(base,base+480*60,60))
    def ohlc(p):return (p[0],max(p),min(p),p[-1])
    def rhythm(xs):
        last=n=best=0
        for x in xs:
            sign=(x>0)-(x<0)
            n=(n+1 if sign==last else 1) if sign else 0
            best=max(best,n)
            last=sign
        return best
    out=dict(attempts=0,changed_naive=0,changed_admitted=0,identical=0,rejected=0,admitted=0,reversibility_errors=0,zero_volume_touched=0,zero_volume_admitted=0,zero_volume_changed_admitted=0)
    for h in range(8):
        s=bars[h*60:(h+1)*60]
        p=[Decimal(x["close"]) for x in s]
        base_ohlc=ohlc(p)
        xs=[b-a for a,b in zip(p,p[1:])]
        original=rhythm(xs)
        for i in range(58):
            out["attempts"]+=1
            zero=not Decimal(s[i+1]["volume"]) or not Decimal(s[i+2]["volume"])
            out["zero_volume_touched"]+=int(zero)
            if xs[i]==xs[i+1]:
                out["identical"]+=1
                continue
            ys=xs[:]
            ys[i],ys[i+1]=ys[i+1],ys[i]
            changed=rhythm(ys)!=original
            out["changed_naive"]+=int(changed)
            if ohlc(list(accumulate(ys,initial=p[0])))!=base_ohlc:
                out["rejected"]+=1
                continue
            out["admitted"]+=1
            out["changed_admitted"]+=int(changed)
            out["zero_volume_admitted"]+=int(zero)
            out["zero_volume_changed_admitted"]+=int(zero and changed)
            assert sorted(ys)==sorted(xs)
            ys[i],ys[i+1]=ys[i+1],ys[i]
            out["reversibility_errors"]+=int(ys!=xs)
    assert out["attempts"]==464 and out["attempts"]==out["identical"]+out["rejected"]+out["admitted"]
    return out

one,two=run(raw),run(raw)
assert one==two and one["reversibility_errors"]==0
print(json.dumps(one,sort_keys=True))
