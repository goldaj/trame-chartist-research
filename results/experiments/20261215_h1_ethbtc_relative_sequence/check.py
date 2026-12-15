from pathlib import Path
import csv,hashlib,io,json,sys,zipfile
import numpy as np
from research.token_grammar.triscope import fit
C,B=map(Path,sys.argv[1:3])
H=3600;END=1640995200;CUT=1609459200
pins={};bad={}
def feed(root,sym):
    D={}
    for yr in (2020,2021):
        for m in range(1,13):
            f=root/f"{sym}-1h-{yr}-{m:02}.zip"
            b=f.read_bytes();p=Path(str(f)+".CHECKSUM").read_text().split()[0].lower()
            assert hashlib.sha256(b).hexdigest()==p;pins[f.name]=p
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                names=[n for n in z.namelist() if n.endswith(".csv")];assert len(names)==1
                for r in csv.reader(io.StringIO(z.read(names[0]).decode())):
                    if r[0].lower() in ("open_time","opentime"):continue
                    a,e=int(r[0]),int(r[6]);c=float(r[4])
                    if a%(H*1000)!=0 or e-a!=H*1000-1 or c<=0:
                        bad[sym]=bad.get(sym,0)+1;continue
                    u=(e+1)//1000
                    if u>=END:continue
                    assert u not in D;D[u]=c
    return D
d=feed(C,"BTCUSDT");e=feed(B,"ETHBTC")
P=Path("exotic54/private_predictions.npz");fp="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(P.read_bytes()).hexdigest()==fp
t,y,p,q=[np.load(P)[k] for k in ("t","y","prior","cut")]
o=t-H;assert len(t)==43800 and t.max()<END
def take(o,d,e):
    V=[]
    for O in o:
        k=O-H*np.arange(13,0,-1)
        if not all(j in d and j in e for j in k):V.append(np.full(24,np.nan));continue
        V.append(np.r_[np.diff(np.log([d[z] for z in k])),np.diff(np.log([e[z] for z in k]))])
    return np.asarray(V)
F=take(o,d,e);good=np.isfinite(F[:,0]);tr=good&(t<CUT);L=np.nan_to_num(F);a,b=L[:,:12],L[:,12:]
j=np.flatnonzero(good)[0];e0={k:v if k<o[j] else 5*v for k,v in e.items()}
np.testing.assert_equal(take(o[j:j+1],d,e0)[0],F[j])
W=e.copy();del W[o[j]-H];assert not np.isfinite(take(o[j:j+1],d,W)).any()
def own(x):return np.c_[x[:,-1],x[:,-3:].sum(1),x.sum(1),x.std(1)]
def relate(a,b):return np.c_[np.mean((a<0)&(b>0),axis=1),np.mean((a>0)&(b<0),axis=1)]
U=own(a);V=np.c_[U,own(b)]
scores={"CUT":q};assert 8000<tr.sum()<9000
for k,M in {"btc":U,"both":V,"order":np.c_[V,relate(a,b)],"rotation":np.c_[V,relate(a,np.roll(b,3,axis=1))]}.items():
    P=q.copy();P[good]=fit(M,q,y,tr,good);scores[k]=P
out={}
for lbl,lo,hi in [("S1","2021-01-01","2021-07-01"),("S2","2021-07-01","2022-01-01")]:
    m=(o>=int(np.datetime64(lo,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    Y=y[m];base=(q[m]>p[m])==Y
    _,g=np.unique(o[m]//(7*86400),return_inverse=True)
    D0=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
    rng=np.random.default_rng(20261215);ix=rng.integers(len(D0),size=(2000,len(D0)));z=D0[ix].sum(1)
    Q={}
    for k,W in scores.items():
        w=W[m];h=(w>p[m])==Y;v=h.astype(int)-base.astype(int)
        N=np.c_[np.bincount(g,weights=v*Y),np.bincount(g,weights=v*~Y)]
        d=100*(N[ix].sum(1)/z).mean(1)
        Q[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),brier=float(np.square(w-Y).mean()),
                  repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(d,[.025,.975]).tolist())
    out[lbl]=dict(n=int(sum(m)),eligible=int(sum(good&m)),scores=Q)
print(json.dumps(dict(n_train=int(sum(tr)),cut_pin=fp,pins=pins,rejected=bad,results=out),indent=2))
