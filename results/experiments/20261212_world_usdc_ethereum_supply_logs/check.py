from urllib.request import urlopen,Request
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from datetime import datetime,timezone
import json
u="https://eth.llamarpc.com"
ADDR="0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"; ZERO="0x"+"0"*64
TRANSFER="0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
def inspect(a):
    b=a+255
    def msg(i,method,params):return dict(jsonrpc="2.0",id=i,method=method,params=params)
    low,high=hex(a),hex(b)
    filt=dict(address=ADDR,fromBlock=low,toBlock=high)
    req=[msg(1,"eth_getBlockByNumber",[low,False]),msg(2,"eth_getBlockByNumber",[high,False]),
         msg(3,"eth_getLogs",[dict(filt,topics=[TRANSFER,ZERO])]),
         msg(4,"eth_getLogs",[dict(filt,topics=[TRANSFER,None,ZERO])])]
    try:
        call=Request(u,data=json.dumps(req).encode(),headers={"Content-Type":"application/json","User-Agent":"Historical-data-audit"},method="POST")
        with urlopen(call,timeout=10) as f:
            raw=f.read(200001)
        assert len(raw)<=200000
        x=json.loads(raw)
        digest=sha256(raw).hexdigest()
        if not isinstance(x,list):return dict(a=a,sha=digest,error="batch_not_list",code=x.get("error",{}).get("code"))
        items={i["id"]:i for i in x}
        if any("error" in i for i in x):
            return dict(a=a,sha=digest,errors={i["id"]:i["error"].get("code") for i in x if "error" in i})
        assert set(items)=={1,2,3,4}
        first,last=[items[i]["result"] for i in (1,2)]
        assert int(first["number"],16)==a and int(last["number"],16)==b
        start,end=[datetime.fromtimestamp(int(x["timestamp"],16),timezone.utc) for x in (first,last)]
        assert start<end<datetime(2022,1,1,tzinfo=timezone.utc)
        counts={}; seen=set()
        for i,k in ((3,"mint"),(4,"burn")):
            seq=items[i]["result"]; counts[k]=len(seq)
            for x in seq:
                key=x["transactionHash"],x["logIndex"]
                assert key not in seen;seen.add(key)
                assert a<=int(x["blockNumber"],16)<=b and not x["removed"] and x["address"].lower()==ADDR
                assert len(x["topics"])==3 and x["topics"][0]==TRANSFER and x["topics"][1 if i==3 else 2]==ZERO
        return dict(a=a,b=b,utc=[start.isoformat(),end.isoformat()],sha=digest,counts=counts)
    except URLError as e:
        return dict(a=a,error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(list(pool.map(inspect,[10000000,13000000])),sort_keys=True))
