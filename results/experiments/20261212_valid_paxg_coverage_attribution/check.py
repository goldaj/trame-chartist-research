from collections import Counter
import numpy as np
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from io import TextIOWrapper
from csv import reader
H=3600
D=86400
def stamp(x):return int(np.datetime64(x,'s').astype(int))
def go():
    good={};bad=set()
    files=sorted(Path('gold803/source').glob('PAXGUSDT-1h-*.zip'));assert len(files)==16
    for p in files:
        assert sha256(p.read_bytes()).hexdigest()==Path(str(p)+'.CHECKSUM').read_text().split()[0]
        with ZipFile(p) as z, z.open(z.namelist()[0]) as f:
            for a in reader(TextIOWrapper(f)):
                o=int(a[0]);c=int(a[6]); assert o%3600000==0
                t=o//1000+3600
                assert t<=stamp('2022') and t not in bad and t not in good
                if c!=o+3599999:bad.add(t)
                else:good[t]=float(a[5])
    assert len(bad)==5
    def why(end,half):
        t=list(range(end-24*H,end+1,H));r=set()
        if any(j in bad for j in t):r.add('rejected')
        if any(j not in good and j not in bad for j in t):r.add('absent')
        if half:
            for seg in (t[1:13],t[13:]):
                if all(j in good for j in seg) and sum(good[j] for j in seg)==0:r.add('zero')
        elif end in good and good[end]==0:r.add('zero')
        return frozenset(r)
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t=n['t']
    assert np.all(t<stamp('2022'))
    t=t[t>=stamp('2021')]
    assert len(t)==8760
    for daily in (False,True):
        dat=t[t%D==0] if daily else t
        curr_only=lag_only=both=0;cells=Counter()
        for d in dat:
            end=d-(D if daily else H)-H
            a=why(end,daily);b=why(end-(7*D if daily else D),daily)
            curr_only+=bool(a and not b);lag_only+=bool(b and not a);both+=bool(a and b)
            cells[tuple(sorted(a|b))]+=1
        assert curr_only+lag_only+both==(14 if daily else 353)
        print(daily,len(dat),curr_only,lag_only,both,dict(cells))
if __name__=='__main__':go()
