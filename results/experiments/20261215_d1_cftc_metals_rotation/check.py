from pathlib import Path
import sys,hashlib,json,runpy,contextlib,io
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="26f6b4f9e345896665b6ee9f097582cdd85b36777c68b80cac1be639b301c26a"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text();ns={};saved=sys.argv
try:
    sys.argv=[sys.argv[0],sys.argv[2]]
    exec(compile(s[:s.index('direction=np.sign')],str(f),'exec'),ns)
finally:sys.argv=saved
raw_metals=Path(sys.argv[3]).read_bytes()
assert hashlib.sha256(raw_metals).hexdigest()=="090aaf2a9bae42e2521ce16f41dccec3635e91407f5c2917a38b59725b98ae78"
T={k:{} for k in ("084691","085692")}
for x in json.loads(raw_metals):
    d=x["report_date_as_yyyy_mm_dd"][:10];k=x["cftc_contract_market_code"]
    assert d not in T[k]
    T[k][d]=(int(x["m_money_positions_long_all"])-int(x["m_money_positions_short_all"]))/int(x["open_interest_all"])
assert all(sorted(T[k])==ns["dates"] for k in T)
metals=np.array([[T[k][d] for k in T] for d in ns["dates"]])
ds=ns['ds'].astype(int);M=ns['x'];D=86400
ref=Path("daily39/private_predictions.npz");fpin="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(ref.read_bytes()).hexdigest()==fpin
with np.load(ref) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and t.max()<1640995200 and np.all(t%D==0)
o=t//D-1
lo,hi=[int(np.datetime64(j,'D').astype(int)) for j in ('2018-12-24','2019-03-08')]
def tok(a,M,metals):
    i=np.searchsorted(ds,a-10)
    if i<2 or i==len(ds) or ds[i]!=a-10 or np.any(np.diff(ds[i-2:i+1])>9):return None
    if np.any((ds[i-2:i+1]>=lo)&(ds[i-2:i+1]<=hi)):return None
    w=M[i-2:i+1];v=w[:,1:]/w[:,:1]
    def d(k):
        j=2
        return np.r_[v[k,j],v[k,j]-v[k-1,j],(w[k,j+1]-w[k-1,j+1])/w[k-1,0],
                     (v[k]-v[k-1])[[0,1,3]]]
    ang=2*np.pi*float(ds[i]%365.2425)/365.2425
    def rel(k):
        q=metals[k]-metals[k-1];g=(M[k,3]/M[k,0])-(M[k-1,3]/M[k-1,0])
        b=np.r_[g,q];c=(np.all(b>0))-int(np.all(b<0))
        return np.r_[q-g,c]
    return np.r_[(ds[i]-int(np.datetime64('1970-01-05','D').astype(int)))%7,ds[i]-ds[i-1],
                 np.sin(ang),np.cos(ang),d(2),d(1),rel(i),rel(i-1)]
raw=[tok(a,M,metals) for a in o]
ok=np.array([v is not None for v in raw]);X=np.array([v if v is not None else np.zeros(22) for v in raw])
for i in np.flatnonzero(ok)[::9]:
    alt=M.copy();alt[ds>o[i]-10,1:]*=2
    u=metals.copy();u[ds>o[i]-10]*=3
    np.testing.assert_equal(tok(o[i],alt,u),X[i])
feat={'calendar':X[:,:4],'managed':X[:,:7],'metal_rotation':np.c_[X[:,:7],X[:,16:19]],'delay':np.c_[X[:,:7],X[:,19:22]]}
P={'TWIN':q.copy(),**{k:q.copy() for k in feat}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*D)
    ev=ok&(Y==yr)
    if sum(tr)>=35 and np.any(ev):
        for k,f in feat.items():P[k][ev]=fit(f,q,y,tr,ev)
def ba(c,z):return float((c[z].mean()+c[~z].mean())/2)
hit={k:(v>p)==y for k,v in P.items()}
mo=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1200)]
scores={}
for k,h in hit.items():
    c=hit['TWIN'];age=hit['managed']
    scores[k]=dict(ba=ba(h,y),active_ba=ba(h[ok],y[ok]),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_managed=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
assert int(sum(ok))==244 and np.isclose(scores['managed']['ba'],.5363951107136866)
old=Path(sys.argv[4])
assert hashlib.sha256(old.read_bytes()).hexdigest()=="6173c31f34a28d0fc799e86f8ffa12e27c5b15515e0ca83d90d572cae716f500"
argv=sys.argv
try:
    sys.argv=[str(old),argv[1],argv[2]]
    with contextlib.redirect_stdout(io.StringIO()):old_state=runpy.run_path(str(old))
finally:sys.argv=argv
np.testing.assert_equal(ok,old_state["ok"])
np.testing.assert_equal(P["managed"],old_state["P"]["managed"])
print(json.dumps(dict(reference=fpin,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(ok)[::9]),scores=scores),indent=2))
