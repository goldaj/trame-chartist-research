from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
B,U=map(Path,sys.argv[1:3])
H=86400
pins={
 "ETHBTC":{2018:"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5",2019:"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a",2020:"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082",2021:"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79"},
 "ETHUSD":{2018:"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4",2019:"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2",2020:"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014",2021:"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"}}
def time(s):return int(np.datetime64(s,"s").astype(int))
D={}
for name,root,pattern,symbol in [("ETHBTC",B,"ethbtc-ohlc-","ETH/BTC"),("ETHUSD",U,"ethusd-","ETH/USD")]:
    d={};seen=set()
    for yr,h in pins[name].items():
        f=root/f"{pattern}{yr}.json";b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==h
        rows=json.loads(b)["data"];assert rows.get("market",rows.get("pair"))==symbol
        for r in rows["ohlc"]:
            u=int(r["timestamp"])
            assert u not in seen and time(str(yr))<=u<time(str(yr+1)) and u%H==0
            seen.add(u)
            k=u+H
            if k>=time("2022"):continue
            v=float(r["close"]);assert np.isfinite(v) and v>0
            d[k]=v
    D[name]=d
from research.token_grammar.wickchoir import read,bars
from research.token_grammar.triscope import fit
f=Path("daily39/private_predictions.npz");ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==ref
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<time("2022")
s,X=read("H1",Path("input"),3600);k=s<time("2022");s,X=s[k],X[k];pin="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
assert hashlib.sha256(s.astype("<i8").tobytes()+X.astype("<f8").tobytes()).hexdigest()==pin
ht,hx=bars(s,X,H,3600);d={z:p for z,p in zip(ht,hx[:,3])}
D["BTCUSD"]=d
o=t-H
def take(o,D,lag):
    X=[]
    for O in o:
        b=O-lag*H;a=b-H
        assert a<b<O
        if not all(a in x and b in x for x in D.values()):
            X.append((0,0,0,0));continue
        X.append((1,*[np.log(D[x][b]/D[x][a]) for x in ("BTCUSD","ETHUSD","ETHBTC")]))
    return np.array(X)
A=take(o,D,1);L=take(o,D,2);j=np.flatnonzero(A[:,0])[0]
F={k:{d:p if d<o[j] else 5*p for d,p in x.items()} for k,x in D.items()}
np.testing.assert_equal(A[j:j+1],take(o[j:j+1],F,1))
def metrics(A):
    a,B,U,E=A.T;res=U-E-B;opp=(U*E<0)
    return opp,res
g,r=metrics(A);G,R=metrics(L)
arms={"TWIN":None,"mask":A[:,:1],"btc":A[:,:2],
 "eth_disagreement":np.c_[A,g],"residual":np.c_[A,g,r,np.sign(A[:,1])*g],
 "lagged_residual":np.c_[A,g,L[:,0],R,np.sign(L[:,1])*G]}
mo=t.astype("datetime64[s]").astype("datetime64[M]");year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
W={}
for name,F in arms.items():
    w=q.copy()
    if F is not None:
        for i in range(2017,2022):
            ev=year==i;tr=t<time(str(i))-20*H
            if tr.sum()>=90:w[ev]=fit(F,q,y,tr,ev)
    W[name]=w
Z=(q>p)==y
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rg=np.random.default_rng(20261215)
boot=[np.concatenate([groups[i] for i in rg.integers(len(groups),size=len(groups))]) for _ in range(1000)]
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
res={}
for k,Q in W.items():
    B=(Q>p)==y
    res[k]=dict(ba=ba(B,y),brier=float(np.square(Q-y).mean()),repairs=int(sum(B&~Z)),harms=int(sum(Z&~B)),
        ci_pp=(100*np.quantile([ba(B[d],y[d])-ba(Z[d],y[d]) for d in boot],[.025,.975])).tolist())
test=A[:,0]==1
print(json.dumps(dict(n=len(y),n_matched=int(sum(test)),n_matched_lag=int(sum(L[:,0])),opposed=int(sum(g)),residual_abs_bp=np.quantile(1e4*np.abs(r[test]),[.5,.9,.99]).tolist(),pins=pins,ref=ref,source=pin,scores=res),indent=2))
