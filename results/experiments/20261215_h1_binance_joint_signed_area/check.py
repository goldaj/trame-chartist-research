from pathlib import Path
import sys
import hashlib
src,mp,*dirs=map(Path,sys.argv[1:])
pins=['c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03',
      'c4a4fd3a75f3fba36751b1b131e1627792dd9a9f574a46934a73abc2bb104cb5']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,mp)]==pins
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def archive():
    import csv,zipfile,io
    p={};bad={};seen=set()
    lines=[x.split() for x in mp.read_text().splitlines()]
    assert len(lines)==48
    for sha,n in lines:
        paths=[d/n for d in dirs if (d/n).is_file() and (d/(n+'.CHECKSUM')).is_file()]
        assert paths, n
        src0=paths[0];assert hashlib.sha256(src0.read_bytes()).hexdigest()==sha
        assert (src0.parent/(n+'.CHECKSUM')).read_text().split()[0]==sha
        symbol,_,yr,mo=n.removesuffix('.zip').split('-')
        start=np.datetime64(yr+'-'+mo,'M');lo=int(start.astype('datetime64[s]').astype(int))*1000
        hi=int((start+np.timedelta64(1,'M')).astype('datetime64[s]').astype(int))*1000
        z=p.setdefault(symbol,{})
        with zipfile.ZipFile(src0) as f:
            names=f.namelist();assert len(names)==1
            r=csv.reader(io.TextIOWrapper(f.open(names[0]),encoding='ascii'))
            for row in r:
                op=int(row[0]);cl=int(row[6])
                assert lo<=op<hi and op%3600000==0 and (symbol,op) not in seen
                seen.add((symbol,op))
                if cl!=op+3599999:
                    bad.setdefault(symbol,{}).setdefault(yr+'-'+mo,0)
                    bad[symbol][yr+'-'+mo]+=1
                    continue
                t=(cl+1)//1000
                if t<tr.END:
                    u=float(row[4]);assert np.isfinite(u) and u>0 and t not in z
                    z[t]=u
    assert set(p)=={'BTCUSDT','ETHUSDT'}
    dates=np.array(sorted(set(p['BTCUSDT'])&set(p['ETHUSDT'])))
    return dates,np.log([[p['BTCUSDT'][d],p['ETHUSDT'][d]] for d in dates]),bad

def feat(X):
    r=np.diff(X,axis=1);x,y=r[:,:,0],r[:,:,1]
    d1=np.abs(x).sum(1);d2=np.abs(y).sum(1)
    def sig(a,b):
        u=np.cumsum(a,axis=1)-a;v=np.cumsum(b,axis=1)-b
        return (u*b-v*a).sum(1)/np.maximum(np.abs(a).sum(1)*np.abs(b).sum(1),1e-12)
    def three(a,b):return np.c_[sig(a,b),sig(a[:,:12],b[:,:12]),sig(a[:,12:],b[:,12:])]
    a=x-x.mean(1,keepdims=True);b=y-y.mean(1,keepdims=True)
    cov=(a*b).mean(1)/np.maximum(a.std(1)*b.std(1),1e-12)
    core=np.c_[x[:,-1],y[:,-1],x.sum(1),y.sum(1),d1,d2,cov]
    Q=three(x,y);np.testing.assert_allclose(Q,-three(y,x),atol=1e-16,rtol=0)
    return dict(common=core,oriented=np.c_[core,Q],unsigned=np.c_[core,abs(Q)],shift=np.c_[core,three(x,np.roll(y,12,axis=1))])

def main():
'''+s[b:]
a=s.index("    s,x=read");b=s.index("    R={}",a)
s=s[:a]+'''    s,x,irregular=archive()
    o=t-H;h=o[:,None]+H*np.arange(-24,1)
    j=np.minimum(np.searchsorted(s,h),len(s)-1)
    A=x[j];ok=(s[j]==h).all(1)
    for i in np.flatnonzero(ok)[::729]:
        end=np.searchsorted(s,o[i],side='right')
        assert np.all(j[i]<end) and not (s[np.minimum(j[i],end-2)]==h[i]).all()
        np.testing.assert_equal(A[i],x[:end][j[i]])
    F=feat(A)
'''+s[b:]
s=s.replace("for yr in (2020,2021):\n        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]",
"""for yr,lo0,hi0 in (('2020H2','2020-07-01','2021-01-01'),('2021','2021-01-01','2022-01-01')):
        lo,hi=[int(np.datetime64(v,'s').astype(int)) for v in (lo0,hi0)]""")
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_shift=ci(h,M['shift']),ci_unsigned=ci(h,M['unsigned'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))",
            "different=int(sum(np.any(abs(F['oriented'][E,7:]-F['shift'][E,7:])>1e-12,axis=1)))")
s=s.replace("dict(pins=PINS,results=R)","dict(pins=pins+[PINS[1]],matched_archive_closes=len(s),irregular_omitted=irregular,results=R)")
exec(compile(s,str(src),'exec'))
