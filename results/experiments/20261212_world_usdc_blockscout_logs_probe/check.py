from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import URLError
from hashlib import sha256
from datetime import datetime,timezone
import json
ADDR="0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"; ZERO="0x"+"0"*64
TRANSFER="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
def inspect(a,side):
    b=a+255
    q=dict(module="logs",action="getLogs",fromBlock=a,toBlock=b,address=ADDR,topic0=TRANSFER)
    q["topic"+str(side)]=ZERO;q[f"topic0_{side}_opr"]="and"
    u="https://eth.blockscout.com/api?"+urlencode(q)
    try:
        with urlopen(u,timeout=8) as f:
            raw=f.read(100001)
        assert len(raw)<=100000
        x=json.loads(raw);v=x.get("result")
        summary=dict(start=a,end=b,side=side,sha=sha256(raw).hexdigest(),status=x.get("status"),message=x.get("message"))
        if not isinstance(v,list):return summary
        seen=set(); ages=[]
        for i in v:
            key=i["transactionHash"],i["logIndex"]
            assert key not in seen;seen.add(key)
            assert a<=int(i["blockNumber"],16)<=b and i["address"].lower()==ADDR
            assert i["topics"][0].lower()==TRANSFER and i["topics"][side].lower()==ZERO
            d=datetime.fromtimestamp(int(i["timeStamp"],16),timezone.utc);assert d<datetime(2022,1,1,tzinfo=timezone.utc)
            ages.append(d)
        summary.update(count=len(seen),dates=[min(ages).isoformat(),max(ages).isoformat()] if ages else [])
        return summary
    except (URLError,TimeoutError) as e:
        return dict(start=a,side=side,error=type(e).__name__,status=getattr(e,"code",None))
for a in (10000000,13000000):
    for side in (1,2):print(json.dumps(inspect(a,side),sort_keys=True),flush=True)
