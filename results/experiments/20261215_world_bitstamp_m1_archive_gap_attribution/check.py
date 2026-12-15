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
    Q=archive(ref);F=defaultdict(list)
    for r in read(raw):
        b=(r[0]-D*S)//(60*S)
        if 0<=b<1380:F[b].append(r)
    delays=(0,25,50,100,250,1000,"final")
    out={str(d):Counter(ohlc=0,close=0,volume=0,late=0) for d in delays}
    transition={k:Counter() for k in ("OHLC","close","volume")}; n=0
    def match(a,b):
        if b is None: return False,False,False
        return a[:4]==b[:4],a[3]==b[3],abs(a[4]-b[4])<=Decimal("0.00000001")
    for k in range(1380):
        a=Q.get(k)
        if a is None or a[4]<=0:continue
        n+=1;G=F[k]
        E=[]
        for d in delays:
            known=G if d=="final" else [r for r in G if r[1]<=D*S+(k+1)*60*S+1000*d]
            x=match(a,calc(known)); M=out[str(d)]
            for j,item in enumerate(("ohlc","close","volume")):M[item]+=x[j]
            M["late"]+=len(G)-len(known)
            E.append(x)
        for key,b,z in zip(transition,E[0],E[-1]):transition[key][(str(int(b))+str(int(z)))]+=1
    for v in transition.values():assert sum(v.values())==n
    print(json.dumps(dict(date=DAY,n=n,delays=out,transitions=transition),indent=2))
if __name__=="__main__":main(*sys.argv[2:])
