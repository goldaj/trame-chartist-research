from pathlib import Path
from collections import Counter
import hashlib,json,sys
import numpy as np
h,g=map(Path,sys.argv[1:3])
old="0efe2cb7f39cc3572b76c392ba3c3a21037b2498522180357cf3d3c702d1ec74"
gpin="54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"
assert hashlib.sha256(h.read_bytes()).hexdigest()==old and hashlib.sha256(g.read_bytes()).hexdigest()==gpin
s=h.read_text();i=s.index("G=np.array(sorted(N))");e={};a=sys.argv[:]
try:
    sys.argv=[a[0],*a[3:]];exec(compile(s[:i],str(h),"exec"),e)
finally:sys.argv=a
N,S=e["N"],e["S"];day=e["day"];G={day(d):v for d,v in json.loads(g.read_bytes())}
end=day("2022");assert len(G)==4309 and max(G)<end
J=np.array(sorted(N));C=np.array(sorted(N.keys()&S.keys()&G.keys()))
W=np.array([k for k in range(min(J),end) if (k+3)%7<5])
def ages(d,J,C,W,s,g):
    def most(K):
        i=np.searchsorted(K,d-2,side="right")-1
        return d-int(K[i]) if i>=0 and d-K[i]<=5 else None
    age=most(J);j=np.searchsorted(J,d-2,side="right")-1
    K=J[max(0,j-6):j+1]
    tok=age if len(K)==7 and np.all(np.diff(K)<=5) and all(k in s and k in g for k in K) else None
    return most(W),age,most(C),tok
T=list(range(day("2019"),end));R=np.asarray([ages(d,J,C,W,S,G) for d in T],object)
j=T[33];a=ages(j,J,C,W,S,G);b=ages(j,J[J<=j-2],C[C<=j-2],W[W<=j-2],
  {k:2*v for k,v in S.items() if k<=j-2},{k:v*3 for k,v in G.items() if k<=j-2})
assert a==b
def episodes(a):
    mask=np.array(a,bool)
    return dict(n=int(sum(mask)),runs=int(sum(mask&~np.r_[False,mask[:-1]])))
differs=(R[:,0]!=R[:,3])
filtered=dict(n=len(T),weekday_vs_nasdaq=episodes(R[:,0]!=R[:,1]),nasdaq_vs_common=episodes(R[:,1]!=R[:,2]),
   common_vs_token=episodes(R[:,2]!=R[:,3]),weekday_vs_token=episodes(differs),age_token_counts=dict(Counter(map(str,R[:,3]))),
   diff_days_by_weekday={j:int(sum(differs&(((np.array(T)+3)%7)==j))) for j in range(7)})
assert sum(filtered["diff_days_by_weekday"].values())==filtered["weekday_vs_token"]["n"]
print(json.dumps(filtered,indent=2))
