from decimal import Decimal
from pathlib import Path
from datetime import datetime
import json,hashlib,sys
def dt(s):return int(datetime.fromisoformat(s+"+00:00").timestamp())
start=dt("2018-10-01T00:00:00"); end=start+86400
keys=("open","high","low","close","volume")
def load(p,lo,hi,step,exact=False):
    data=Path(p).read_bytes();digest=hashlib.sha256(data).hexdigest()
    a=json.loads(data)["data"]; assert a["pair"]=="BTC/USD"
    U=list(range(lo,hi,step)); S=set(U)
    times=[int(r["timestamp"]) for r in a["ohlc"]]
    assert times==sorted(set(times)) and set(times)<=S and (not exact or times==U)
    B={}
    for t,r in zip(times,a["ohlc"]):
        q=tuple(Decimal(str(r[z])) for z in keys);o,h,l,c,v=q
        assert all(z.is_finite() for z in q) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
        B[t]=q
    return B,digest
A,p=load("am.json",start,start+43200,60)
B,q=load("pm.json",start+43200,end,60)
N,s=load(sys.argv[1],start,start+31*86400,3600,True)
assert s=="afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025"
assert not A.keys()&B.keys(); M=A|B
G={}
for t in range(start,end,3600):
    ts=range(t,t+3600,60)
    if not all(j in M for j in ts):continue
    V=[M[j] for j in ts]
    G[t]=(V[0][0],max(a[1] for a in V),min(a[2] for a in V),V[-1][3],sum(a[4] for a in V))
fields={k:sum(int(v[i]!=N[t][i]) for t,v in G.items()) for i,k in enumerate(keys)}
T=[t for t in G if t-3600 in G]
diff=sum((G[t][3]>G[t-3600][3])!=(N[t][3]>N[t-3600][3]) for t in T)
vol=max((abs(v[4]-N[t][4]) for t,v in G.items()),default=Decimal(0))
out={"sha256":{"am":p,"pm":q,"H1_month":s},"minute_counts":[len(A),len(B)],"hours_complete":len(G),"OHLCV_mismatch_counts":fields,
     "compared_signs":len(T),"sign_mismatch":diff,"max_abs_volume_diff_btc":str(vol),
     "pass":len(M)>=.99*1440 and len(G)>=.99*24 and fields["close"]==0 and diff==0}
print(json.dumps(out,indent=2))
