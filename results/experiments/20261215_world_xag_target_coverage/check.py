from datetime import datetime, date, time, timedelta, timezone
from collections import Counter
from pathlib import Path
from zoneinfo import ZoneInfo
import csv, io, zipfile, json, hashlib, sys
EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York')
root=Path(sys.argv[1]); pins=json.loads((root/'digests.json').read_text())
assert [r['year'] for r in pins]==[2020,2021]
out={}
def pair(s,a,b,cap,k):
    m=[i for i in (a,b) if i not in s]
    if m:cap[k+'_missing']+=1;return
    cap[k+'_pairs']+=1
    cap[k+'_up']+=s[b]>s[a]
    cap[k+'_flat']+=s[b]==s[a]
def dt(s):
    return datetime.fromisoformat(f'{s[:4]}-{s[4:6]}-{s[6:8]}T{s[9:11]}:{s[11:13]}:{s[13:]}').replace(tzinfo=EST)
for r in pins:
    yr=r['year'];p=root/f'XAGUSD-M1-{yr}.zip'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    a=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp());b=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
    v={};n=Counter()
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        name=[s for s in z.namelist() if s.endswith('.csv')];assert len(name)==1
        with z.open(name[0]) as f:
            for row in csv.reader(io.TextIOWrapper(f),delimiter=';'):
                t=int(dt(row[0]).timestamp());assert t%60==0
                if not a<=t<b:continue
                q=tuple(map(float,row[1:5]));assert min(q)>0 and q[2]<=min(q[0],q[3])<=max(q[0],q[3])<=q[1]
                if t in v:
                    assert v[t]==q
                    n['duplicates']+=1
                v[t]=q
    n['unique']=len(v)
    n['gaps_over_one_min']=sum(y-x>60 for x,y in zip(sorted(v),sorted(v)[1:]))
    hc=Counter(t//3600 for t in v)
    full={t:v[t-60][3] for t in range(a+3600,b,3600) if hc[t//3600-1]==60}
    for t in range(a+3600,b-3600,3600):
        pair(full,t,t+3600,n,'h')
        if t in full and t+3600 in full:
            n['h_previous_hour_embargo_available']+=all(q in v for q in range(t-3660,t-60,60))
    days=[date(yr,1,1)+timedelta(days=k) for k in range((b-a)//86400)]
    sess=[int(datetime.combine(d,time(16),tzinfo=NY).timestamp()) for d in days if d.weekday()<5]
    dclose={t:v[t-60][3] for t in sess if all(t-k*60 in v for k in range(1,6))}
    for t,u in zip(sess,sess[1:]):
        pair(dclose,t,u,n,'d')
        if t in dclose and u in dclose:
            n['d_24hr_pairs']+=u-t==86400
            n['d_72hr_pairs']+=u-t==3*86400
    out[yr]=dict(n,pin=r['sha256'])
print(json.dumps(out,indent=2))
