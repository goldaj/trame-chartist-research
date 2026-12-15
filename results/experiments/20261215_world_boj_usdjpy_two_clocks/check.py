import hashlib,json,sys,csv,io
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
p,src=map(Path,sys.argv[1:3])
raw=p.read_bytes()
pins=["2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b","a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"]
assert [hashlib.sha256(z).hexdigest() for z in (raw,src.read_bytes())]==pins
s=raw.decode();i=s.index("SERIES_CODE,")
D={k:{} for k in ("FXERD01","FXERD04")};null={k:0 for k in D}
for r in csv.DictReader(io.StringIO(s[i:])):
    k=r["SERIES_CODE"];d=r["SURVEY_DATES"];v=r["VALUES"]
    assert k in D and "9:00" in r["NAME_OF_TIME_SERIES"] if k=="FXERD01" else "17:00" in r["NAME_OF_TIME_SERIES"]
    assert r["UNIT"]=="Yen per U.S. Dollar" and r["FREQUENCY"]=="DAILY" and len(d)==8 and "20100101"<=d<"20220101"
    if v=="null":null[k]+=1;continue
    a=float(v);assert np.isfinite(a) and a>0 and d not in D[k]
    D[k][d]=a
days=sorted(D["FXERD01"].keys()&D["FXERD04"].keys())
t=np.array([v[:4]+"-"+v[4:6]+"-"+v[6:] for v in days],dtype="datetime64[D]")
d0,d1=[np.log([D[k][d] for d in days]) for k in D]
dr=d1-d0;gaps=np.diff(t).astype(int);j=np.arange(10,len(t)-1)
j=j[np.all(gaps[j[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
o=t[j];T=t[j+1];tr=T<np.datetime64("2019");assert T.max()<np.datetime64("2022")
s=src.read_text();i=s.index("def process");k=s.index("def score")
res={}
for tag,V,lag in (("9_JST",d0,1),("17_JST",d1,0)):
    stamps=t[j].astype("datetime64[h]").astype(int)+(0 if lag else 8)
    intratime=t[j-lag].astype("datetime64[h]").astype(int)+8
    assert np.all(intratime<=stamps)
    r=np.diff(V);R=r[j[:,None]-np.arange(10,0,-1)];Y=r[j]>0
    z=dict(np=np,minimize=minimize,expit=expit,y=Y)
    exec(compile(s[i:k],str(src),"exec"),z)
    A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];W=R[:,-8:]
    c=np.sign(W).astype(int)*(1+(np.abs(W)>np.median(np.abs(W[tr]))))
    F=np.array([z["process"](x)[0][0] for x in c.tolist()])
    ctx=dr[j-lag];older=dr[j-lag-1]
    pred={k:z["fit"](f,tr) for k,f in dict(base=A,strict=np.c_[A,F],day_context=np.c_[A,ctx],day_older=np.c_[A,older]).items()}
    pred["constant"]=np.full(len(Y),.5)
    L={}
    for label,lo in [("2019_21","2019"),("2021","2021")]:
        m=o>=np.datetime64(lo);y=Y[m];B=(pred["base"][m]>.5)==y
        _,gg=np.unique(o[m].astype("datetime64[M]"),return_inverse=True)
        M=np.c_[np.bincount(gg,weights=y),np.bincount(gg,weights=~y)]
        rg=np.random.default_rng(20261215);J=rg.integers(len(M),size=(1200,len(M)));Q=M[J].sum(1)
        res0={}
        for name,P in pred.items():
            w=P[m];c=(w>.5)==y;v=c.astype(int)-B.astype(int)
            U=np.c_[np.bincount(gg,weights=v*y),np.bincount(gg,weights=v*~y)]
            delta=100*(U[J].sum(1)/Q).mean(1)
            res0[name]=dict(ba=float((c[y].mean()+c[~y].mean())/2),brier=float(np.square(w-y).mean()),repair=int(sum(c&~B)),harm=int(sum(~c&B)),
               ci_pp=np.quantile(delta,[.025,.975]).tolist())
        L[label]=dict(n=int(sum(m)),scores=res0)
    res[tag]=L
print(json.dumps(dict(pins=pins,daily_common=len(t),omitted_null=null,train=int(sum(tr)),results=res),indent=2))
