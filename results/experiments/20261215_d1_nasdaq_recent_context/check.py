from pathlib import Path
import sys
import hashlib
src,archive=map(Path,sys.argv[1:3])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
PIN_NASDAQ="8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f"
assert hashlib.sha256(archive.read_bytes()).hexdigest()==PIN_NASDAQ
from openpyxl import load_workbook
from datetime import datetime
import numpy as np
with archive.open('rb') as h:
    rr=load_workbook(h,read_only=True,data_only=True)['History'].iter_rows(values_only=True)
    assert next(rr)[:2]==('Trade Date','Index Value')
    M=sorted((d.date().isoformat(),x) for d,x,*_ in rr if isinstance(d,datetime) and d.year<2022 and x>0)
ND=np.array([d for d,x in M],dtype='datetime64[D]');NV=np.log([x for d,x in M])
assert len(ND)==4530 and np.all(np.diff(ND)>np.timedelta64(0,'D'))
s=src.read_text()
a=s.index('def gather');b=s.index('    f=Path("daily39')
s=s[:a]+'''def gather(s,x,o):
    h=o[:,None]+tr.DAY*np.arange(-7,1)
    j=np.minimum(np.searchsorted(s,h),len(s)-1)
    return x[j],(s[j]==h).all(1)
def main():
    demo=np.array(['2021-08-13','2021-08-16'],dtype='datetime64[D]')
    assert demo[np.searchsorted(demo,np.datetime64('2021-08-16'),side='left')-1]==np.datetime64('2021-08-13')
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    C=np.log(A[:,:,3]);r=np.diff(C,axis=1)
    f=np.c_[r[:,-1],r[:,-3:].sum(1),r.sum(1),abs(r).sum(1)]
    day=anchor.astype('datetime64[s]').astype('datetime64[D]')
    n=np.searchsorted(ND,day,side='left')-1;ok&=n>=12
    j=np.maximum(n,12)
    assert np.all(ND[j[ok]]<day[ok])
    for k in np.flatnonzero(ok)[::39]:
        b=np.searchsorted(ND,day[k],side='left')
        assert b==j[k]+1 and np.all(np.arange(j[k]-12,j[k]+1)<b)
    def market(i):
        d=np.diff(NV[i[:,None]-np.arange(7,-1,-1)],axis=1)
        return np.c_[d[:,-1],d[:,-3:].sum(1),d.sum(1),abs(d).sum(1)]
    G=np.c_[f,(day-ND[j]).astype(int)]
    F=dict(age=G,market=np.c_[G,market(j)],rolled=np.c_[G,market(j-5)])
'''+s[b:]
a=s.index('             crossed=int');b=s.index('scores=scr)',a)
s=s[:a]+"             median_age=float(np.median(G[ev,-1])),max_age=int(np.max(G[ev,-1])),"+s[b:]
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_rolled=ci(h,H['rolled']),ci_age=ci(h,H['age'])")
needle="w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w"
assert s.count(needle)==1
s=s.replace(needle,"""ft=f[train];z=(f-ft.mean(0))/np.maximum(ft.std(0),1e-12)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w""")
s=s.replace("source_pin=PIN,baseline_pin=REF","source_pin=PIN,baseline_pin=REF,market_pin=PIN_NASDAQ")
exec(compile(s,str(src),'exec'))
