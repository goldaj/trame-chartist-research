from pathlib import Path
from hashlib import sha256
import sys
pins=['72d40d5b555e6190be371ab63d31d344b9c07c64c0661ed3d3f643aadc4f097f','50535cd1e8075bdc0980d397cee3add6daa63640947ef96e0eef35dffa9fc5ac']
for p0,sha in zip(sys.argv[3:5],pins):
    assert sha256(Path(p0).read_bytes()).hexdigest()==sha
source=Path(sys.argv[3]).read_text()
exec(compile(source.split('\nR={}; book=',1)[0],sys.argv[3],'exec'))
gs=Path(sys.argv[4]).read_text()
exec(compile(gs.split('\nout={}',1)[0],sys.argv[4],'exec'))
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
def rwindow(book,t0):
    tt=t0-M*np.arange(12,0,-1)
    assert tt[-1]==t0-M and tt[0]==t0-H
    row=np.array([book.get(int(k),np.nan) for k in tt]).reshape(6,2).sum(1)
    return row
base_book={m:1.0 for m in range(0,20*M,M)}
np.testing.assert_equal(rwindow(base_book,15*M),rwindow({**base_book,15*M:1e90,16*M:1e100},15*M))
book={}
for yr in range(2017,2022):book.update(bank(yr))
X=np.asarray([rwindow(book,k) for k in o])
finite=np.isfinite(X).all(1)
tr=(t<1577836800)&finite
assert sum(tr)>21000
flat=np.abs(X[tr]).ravel()
cutoff=np.median(flat[flat>0])
Z=np.sign(np.where(finite[:,None],X,0.)).astype(int)*(1+(np.abs(X)>cutoff))
codes={}
for mode in range(3):
    sig=np.zeros(len(o),dtype=int);age=sig.copy();bad=np.zeros(len(o),dtype=bool)
    false=bad.copy()
    for i in np.flatnonzero(finite):
        w=tuple(int(x) for x in Z[i])
        r=certificate(mode,w)
        if r and r[0]<6:
            age[i],sig[i]=r
            bad[i]=not legal(mode,w)
            false[i]=sign(sum(w))!=sig[i]
            assert not false[i] or bad[i]
    codes[mode]=(sig,age,bad,false)
out=dict(train=int(sum(tr)),cutoff_bps=float(1e4*cutoff),years={})
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m];y=j['y'][m].astype(bool); p=j['prior'][m];q=j['cut'][m]
    S={'CUT':np.zeros(len(obs))}
    D={}
    for mode,(s,a,b,f) in codes.items():
        name=['free','no_repeat_symbol','no_repeat_sign'][mode]
        S[name]=s[m]
        D[name]=dict(emitted=int(sum(m&(s!=0))),age_hist={str(k):int(sum(m&(a==k))) for k in range(1,6)},
                     violated_later=int(sum(m&b)),false_code_sign=int(sum(m&f)),
                     novel=int(sum(m&(s!=0)&(codes[0][0]==0))))
    out['years'][yr]=dict(qualified=int(sum(m&finite)),tokens=D,scores=measure(obs,y,p,q,S))
print(json.dumps(out,indent=2))
