from pathlib import Path
import sys,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="03931a31885414b41ddc05117c7daeac9aa38571dde8bd130b8e99f63c58671c"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
A=json.loads(f.read_bytes())['data']
ds=np.array([r['auction_date'] for r in A],dtype='datetime64[D]').astype(int)
ts=np.array([r['issue_date'] for r in A],dtype='datetime64[D]').astype(int)
assert len(ds)==261 and np.all(np.diff(ds)>0)
def v(r):
    assert r['security_term']=='13-Week' and r['security_type']=='Bill' and r['auction_date']<'2022-01-01'
    g=lambda k:float(r[k]) if r[k] not in ('null',None) else 0
    return (np.log((g('total_tendered')-g('soma_tendered'))/(g('total_accepted')-g('soma_accepted'))),
            g('indirect_bidder_accepted')/g('comp_accepted')-g('indirect_bidder_tendered')/g('comp_tendered'),
            g('primary_dealer_accepted')/g('comp_accepted'))
M=np.array(list(map(v,A)));D=86400
ref=Path("exotic54/private_predictions.npz");fpin="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(ref.read_bytes()).hexdigest()==fpin
with np.load(ref) as z:t,y,p,q=[z[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0)
o=(t-3600)//D
U,inv=np.unique(o,return_inverse=True)
def tok(a,M):
    i=np.searchsorted(ds,a-2)
    if i<13 or i==len(ds) or ds[i]!=a-2 or np.any(np.diff(ds[i-13:i+1])>9):return None
    def d(k):return M[k]-np.median(M[k-12:k],axis=0)
    return np.r_[(ds[i]-int(np.datetime64('1970-01-05','D').astype(int)))%7,ts[i]-a,d(i),d(i-1)]
raw=[tok(a,M) for a in U]
okday=np.array([v is not None for v in raw]);Z=np.array([v if v is not None else np.zeros(8) for v in raw]);ok=okday[inv];X=Z[inv]
for i in np.flatnonzero(okday)[::9]:
    alt=M.copy();alt[ds>U[i]-2,:]*=2
    np.testing.assert_equal(tok(U[i],alt),Z[i])
feat={'calendar':X[:,:2],'demand':X[:,:3],'full':X[:,:5],'delay':np.c_[X[:,:2],X[:,5:]]}
P={'CUT':q.copy(),**{k:q.copy() for k in feat}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*D)
    ev=ok&(Y==yr)
    if sum(tr)>=840 and np.any(ev):
        for k,f in feat.items():P[k][ev]=fit(f,q,y,tr,ev)
def ba(c,z):return float((c[z].mean()+c[~z].mean())/2)
hit={k:(v>p)==y for k,v in P.items()}
mo=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1200)]
scores={}
for k,h in hit.items():
    c=hit['CUT'];age=hit['calendar']
    scores[k]=dict(ba=ba(h,y),active_ba=ba(h[ok],y[ok]),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_calendar=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(reference=fpin,n=len(t),active=int(sum(ok)),distinct_auctions=int(sum(okday)),future_checks=len(np.flatnonzero(okday)[::9]),scores=scores),indent=2))
