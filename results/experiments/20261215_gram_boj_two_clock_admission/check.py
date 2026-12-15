from pathlib import Path
import hashlib,csv,io,sys,json
import numpy as np
p=Path(sys.argv[1]);raw=p.read_bytes()
PIN="2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b"
assert hashlib.sha256(raw).hexdigest()==PIN
H=3600;DAY=24*H
f={"H1":("exotic54/private_predictions.npz","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",H,43800),
   "D1":("daily39/private_predictions.npz","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383",DAY,1826)}
s=raw.decode();i=s.index("SERIES_CODE,")
D={k:set() for k in ("FXERD01","FXERD04")}
for z in csv.DictReader(io.StringIO(s[i:])):
    k=z["SERIES_CODE"];d=z["SURVEY_DATES"];v=z["VALUES"]
    assert k in D and d<"20220101" and len(d)==8
    if v=="null":continue
    D[k].add(int(np.datetime64(d[:4]+"-"+d[4:6]+"-"+d[6:],"s").astype(int)))
T=np.array(sorted(D["FXERD01"]&D["FXERD04"]))
assert len(T)==2937
def choose(O,T,g):
    j=np.searchsorted(T+g,O,side="right")-1
    v=T[np.maximum(j,0)]
    m=(j>=0)&((O-v)//DAY<=7)
    assert np.all(v[m]+g<=O[m])
    return np.where(m,v,-1)
def example():
    o=np.array([0,8*H,DAY,2*DAY,-DAY])
    values=np.array([-2*DAY,0,3*DAY])
    np.testing.assert_equal(choose(o,values,8*H),[-2*DAY,0,0,0,-2*DAY])
    np.testing.assert_equal(choose(o,values,2*DAY),[-2*DAY,-2*DAY,-2*DAY,0,-1])
example()
R={}
for label,(file,pin,H0,n) in f.items():
    p=Path(file);assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p) as z:t=z["t"]
    assert len(t)==n and max(t)<1640995200
    O=t-H0
    A=choose(O,T,0);B=choose(O,T,8*H);C=choose(O,T,2*DAY)
    keep=(A==B)&(B==C)
    j=O[len(O)//2];S=choose(np.array([j]),T[T+2*DAY<=j],2*DAY)
    np.testing.assert_equal(S,choose(np.array([j]),T,2*DAY))
    def diff(a,b):
        d=a!=b
        return dict(n=int(sum(d)),unique_new_days=int(len(set(a[d])-{-1})),days_by_weekday=np.bincount(((O[d]//DAY+3)%7),minlength=7).tolist())
    R[label]=dict(n=n,hour_lower_bound=diff(A,B),lower_bound_vs_safe=diff(B,C),naive_vs_safe=diff(A,C),
       same_all=int(sum(keep)),safe_admitted=int(sum(C>=0)))
print(json.dumps(dict(source=PIN,results=R),indent=2))
