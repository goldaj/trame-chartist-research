from pathlib import Path
from datetime import datetime
import csv,gzip,sys,json
from hashlib import sha256
from collections import Counter
from decimal import Decimal as D
S=10**6
D0=int(datetime.fromisoformat("2019-07-01T00:00:00+00:00").timestamp())*S
def sign(x):return int(x>0)-int(x<0)
def compare(a,cap):
    raw=sum(s*v for _,_,s,v in a)
    j=max(range(len(a)),key=lambda i:a[i][3])
    return tuple(map(sign,(raw,sum(z[2] for z in a),sum(s*min(v,cap) for _,_,s,v in a),
                           raw-a[j][2]*a[j][3])))
def prepare(path):
    assert sha256(path.read_bytes()).hexdigest()=="760c09841ab6302c4c4756e03516d44bd05d05e58edab89473a653cb025da00a"
    with gzip.open(path,"rt",newline="") as f:
        out=[]
        for x in csv.DictReader(f):
            t,a=(int(x[k]) for k in ("timestamp","local_timestamp"))
            assert D0<=a<D0+86400*S
            assert x["side"] in ("buy","sell")
            v=D(x["amount"]);assert v>0
            out.append((t,max(t,a),1 if x["side"]=="buy" else -1,v))
        return out
def cap_at(p,lo):
    values=sorted(v for t,at,_,v in p if lo-3600*S<=t<lo and at<=lo)
    if not values:return None,0
    return values[(9*len(values)+9)//10-1],len(values)
def run(path):
    p=prepare(path);counts=Counter();ntrain=[];table=[]
    assert compare([(0,0,1,D(9)),(0,0,-1,D(2)),(0,0,-1,D(2))],D(2))==(1,-1,-1,-1)
    for i in range(6,138):
        lo=D0+i*600*S;hi=lo+600*S
        cap,n=cap_at(p,lo);ntrain.append(n)
        assert cap_at(p+[(hi,hi,1,D("1e9"))],lo)==(cap,n)
        a=[x for x in p if lo<=x[0]<hi and x[1]<=hi]
        if not a or cap is None:continue
        row=compare(a,cap)
        table.append(row);counts[row]+=1
    print(json.dumps(dict(n=len(table),train_min=min(ntrain),train_max=max(ntrain),
        zero=[sum(x[j]==0 for x in table) for j in range(4)],
        changed=[sum(x[j]!=x[0] for x in table) for j in (1,2,3)],
        opposed=[sum(x[j]*x[0]==-1 for x in table) for j in (1,2,3)],
        both_robust_oppose=sum(x[2]*x[0]==-1 and x[3]*x[0]==-1 for x in table)),indent=2))
if __name__=="__main__":
    run(Path(sys.argv[1]))
