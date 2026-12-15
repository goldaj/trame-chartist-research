import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3d0598dfba87999297c4691ef84b8976f9fc1f2b159e4c9fabc33dd962002dbf'
s=raw.decode()
i=s.index('S=read(');j=s.index('K=np.array',i)
s=s[:i]+"""
from datetime import datetime
def real(path):
    f=Path(path);assert hashlib.sha256(f.read_bytes()).hexdigest()=='9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c'
    z={}
    with f.open() as inp:
        rr=csv.DictReader(inp);assert rr.fieldnames==['Date','5 YR','7 YR','10 YR','20 YR','30 YR']
        for r in rr:
            k=int(np.datetime64(datetime.strptime(r['Date'],'%m/%d/%y').date(),'s').astype(int))
            assert k<1609459200 and k not in z
            if r['10 YR'] not in ('','.','NA','N/A'):
                z[k]=100*float(r['10 YR'])
    return z
S=real(sys.argv[1])
B=read(sys.argv[2],'DEXUSEU','627a175c9b4466e0976300cd289a51320f476c0d2445931315cb21046d7455a2')
"""+s[j:]
s=s.replace('if np.min(z)<=0:return None','if np.min(z[:,1])<=0:return None').replace('r=np.diff(np.log(z),axis=0)','r=np.c_[np.diff(z[:,0]),np.diff(np.log(z[:,1]))]').replace('np.abs(s).sum(),np.abs(b).sum()','z[-1,0],np.abs(b).sum()').replace('for yr in (2019,2020,2021):','for yr in (2019,2020):')
exec(compile(s,str(src),'exec'))
