from datetime import datetime, date as Date, timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import re, json, sys

def date(s):
    return datetime.strptime(s,"%m/%d/%y").date()
def run(path):
    cal=(path/'release-dates.txt').read_bytes()
    assert sha256(cal).hexdigest()=='b5dd7c4c4b9114e455c3cce4aa55f6d90283e10b6fd34d781e46f2533812f390'
    rows={}
    for line in cal.decode().splitlines():
        m=re.fullmatch(r'\s*(?:(\d{4})\s+)?Q([1-4])\s+(\d+/\d+/\d+)\**\s+(\d+/\d+/\d+)\**\s*',line)
        if not m:continue
        submit, release=map(date,(m[3],m[4]))
        y=release.year
        if y not in (2021,):continue
        assert submit.year==y and (m[1] is None or int(m[1])==y)
        key=(y,int(m[2]));assert key not in rows
        rows[key]=submit,release
    last=(Decimal('2.12'),Decimal('1.90'))
    switches=[Date(2021,1,1)]
    for (y,q),(submit,release) in sorted(rows.items()):
        root=path/f'{y}-{q}'
        txt=root.with_suffix('.txt').read_text()
        dt=datetime.strptime(re.search(r'Release Date:\s*([A-Za-z]+ \d+, \d{4})',txt)[1],'%B %d, %Y').date()
        assert dt==release
        switches.append(release+timedelta(days=1))
        p=txt.index('Median Short-Run and Long-Run Projections for Inflation')
        z=txt[p:p+7000]
        def row(k):return re.search(rf'^\s*{k}-{k+9}\s+(.*)$',z,re.M)[1].split()
        a=row(y)
        now=tuple(Decimal(a[j]) for j in (1,5))
        if q==1:
            assert a[0]==a[4]=='N.A.'
            b=row(y-1)
            assert b[1]==b[5]=='N.A.'
            if last is not None:assert tuple(Decimal(b[j]) for j in (0,4))==last
            delta=None
        else:
            assert tuple(Decimal(a[j]) for j in (0,4))==last
            delta=[str(n-o) for n,o in zip(now,last)]
        last=now
        print(json.dumps(dict(y=y,q=q,release=str(release),gap=(release-submit).days,
          estimates=[str(x) for x in now],change=delta,sha256=sha256(root.with_suffix('.pdf').read_bytes()).hexdigest())))
    assert len(rows)==4
    switches.append(Date(2022,1,1))
    gaps=[(b-a).days for a,b in zip(switches,switches[1:])]
    assert sum(gaps)==365
    carry_age=(Date(2021,1,1)-Date(2020,11,17)).days
    ages=[a for i,g in enumerate(gaps) for a in range((carry_age if i==0 else 0),(carry_age if i==0 else 0)+g)]
    print(dict(days_per_edition=gaps,median_age=sorted(ages)[182],max_age=max(ages)))
if __name__=='__main__':run(Path(sys.argv[1]))
