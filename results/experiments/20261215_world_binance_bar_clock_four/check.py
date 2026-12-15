from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,zipfile,io,itertools,sys,hashlib,json
mp,*dirs=map(Path,sys.argv[1:])
pin='8f3b503b9b676a16bae99dff9a30d423699e1883d03e46ef4455d6b63fb053e3'
assert hashlib.sha256(mp.read_bytes()).hexdigest()==pin
H=3600000
def ms(y,m):
    return int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())*1000
Y=ms(2021,1);END=ms(2022,1);expected=set(range(Y,END,H))
rows={}
for line in mp.read_text().splitlines():
    sha,n=line.split()
    paths=[d/n for d in dirs if (d/n).is_file() and (d/(n+'.CHECKSUM')).is_file()]
    assert paths
    f=paths[0];assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
    assert (f.parent/(n+'.CHECKSUM')).read_text().split()[0]==sha
    symbol,unit,year,mo=n.removesuffix('.zip').split('-')
    month=int(mo);lo=ms(2021,month);hi=ms(2021,month+1) if month<12 else END
    assert unit=='1h' and year=='2021'
    D=rows.setdefault(symbol,{})
    with zipfile.ZipFile(f) as z:
        names=z.namelist();assert len(names)==1
        for line in csv.reader(io.TextIOWrapper(z.open(names[0]),encoding='ascii')):
            o,c=int(line[0]),int(line[6]);assert o not in D and lo<=o<hi and o%H==0
            D[o]=c
bad={s:{t for t,c in d.items() if c!=t+H-1} for s,d in rows.items()}
missing={s:expected-set(d) for s,d in rows.items()}
keys=sorted(rows)
N=set.union(*(bad.values()))
masks=Counter('/'.join(s for s in keys if h in bad[s]) for h in N)
spread=[max(rows[s][t] for s in keys)-min(rows[s][t] for s in keys) for t in N if all(t in rows[s] for s in keys)]
k=set.intersection(*(set(d) for d in rows.values()));h=k-set.union(*bad.values())
windows=lambda seen:sum(all(t-i*H in seen for i in range(25)) for t in sorted(seen) if t>=Y+24*H)
R=dict(manifest=pin,expected=len(expected),pair={s:dict(rows=len(rows[s]),missing=len(missing[s]),bad=len(bad[s]),
    before_open=sum(rows[s][t]<t for t in bad[s]),
    away_ge_minute=sum(abs(rows[s][t]-(t+H-1))>=60000 for t in bad[s]),
    missing_by_month=dict(Counter(datetime.fromtimestamp(t/1000,timezone.utc).strftime('%Y-%m') for t in sorted(missing[s]))))
    for s in keys},bad_slots=len(N),bad_mask=dict(masks),bad_all_present=len(spread),
    close_spread_max_ms=max(spread,default=0),case_all_shared=int(sum(v==4 for v in [sum(t in bad[s] for s in keys) for t in N])),
    match_opens=len(k),strict_opens=len(h),windows_nominal=windows(k),windows_strict=windows(h))
print(json.dumps(R,indent=2))
