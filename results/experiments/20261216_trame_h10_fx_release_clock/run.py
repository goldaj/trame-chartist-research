import pathlib,sys,json,hashlib,csv,datetime as dt
from collections import Counter
from decimal import Decimal
from statistics import median
from zoneinfo import ZoneInfo
Y=ZoneInfo('America/New_York');UTC=dt.timezone.utc
src=pathlib.Path(sys.argv[1]); f=pathlib.Path(sys.argv[2])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='627a175c9b4466e0976300cd289a51320f476c0d2445931315cb21046d7455a2'
flat={}
with f.open() as fi:
    for row in csv.DictReader(fi):
        day=dt.date.fromisoformat(row['observation_date']); assert day<dt.date(2022,1,1) and day not in flat
        v=row['DEXUSEU'];flat[day]=Decimal(v) if v and v!='.' else None
z=json.loads(src.read_text());issues={};lag=[]; mismatches=[]
for issue,lines in z.items():
    if not lines:
        issues[issue]={'not_admitted':True};continue
    ix=lambda s:next(x.split(': ',1)[1] for x in lines if s in x)
    shown=dt.datetime.strptime(ix('Release Date:').split('Release Date: ')[1],'%B %d, %Y').date()
    assert shown==dt.datetime.strptime(issue,'%Y%m%d').date()
    header=ix('COUNTRY  | CURRENCY').split('|')[2:]; vals=ix('EMU MEMBERS').split('|')[2:]
    assert len(header)==len(vals)==5 and any('U.S. dollars per currency unit' in x for x in lines)
    nominal=dt.datetime.combine(shown,dt.time(16,15),Y).astimezone(UTC)
    ds=[dt.datetime.strptime(k.strip().replace('.','')+f' {shown.year}','%b %d %Y').date() for k in header]
    assert all(x<shown for x in ds) and all(0<(shown-x).days<9 for x in ds)
    assert all(x.weekday()==j for j,x in enumerate(ds))
    assert all((ds[i+1]-ds[i]).days==1 for i in range(4))
    n=0;miss=0
    for d,v in zip(ds,vals):
        v=v.strip()
        if v=='ND':
            miss+=1
            if flat.get(d) is not None:mismatches.append(str(d))
            continue
        n+=1
        if flat.get(d)!=Decimal(v):mismatches.append(str(d))
        daynext=dt.datetime.combine(d+dt.timedelta(days=1),dt.time(0),UTC)
        lag.append(int((nominal-daynext).total_seconds()//60))
    issues[issue]={'valued':n,'nd':miss,'nominal_utc':nominal.isoformat(),'gap_start_days':(shown-ds[0]).days,'gap_end_days':(shown-ds[-1]).days}
print(json.dumps({'issues':issues,'comparison':{'checked_values':len(lag),'mismatch_dates':mismatches,
    'lag_hours_min':min(lag)/60,'lag_hours_max':max(lag)/60,'lag_hours_median':median(lag)/60,
    'early_count':sum(x>0 for x in lag),'slot_nominal_hhmm':dict(Counter([z['nominal_utc'][11:16] for z in issues.values() if 'nominal_utc' in z]))}},indent=2,sort_keys=True))
