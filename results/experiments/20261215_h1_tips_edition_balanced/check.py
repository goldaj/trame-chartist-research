from pathlib import Path
import hashlib,sys
source=Path(sys.argv.pop(1));raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='fb6ff8a4de176ae1ff5b3d6759b48d19e50a6d2684e916aee958e08f8ea1440b'
s=raw.decode().replace('2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546').replace('o=t-D','o=t-3600').replace("j['additive']","j['cut']").replace('o%D==0','o%3600==0').replace("'TWIN':base","'CUT':base").replace('assert tr.sum()>650','assert tr.sum()>17000').replace('t=o-7*D','t=(o//D)*D-7*D')
i=s.index('Z=StandardScaler')
j=s.index("for yr in (2019",i)
s=s[:i]+"""
def weights(d):
    _,g,n=np.unique(d,return_inverse=True,return_counts=True)
    w=(len(d)/len(n))/n[g]
    assert np.allclose(np.bincount(g,weights=w),len(d)/len(n))
    assert np.isclose(w.sum(),len(d))
    return w,n
w,n=weights(X[tr,-1])
XX=X.copy();XX[~tr,-1]+=1e6
np.testing.assert_equal(w,weights(XX[tr,-1])[0])
A={'CUT':base}
for n0,cols in [('bag',range(11)),('word',range(15)),('matched',[*range(11),*range(15,19)])]:
  for label,H in [('hour',np.ones_like(w)),('edition',w)]:
    z=X[:,cols];z=StandardScaler().fit(z[tr],sample_weight=H).transform(z)
    f=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(z[tr],y[tr],sample_weight=H)
    q=base.copy();a0=f.predict_proba(z[ok])[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a0,1e-9,1-1e-9))-logit(y[tr].mean())))
    A[n0+'_'+label]=q
O={'train':int(sum(tr)),'editions':int(len(n)),'hours_per_edition':[int(n.min()),float(np.median(n)),int(n.max())]}
"""+s[j:]
exec(compile(s,str(source),'exec'))
