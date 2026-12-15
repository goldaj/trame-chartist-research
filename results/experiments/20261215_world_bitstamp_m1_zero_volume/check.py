import csv,gzip,sys,json
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
DAY=sys.argv[1]
assert DAY in ("2019-07-01","2020-03-01","2021-05-01")
D=int(datetime.fromisoformat(DAY).replace(tzinfo=timezone.utc).timestamp())
S=1_000_000; H=3600*S
names=["open","high","low","close","volume"]
def read(f):
    with gzip.open(f,"rt",newline="") as stream:
        r=csv.DictReader(stream)
        assert {"timestamp","local_timestamp","price","amount","id"}<=set(r.fieldnames)
        for i,k in enumerate(r):
            t=int(k["timestamp"]);a=int(k["local_timestamp"])
            assert D*S<=a<(D+86400)*S
            yield t,a,i,k["id"],Decimal(k["price"]),Decimal(k["amount"])
def calc(rows):
    if not rows:return None
    r=sorted(rows,key=lambda x:(x[0],x[2]))
    p=[x[4] for x in r]
    return p[0],max(p),min(p),p[-1],sum(x[5] for x in r)
def archive(f):
    result={}
    with gzip.open(f,"rt",newline="") as src:
        for r in csv.DictReader(src):
            t=r['datetime_utc']
            if t[:10]<DAY: continue
            if t[:10]>DAY: break
            k=int(datetime.fromisoformat(t).timestamp())-D
            assert k%60==0 and k//60 not in result
            result[k//60]=tuple(Decimal(r[v]) for v in names)
    return result
def main(raw,ref):
    pin={'2019-07-01':'ddd7613128ca63adf4a35d15e9390679b4b713592913ca9083253c140351f990','2020-03-01':'a4ec1a2a64aa2bb74d2eca05c1d16a0ff4894cd0ace21c7bdd7ec2614765248a','2021-05-01':'176c25d77c10243770e3254df2e6b7a28fc8949fe55fe3697ed0a7a3f07e1b43'}
    sources={'2019-07-01':'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',
             '2020-03-01':'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
             '2021-05-01':'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
    for p,w in [(raw,pin[DAY]),(ref,sources[DAY])]: assert sha256(Path(p).read_bytes()).hexdigest()==w
    Q=archive(ref);F=defaultdict(list);m=Counter()
    for r in read(raw):
        b=(r[0]-D*S)//(60*S)
        if 0<=b<1380:
            if r[1]>D*S+60*S*(b+1):m['late_trades']+=1
            else:F[b].append(r)
    for k in range(1380):
        m['windows']+=1
        g=calc(F[k])
        if k not in Q:
            m['missing']+=1
            m['missing_active']+=g is not None
            continue
        a=Q[k]
        if a[4]==0:
            m['zero']+=1
            m['zero_with_trades']+=g is not None
            m['zero_flat']+=len(set(a[:4]))==1
            m['zero_with_previous']+=int(k-1 in Q)
            m['zero_flat_and_previous_close']+=k-1 in Q and all(p==Q[k-1][3] for p in a[:4])
        else:
            m['positive']+=1
            m['positive_without_trades']+=g is None
            m['positive_ohlc_exact']+=g is not None and g[:4]==a[:4]
            m['positive_v_exact']+=g is not None and g[4]==a[4]
            m['positive_v_tolerance']+=g is not None and abs(g[4]-a[4])<=Decimal('0.00000001')
    print(json.dumps(dict(date=DAY,**m),indent=2))
if __name__=="__main__":main(*sys.argv[2:])
