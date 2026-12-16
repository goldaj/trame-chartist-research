from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="d499539036a4267e92ddef94a27efc33406f8b64"
code=p.decode()
start=code.rindex(" result[year]=")
code=code[:start]+''' q=np.where(A&C,(a[sel]+b[sel])/2,p[sel])
 assert np.array_equal(q>th[sel],ref^(A&C))
 delta=((q>th[sel])==yy).astype(int)-(~wrong).astype(int)
 de=(p[sel]-yy)**2-(q-yy)**2
 m=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([m==k for k in np.unique(m)],dtype=np.int64)
 assert len(M)==12
 sample=np.random.default_rng(20261216).integers(12,size=(8192,12))
 agg=lambda z:z[sample].sum(1)
 dba=50*(agg(M@(delta*yy))/agg(M@yy)+agg(M@(delta*~yy))/agg(M@~yy))
 dbr=agg(M@de)/agg(M.sum(1))
 half=t[sel]<ep(f"{year}-07-01")
 mb=M@delta
 result[year]=dict(gain_BA=ba((q>th[sel])==yy)-ba(~wrong),gain_BA_CI=np.quantile(dba,[.025,.975]).tolist(),
                   gain_Brier=float(de.mean()),gain_Brier_CI=np.quantile(dbr,[.025,.975]).tolist(),
                   semester_BA=[50*float(delta[h&yy].mean()+delta[h&~yy].mean()) for h in (half,~half)],
                   months_positive=int((mb>0).sum()),months_null=int((mb==0).sum()),months_negative=int((mb<0).sum()))
print(json.dumps(result,indent=2))
'''
exec(compile(code,"<pinned_exact_overlap>","exec"),{"__name__":"__main__"})
