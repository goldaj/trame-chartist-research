from pathlib import Path
from hashlib import sha256
import zipfile,io,csv,json
import numpy as np
from research.token_grammar.triscope import fit
MS=3600000
stamp=lambda s:int(np.datetime64(s,"ms").astype(int))
def load(folder,asset):
    a=[];pins={}
    for year in (2020,2021):
      for m in range(1,13):
        key=f"{year}-{m:02d}";p=Path(folder)/f"{asset}USDT-fundingRate-{key}.zip"
        raw=p.read_bytes();h,n=Path(str(p)+".CHECKSUM").read_text().split();assert n.lstrip("*")==p.name and sha256(raw).hexdigest()==h
        pins[key]=h
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert z.namelist()==[p.stem+".csv"]
            for row in csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())):
                t=int(row["calc_time"]);v=float(row["last_funding_rate"]);interval=int(row["funding_interval_hours"])
                if stamp("2020")<=t<stamp("2022"):
                    assert np.isfinite(v) and interval==8
                    k=(t+4*MS)//(8*MS)*(8*MS);assert abs(t-k)<=60000
                    a.append((k,t,v))
    assert np.all(np.diff([k for k,t,v in a])>0)
    return {k:(t,v) for k,t,v in a},pins
B,bp=load("funding_sources","BTC");E,ep=load("ethfunding_sources","ETH")
s=np.array(sorted(B.keys()&E.keys()));assert len(s)>2000
u=np.array([max(B[j][0],E[j][0]) for j in s])
ready=(u+2*MS-1)//MS*MS;assert np.all(ready-u>=MS) and np.all(np.diff(ready)>0)
F=np.array([[B[j][1],E[j][1]] for j in s])
def token(o,F,lag):
    i=np.searchsorted(ready,o-lag*8*MS,side="right")-1
    if i<23 or o-lag*8*MS-s[i]>=16*MS or not np.all(np.diff(s[i-23:i+1])==8*MS):return None
    rr=[]
    for j in range(i-2,i+1):
        assert ready[j]<=o-lag*8*MS and u[j]+MS<=ready[j]
        rr.append(np.sign(F[j]-F[j-21:j]).mean(0))
    rank=np.array(rr)
    return np.r_[F[i-2:i+1].mean(0),rank.mean(0),np.mean(np.sign(rank[:,0])*np.sign(rank[:,1])<0),rank[:,0].mean()-rank[:,1].mean()]
ref=Path("daily39/private_predictions.npz");rf="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert sha256(ref.read_bytes()).hexdigest()==rf
t,y,p,q=[np.load(ref)[j] for j in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()*1000<stamp("2022")
o=(t-86400)*1000
A=[token(j,F,0) for j in o];D=[token(j,F,12) for j in o];ok=np.array([a is not None and b is not None for a,b in zip(A,D)])
X=np.array([a if a is not None else np.zeros(6) for a in A]);Z=np.array([a if a is not None else np.zeros(6) for a in D])
tr=ok&(t*1000<stamp("2021")-20*24*MS);te=(o>=stamp("2021"));ev=ok&te
i=np.flatnonzero(ok)[0]
G=F.copy();G[ready>o[i]]*=9
np.testing.assert_equal(token(o[i],F,0),token(o[i],G,0))
assert tr.sum()>=90 and ev.any()
W={"TWIN":q.copy()}
for k,M in {"btc":X[:,0:1],"eth":X[:,1:2],"levels":X[:,:2],
 "joint_ranks":X,"old_ranks":np.c_[X[:,:2],Z[:,2:]]}.items():
    s0=q.copy();s0[ev]=fit(M,q,y,tr,ev);W[k]=s0
Y=y[te];K=(q[te]>p[te])==Y
mo=t[te].astype("datetime64[s]").astype("datetime64[M]")
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rg=np.random.default_rng(20261215)
boot=[np.concatenate([groups[i] for i in rg.integers(len(groups),size=len(groups))]) for _ in range(1000)]
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
out={}
for k,P in W.items():
    w=P[te];h=(w>p[te])==Y
    out[k]=dict(ba=ba(h,Y),brier=float(np.square(w-Y).mean()),repair=int(sum(h&~K)),harm=int(sum(~h&K)),
        ci_pp=(100*np.quantile([ba(h[x],Y[x])-ba(K[x],Y[x]) for x in boot],[.025,.975])).tolist())
print(json.dumps(dict(n_test=int(sum(te)),n_fit=int(sum(tr)),n_eligible=int(sum(ev)),paired_slots=len(s),
 opposite_rank_days=int(sum(ev&(X[:,4]>0))),pins={"BTC":bp,"ETH":ep,"ref":rf},scores=out),indent=2))
