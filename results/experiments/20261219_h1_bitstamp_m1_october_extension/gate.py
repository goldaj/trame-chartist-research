from decimal import Decimal
from pathlib import Path
from datetime import datetime
import hashlib,json,sys
def dt(s):return int(datetime.fromisoformat(s+"+00:00").timestamp())
a=dt("2018-10-02T00:00:00"); e=a+2*86400
keys=("open","high","low","close","volume")
def load(p,lo,hi,step):
    data=Path(p).read_bytes();d=hashlib.sha256(data).hexdigest();x=json.loads(data)["data"]
    assert x["pair"]=="BTC/USD" and [int(r["timestamp"]) for r in x["ohlc"]]==list(range(lo,hi,step))
    B={}
    for r in x["ohlc"]:
        q=tuple(Decimal(str(r[z])) for z in keys);o,h,l,c,v=q
        assert all(z.is_finite() for z in q) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
        B[int(r["timestamp"])]=q
    return B,d
M={};dig={}
for f,i in [(str(i).zfill(2),i) for i in range(4)]:
    o=a+i*43200
    B,d=load(f+".json",o,o+43200,60);dig[f]=d
    assert not M.keys()&B.keys();M.update(B)
Q={}
for name,base,sha in [("am",a-86400,"c8d63988727e186e3ecc417fc9fc773e4a6c25bdb1f0ed6f7cfdd2030d565c62"),("pm",a-43200,"851b9ca5224e61fd932d3e86fe5fa5158397eba818b3a6f91a555f052b15949c")]:
    C,d=load(Path(sys.argv[2])/(name+".json"),base,base+43200,60)
    assert d==sha;Q.update(C)
N,s=load(sys.argv[1],a-86400,a-86400+31*86400,3600)
assert s=="afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025"
G={}
for t in range(a-3600,e,3600):
    U=Q if t<a else M
    g=[U[j] for j in range(t,t+3600,60)]
    G[t]=(g[0][0],max(i[1] for i in g),min(i[2] for i in g),g[-1][3],sum(i[4] for i in g))
T=list(range(a,e,3600))
fields={k:sum(G[t][i]!=N[t][i] for t in T) for i,k in enumerate(keys)}
D=[(G[t][3]>G[t-3600][3])!=(N[t][3]>N[t-3600][3]) for t in T]
out={"M1_hashes":dig,"H1_month":s,"minute_count":len(M),"H1_count":len(T),"sign_mismatch":sum(D),
     "midnight_mismatch_count":sum(v for t,v in zip(T,D) if t%86400==0),
     "OHLCV_mismatch":fields,"max_abs_volume_diff_btc":str(max(abs(G[t][4]-N[t][4]) for t in T)),
     "qualifies":fields["close"]==0 and not any(D)}
print(json.dumps(out,indent=2))
# Diagnostic post hoc ; ne change pas la décision du protocole.
touched=[t for t in T if G[t][0]!=N[t][0]]
z=sum(M[t][4]==0 for t in touched)
p=sum(next(M[j][0] for j in range(t,t+3600,60) if M[j][4]>0)==N[t][0] for t in touched)
print(json.dumps({"posthoc_mismatched_open":len(touched),"zero_volume_first":z,"positive_volume_open_matches":p}))
