from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import csv,gzip,json,sys
def sign(x):return int(x>0)-int(x<0)
S=10**6
D0=int(datetime(2019,7,1,tzinfo=timezone.utc).timestamp())*S
D1=D0+86400*S

def analyze(path):
    if path.stat().st_size>5*1024**2:raise ValueError("compressed file too large")
    blocks={}
    dt=[];last=-1;oo=0;badid=0;equal=0;seen=set()
    with gzip.open(path,"rt",newline="") as f:
        for x in csv.DictReader(f):
            t=int(x["timestamp"]);a=int(x["local_timestamp"])
            if not (D0<=a<D1 and D0-3600*S<=t<D1+3600*S):raise ValueError("time outside study envelope")
            delta=a-t
            dt.append(delta)
            oo+=a<last;equal+=a==last;last=a
            i=x["id"]
            if not i:badid+=1
            if i and i in seen:raise ValueError("duplicate explicit ID")
            if i:seen.add(i)
            amount=Decimal(x["amount"])
            if amount<=0 or x["side"] not in ("buy","sell"):raise ValueError("amount or side")
            if not D0+3600*S<=t<D0+23*3600*S:continue
            u=(t-D0)//(600*S)
            edge=D0+(u+1)*600*S
            known=max(t,a)
            b=blocks.setdefault(u,[0,0,[Decimal(0)]*3])
            if known>edge:b[0]+=1
            if known>edge+5*S:b[1]+=1
            z=amount*(1 if x["side"]=="buy" else -1)
            b[2][0]+=z
            if known<=edge:b[2][1]+=z
            if known<=edge+5*S:b[2][2]+=z
    dt.sort()
    report=dict(count=len(dt),id_missing=badid,recv_reverse=oo,recv_ties=equal,
        negative=sum(x<0 for x in dt),q_ms=[dt[int(p*(len(dt)-1))]/1000 for p in (0,.5,.95,.99,1)],
        blocks=len(blocks),total_blocks=132,
        late=[sum(x[j] for x in blocks.values()) for j in (0,1)],
        affected_blocks=[sum(x[j]>0 for x in blocks.values()) for j in (0,1)],
        sign_diff=[sum(sign(x[2][0])!=sign(x[2][j]) for x in blocks.values()) for j in (1,2)])
    report["sha256"]=sha256(path.read_bytes()).hexdigest()
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    analyze(Path(sys.argv[1]))
