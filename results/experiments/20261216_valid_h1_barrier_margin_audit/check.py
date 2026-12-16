from pathlib import Path
from hashlib import sha1
import json,numpy as np,sys
source,loader=sys.argv[1:]
b=Path(source).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="3e99cbe5be5300b7d5a78c51104079e0eef7ddb5"
s=b.decode();stop="out={}\nfor yr";assert stop in s
sys.argv=[source,loader];ns={"__name__":"__frozen__"};exec(compile(s[:s.index(stop)],source,"exec"),ns)
t,y,thr,test,ready,z,arms=[ns[k] for k in ["t","y","thr","test","ready","z","arms"]]
out={}
for year in ("2020","2021"):
 sel=test&ready&(z>=3)&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(year))
 yy=y[sel]; cut=thr[sel]
 u=arms["unordered_expand"][sel];o=arms["ordered_expand"][sel];r=arms["reverse_expand"][sel]
 w=np.abs(u-cut);change=np.abs(o-u);dist=np.abs(o-cut)
 assert np.all((o>cut)==(u>cut))
 effects=[np.square(a-yy) for a in [arms["cut"][sel],u,o,r]]
 mo=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([mo==m for m in np.unique(mo)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 f=lambda d:(M@d)[I].sum(1)/(M@np.ones(len(yy)))[I].sum(1)
 ratios=change[w>0]/w[w>0]
 D=lambda a:float(np.median(a))
 out[year]=dict(n=len(yy), median_margin=D(w),median_change=D(change),ratio_median=D(ratios),ratio_p95=float(np.quantile(ratios,.95)),
  zero_margin=int((w==0).sum()),closer=int((dist<w).sum()),farther=int((dist>w).sum()),equal=int((dist==w).sum()),
  changed_by_offset={str(q):int(((o>cut+q)!=(u>cut+q)).sum()) for q in [-.01,-.005,0,.005,.01]},
  brier=dict(zip(["cut","unordered","ordered","reverse"],[float(e.mean()) for e in effects])),
  ordered_vs_unordered_ci=np.quantile(f(effects[2]-effects[1]),[.025,.975]).tolist(),
  ordered_vs_reverse_ci=np.quantile(f(effects[2]-effects[3]),[.025,.975]).tolist())
print(json.dumps(out,indent=2))
