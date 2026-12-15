import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='77edf5b8d1c4d6fe1f808f6ac9c91d60ba6dde65b9c43947930b4304e6235e60'
exec(compile(raw.decode().split('\nO={',1)[0],str(src),'exec'))
original=datasets.copy();rng=np.random.default_rng(20261215);perms=[]
for _ in range(64):
    for n,(tr,ok,t0,o0,Y,Z) in original.items():
        if n=='BTC':continue
        L=Y.copy();Y0=o0.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
        for h in (2017,2018,2019):
            ix=np.flatnonzero(tr&(Y0==h))
            assert len(ix)>200
            L[ix]=np.roll(Y[ix],rng.integers(1,len(ix)))
            assert L[ix].sum()==Y[ix].sum()
        np.testing.assert_equal(L[~tr],Y[~tr])
        datasets[n]=(tr,ok,t0,o0,L,Z)
    zz=fit(list(datasets),list(range(11)),X[J])
    q=expit(logit(np.clip(b,1e-9,1-1e-9))+.25*logit(np.clip(zz,1e-9,1-1e-9)))
    perms.append(q)
O={}
r=np.asarray(perms)
for yr in (2020,2021):
    m=years==yr;Y=y[J][m];w=np.where(Y,.5/sum(Y),.5/sum(~Y));assert np.isclose(w.sum(),1)
    Q=(r[:,m]>p[m])==Y;a=(A['pooled_word_overlay'][m]>p[m])==Y
    B=(b[m]>p[m])==Y
    ref=(A['own_word_overlay'][m]>p[m])==Y
    D=Q@w;u=float(a@w)
    mask=~(B|ref);R=(Q&mask)@w;v=float((a&mask)@w)
    O[yr]=dict(n=int(sum(m)),twin=float(w@B),own_word=float(w@ref),true_pool=u,
       true_fix=int(sum(a&~B)),true_harm=int(sum(~a&B)),permuted_ba=np.quantile(D,[0,.025,.5,.975,1]).tolist(),
       permuted_direct_ge=int(sum(D>=u-1e-14)),true_oracle_gain=v,permuted_oracle_gain=np.quantile(R,[0,.025,.5,.975,1]).tolist(),
       permuted_oracle_ge=int(sum(R>=v-1e-14)))
print(json.dumps(O,indent=2))
