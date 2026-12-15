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
import numpy as np
def edge(x,v):
    a=x[:10]; b=x[-10:]
    denom=max(abs(x).sum(),1e-12)
    return np.array([(abs(a).sum()+abs(b).sum())/denom, a.sum()*b.sum()/denom**2,
                 (b.sum()-a.sum())/denom,(v[:10].sum()+v[-10:].sum())/v.sum()])
def main(raw):
    pins={'2019-07-01':'ddd7613128ca63adf4a35d15e9390679b4b713592913ca9083253c140351f990','2020-03-01':'a4ec1a2a64aa2bb74d2eca05c1d16a0ff4894cd0ace21c7bdd7ec2614765248a','2021-05-01':'176c25d77c10243770e3254df2e6b7a28fc8949fe55fe3697ed0a7a3f07e1b43'}
    assert sha256(Path(raw).read_bytes()).hexdigest()==pins[DAY]
    F=defaultdict(list)
    for r in read(raw):
        b=(r[0]-D*S)//(60*S)
        if 0<=b<1380:F[b].append(r)
    def collect(delay):
        prior=None; V=[]
        for i in range(1380):
            if delay=="final": G=F[i]
            else:
                lim=D*S+(60*(i+1) if delay!="hour" else 3600*(i//60+1))*S
                if delay!="hour":lim+=int(delay)*1000
                G=[r for r in F[i] if r[1]<=lim]
            p=calc(G)
            if p is None: V.append((np.nan if prior is None else 0.,0.))
            else:
                prior=p[3]
                V.append((np.log(float(p[3]/p[0])),float(p[4])))
        A=np.array(V).reshape(23,60,2)
        return np.array([edge(x,v) if v.sum()>0 and np.isfinite(x).all() else np.full(4,np.nan) for x,v in A.transpose(0,2,1)])
    Q=collect("final")
    out={}
    for delay in ("0","100","250","1000","hour"):
        x=collect(delay); ok=np.isfinite(x).all(1)&np.isfinite(Q).all(1)
        wrong=abs(x[ok]-Q[ok])>1e-10
        out[delay]=dict(compared=int(ok.sum()), no_context=int((~ok).sum()),
                        changed_hours=int(wrong.any(1).sum()), changed_fields=wrong.sum(0).tolist())
    print(json.dumps(dict(date=DAY,delay=out),indent=2))
if __name__=="__main__":main(*sys.argv[2:])
