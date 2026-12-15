from pathlib import Path
import sys
src=Path(sys.argv[3]).read_text()
assert '\nR={}; book=' in src
exec(compile(src.split('\nR={}; book=',1)[0],sys.argv[3],'exec'))
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
def rwindow(book,t):
    tt=t-M*np.arange(12,0,-1)
    assert tt[-1]==t-M and tt[0]==t-H
    return [book.get(int(k),np.nan) for k in tt]
def enc(x,c):
    c=np.asarray(c);lo=np.r_[0.,c[:-1]];hi=c
    v=np.abs(x);z=np.searchsorted(c,v,side='left')
    ok=(z<3).all(1)&np.isfinite(x).all(1)
    idx=np.minimum(z,2)
    a=np.where(x>0,lo[idx],np.where(x<0,-hi[idx],0)).sum(1)
    b=np.where(x>0,hi[idx],np.where(x<0,-lo[idx],0)).sum(1)
    tot=x.sum(1)
    assert np.all(a[ok]<=tot[ok]+1e-12) and np.all(b[ok]>=tot[ok]-1e-12)
    gate=ok&((a>1e-12)|(b< -1e-12))
    result=np.where(ok,np.sign(tot),0)
    ratio=np.divide(abs(tot),v.sum(1),out=np.zeros(len(tot)),where=v.sum(1)>0)
    cert=gate*result
    return ok,result,ratio,cert
test=np.array([[.9,.9,.9,.9,-.85],[.9,.9,.9,.9,-4]])
ok,_,_,cert=enc(test,[1,2,3]);assert ok.tolist()==[True,False] and not np.any(cert)
base_book={m:1.0 for m in range(0,20*M,M)}
assert rwindow(base_book,15*M)==rwindow({**base_book,15*M:1e90,16*M:1e100},15*M)
book={}
for yr in range(2017,2022):book.update(bank(yr))
X=np.asarray([rwindow(book,k) for k in o])
finite=np.isfinite(X).all(1)
tr=(t<1577836800)&finite
assert sum(tr)>21000
flat=np.abs(X[tr]).ravel()
c=np.quantile(flat[flat>0],[1/3,2/3,.995])
assert np.all(np.diff(c)>0)
ok,s,coh,cert=enc(X,c)
m=tr&ok&(s!=0)
r=np.sort(coh[m])
n=int(sum(tr&(cert!=0)));assert 0<n<len(r)
th=float((r[-n]+r[-n-1])/2)
matched=np.where((coh>=th)&ok,s,0)
assert abs(int(sum(tr&(matched!=0)))-n)<=50
out=dict(train=dict(rows=int(sum(tr)),bounds_bps=(c*1e4).tolist(),cover=int(sum(tr&ok)),cert=n,relative_threshold=th,
    matched=int(sum(tr&(matched!=0)))),years={})
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m];y=j['y'][m].astype(bool); p=j['prior'][m];q=j['cut'][m]
    S={'CUT':np.zeros(len(obs)),'cert':cert[m],'relative':matched[m],'raw':s[m]}
    both=(cert[m]!=0)&(matched[m]!=0)
    assert np.all(S['cert'][both]==S['relative'][both])
    out['years'][yr]=dict(qualified=int(sum(m&finite)),cap_ok=int(sum(m&ok)),activations={k:int(sum(v!=0)) for k,v in S.items()},
                         certified_vs_relative=int(sum((S['cert']!=0)!=(S['relative']!=0))),
                         score=measure(obs,y,p,q,S))
print(json.dumps(out,indent=2))
