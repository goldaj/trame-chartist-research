from pathlib import Path
import sys,hashlib,json
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="2397505c90d92eabeb5d5d252c966ce1a83b15fb46937eeffb2d23220b2d8867"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
A=json.loads(f.read_bytes())['data']
G=[[],[]]
for r in A:
    a=r['auction_date']
    assert r['original_security_term']=='10-Year' and r['security_type']=='Note' and a<'2022-01-01'
    if not r['security_term'].startswith(('9-Year','10-Year')):continue
    g=lambda k:float(r[k]) if r[k] not in ('null',None) else 0
    q=np.log((g('total_tendered')-g('soma_tendered'))/(g('total_accepted')-g('soma_accepted')))
    G[int(r['inflation_index_security']=='Yes')].append((a,g('high_yield'),q,r['reopening']=='Yes'))
Mdates=[np.array([v[0] for v in J],dtype='datetime64[D]').astype(int) for J in G]
M=[np.array([v[1:] for v in J],float) for J in G];assert all(np.all(np.diff(d)>0) for d in Mdates)
D=86400
ref=Path("exotic54/private_predictions.npz");fpin="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(ref.read_bytes()).hexdigest()==fpin
with np.load(ref) as z:t,y,p,q=[z[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0)
o=(t-3600)//D
U,inv=np.unique(o,return_inverse=True)
def tok(a,M):
    i,j=[np.searchsorted(d,a-2,side='right')-1 for d in Mdates]
    x,y=[a-d[k] for d,k in zip(Mdates,(i,j))]
    if min(i,j)<5 or max(x,y)>70:return None
    def z(v,k):return v[k,:2]-np.median(v[k-4:k,:2],axis=0)
    return np.r_[x/70,y/70,M[0][i,2],M[1][j,2],z(M[0],i),z(M[1],j),z(M[1],j-1)]
raw=[tok(a,M) for a in U]
okday=np.array([v is not None for v in raw]);Z=np.array([v if v is not None else np.zeros(10) for v in raw]);ok=okday[inv];X=Z[inv]
for i in np.flatnonzero(okday)[::9]:
    alt=[x.copy() for x in M]
    for d0,V in zip(Mdates,alt):V[d0>U[i]-2]*=2
    np.testing.assert_equal(tok(U[i],alt),Z[i])
feat={'calendar':X[:,:4],'nominal':X[:,:6],'tips':X[:,:8],'delay':np.c_[X[:,:6],X[:,8:]]}
P={'CUT':q.copy(),**{k:q.copy() for k in feat}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*D)
    ev=ok&(Y==yr)
    if sum(tr)>=2160 and np.any(ev):
        for k,f in feat.items():P[k][ev]=fit(f,q,y,tr,ev)
def ba(c,z):return float((c[z].mean()+c[~z].mean())/2)
hit={k:(v>p)==y for k,v in P.items()}
mo=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1200)]
scores={}
for k,h in hit.items():
    c=hit['CUT'];age=hit['nominal']
    scores[k]=dict(ba=ba(h,y),active_ba=ba(h[ok],y[ok]),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_nominal=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
distinct=[len(np.unique(np.searchsorted(d,o[ok]-2,side='right')-1)) for d in Mdates]
print(json.dumps(dict(distinct=distinct,reference=fpin,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(okday)[::9]),scores=scores),indent=2))
