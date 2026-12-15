from pathlib import Path
import csv,hashlib,io,json,sys,zipfile
import numpy as np
from research.token_grammar.triscope import fit
src=Path(sys.argv[1]);ref=Path("daily39/private_predictions.npz")
pins=["0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"]
with zipfile.ZipFile(src) as z:data=z.read("obs.,_initial_release_only.csv")
assert [hashlib.sha256(b).hexdigest() for b in [data,ref.read_bytes()]]==pins
t,y,p,q=[np.load(ref)[j] for j in ["t","y","prior","additive"]]
DAY=86400
def stamp(s):return int(np.datetime64(s,"s").astype(int))
assert len(t)==1826 and t.max()<stamp("2022")
D={}
for x in csv.DictReader(io.StringIO(data.decode("utf-8-sig"))):
    d=stamp(x["period_start_date"]);v=stamp(x["realtime_start_date"]);assert d<=v
    if max(d,v)>=stamp("2022"):continue
    try:c=float(x["DCOILBRENTEU"])
    except ValueError:continue
    if np.isfinite(c) and c>0:D.setdefault(v+2*DAY,[]).append((d,c))
keys=np.array(sorted(D))
def shape(u):
    r=np.diff(np.r_[0,u]);n=np.sign(r);s=n[n!=0]
    return np.array([max(0,max(u)),min(0,min(u)),np.mean(r>0),int(sum(s[1:]*s[:-1]<0))/max(1,len(r)-1)])
def take(o,D):
    A=[];on=[]
    for O in o:
        k=np.searchsorted(keys,O,side="right")-1
        if k<1 or O-keys[k]>DAY:
            A.append(np.zeros(11));on.append(False);continue
        a,b=keys[k-1],keys[k];assert a<b<=O
        last=max(D[a])[1];v=np.array([p for k,p in sorted(D[b])]);u=np.log(v/last)
        vv=np.r_[u[:-1][::-1],u[-1]]
        A.append(np.r_[len(u)/10,(O-b)/DAY,u[-1],shape(u),shape(vv)]);on.append(True)
    return np.array(A),np.array(on)
o=t-DAY
A,ok=take(o,D)
j=np.flatnonzero(ok)[0]
DD={k:(v if k<=o[j] else [(d,p*5) for d,p in v]) for k,v in D.items()}
np.testing.assert_equal(A[j:j+1],take(o[j:j+1],DD)[0])
year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
arms={"TWIN":q.copy()};counts={}
for k,M in {"calendar":A[:,:2],"endpoint":A[:,:3],"shape":A[:,:7],"reversed":np.c_[A[:,:3],A[:,7:]]}.items():
    W=q.copy()
    for yr in range(2017,2022):
        ev=ok&(year==yr);tr=ok&(t<stamp(str(yr))-20*DAY)
        counts[yr]=[int(sum(tr)),int(sum(ev))]
        if tr.sum()>=60 and ev.any():W[ev]=fit(M,q,y,tr,ev)
    assert np.array_equal(W[~ok],q[~ok])
    arms[k]=W
orig=(q>p)==y;mo=t.astype("datetime64[s]").astype("datetime64[M]")
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
boot=[np.concatenate([groups[i] for i in rng.integers(len(groups),size=len(groups))]) for _ in range(1000)]
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
B=(arms["endpoint"]>p)==y;Q={}
for k,w in arms.items():
    h=(w>p)==y
    Q[k]=dict(ba=ba(h,y),brier=float(np.square(w-y).mean()),repairs=int(sum(h&~orig)),harms=int(sum(orig&~h)),
         ci_pp=(100*np.quantile([ba(h[x],y[x])-ba(orig[x],y[x]) for x in boot],[.025,.975])).tolist(),
         ci_vs_endpoint_pp=(100*np.quantile([ba(h[x],y[x])-ba(B[x],y[x]) for x in boot],[.025,.975])).tolist())
print(json.dumps(dict(n=len(y),eligible=int(sum(ok)),altered_shapes=int(np.any(A[:,3:7]!=A[:,7:],axis=1).sum()),batches=len(D),counts=counts,pins=pins,scores=Q),indent=2))
