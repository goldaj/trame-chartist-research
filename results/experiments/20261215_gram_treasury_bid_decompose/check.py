from pathlib import Path
import sys,hashlib,json
import numpy as np
p=Path(sys.argv[1]);pin="03931a31885414b41ddc05117c7daeac9aa38571dde8bd130b8e99f63c58671c"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
A=json.loads(p.read_bytes())['data']
dates=np.array([r['auction_date'] for r in A],dtype='datetime64[D]');delta=np.diff(dates).astype(int);M=delta<=9
assert dates[-1]<np.datetime64('2022') and min(delta)>0
def g(r,k):return float(r[k]) if r[k] not in ('null',None) else 0
K=('total_tendered','total_accepted','soma_tendered','soma_accepted','bid_to_cover_ratio')
t,a,s,v,q=np.array([[g(r,k) for k in K] for r in A]).T
df=lambda r:np.diff(np.log(r))
f=df(t-s);g=-df(a-v);net=df((t-s)/(a-v));raw=df(t/a);printed=df(q)
np.testing.assert_allclose(net,f+g,rtol=0,atol=1e-14)
s=lambda v:np.where(np.abs(v)<1e-12,0,np.sign(v))
u,w,r,b,text=[s(x)[M] for x in (f,g,net,raw,printed)]
print(json.dumps(dict(pin=pin,n=int(sum(M)),opp_offers=int(sum(r*u<0)),
  inverse_while_growing=int(sum((r>0)&(u<0))),inverse_while_falling=int(sum((r<0)&(u>0))),
  moved_on_static=int(sum((r!=0)&(u==0))),counteracting=int(sum(u*w<0)),
  accepted_only_dominates=int(sum(abs(g[M])>abs(f[M]))),raw_opp=int(sum(r*b<0)),
  raw_nonmatch=int(sum(r!=b)),printed_lost=int(sum((text==0)&(r!=0))),printed_opp=int(sum(r*text<0))),indent=2))
