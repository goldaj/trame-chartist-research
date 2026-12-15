from pathlib import Path
from hashlib import sha256
import sys
pins=['fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609',
      '6158fe061129ad2054d7eedc92fa219d77f36dc8664ea1baca4c8ea9a0518d8b',
      '8ff49e9b56d418dd7512d191a9d48a3f8419c5b28aef458be0b8863f95b7d002']
for loc,pin in zip(sys.argv[3:6],pins):
    assert sha256(Path(loc).read_bytes()).hexdigest()==pin
parent_source=Path(sys.argv[5]).read_text()
assert '\ndef bridge(C):' in parent_source and '\nout=dict(train=' in parent_source
# Share only the frozen cohort, features, training permutation and scoring code.
exec(compile(parent_source.split('\ndef bridge(C):',1)[0],sys.argv[5],'exec'))
exec(compile('def compare(m):'+parent_source.split('\ndef compare(m):',1)[1].split('\nout=dict(train=',1)[0],sys.argv[5],'exec'))
def bridge(cc):
    return np.asarray([(1+sum(Y&(cc==k)))/(2+sum(cc==k)) for k in (-1,0,1)])
sc=StandardScaler().fit(X[tr]);S=sc.transform(X)
J=2*(C[tr]+1)+Y.astype(int)
P0=2*(C0+1)+Y.astype(int)
cnt=np.bincount(J,minlength=6)
np.testing.assert_equal(cnt,np.bincount(P0,minlength=6))
if cnt.min()<24:
    print(json.dumps(dict(train=int(sum(tr)),joint_classes=cnt.tolist(),status="insufficient_support")))
    raise SystemExit
spec=[('binary',Y),('bridge',C[tr]),('joint',J),('shuffled_joint',P0)]
arms={'TWIN':base}
out=dict(train=int(sum(tr)),joint_classes=cnt.tolist(),years={})
aux={yr:{} for yr in (2020,2021)}
YE=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for name,Z in spec:
    mo=fit(Z)
    pp=mo.predict_proba(S[ok]);q=base.copy()
    if name=='binary':
        assert np.array_equal(mo.classes_,[False,True]);prob=pp[:,1]
        pc=None
    elif name=='bridge':
        assert np.array_equal(mo.classes_,[-1,0,1]);prob=pp@bridge(C[tr]);pc=pp
    else:
        assert np.array_equal(mo.classes_,np.arange(6))
        prob=pp[:,1::2].sum(1);pc=pp.reshape(-1,3,2).sum(2)
    q[ok]=expit(logit(np.clip(base[ok],1e-9,1-1e-9))+.25*(logit(np.clip(prob,1e-9,1-1e-9))-logit(Y.mean())))
    for yr in aux:
        mm=(YE==yr)[ok]
        aux[yr][name]=dict(direction_brier=float(np.mean((prob[mm]-y[ok][mm])**2)),
                            crossing_logloss=None if pc is None else float(log_loss(C[ok][mm],pc[mm],labels=[-1,0,1])))
    arms[name]=q
for yr in (2020,2021):
    m=YE==yr
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),scores=compare(m),aux=aux[yr])
print(json.dumps(out,indent=2))
