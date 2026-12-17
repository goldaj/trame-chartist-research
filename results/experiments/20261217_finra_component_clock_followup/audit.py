from urllib.request import urlopen
from urllib.error import URLError
from pathlib import Path
import csv,hashlib,io,json,sys,time
dates=['20180801','20190801','20211230']; tickers=['GLD','QQQ','SPY']
old=Path(sys.argv[1])
def parse(raw,d):
 rows=list(csv.reader(io.StringIO(raw.decode('utf-8-sig')),delimiter='|'))
 assert rows[0]==['Date','Symbol','ShortVolume','ShortExemptVolume','TotalVolume','Market']
 assert len(rows[-1])==1 and int(rows[-1][0])==len(rows)-2
 assert all(len(q)==6 and q[0]==d for q in rows[1:-1])
 out={}
 for _,s,v,e,t,m in rows[1:-1]:
    if s not in tickers:continue
    assert s not in out
    t,v,e=int(t),int(v),int(e)
    assert 0<=e<=v<=t and t>0
    out[s]=(v,e,t,set(m.split(',')))
 return out
result=[]
for d in dates:
    merged=parse((old/f'{d}.txt').read_bytes(),d)
    calls=[('N','FNYX'),('Q','FNSQ')]
    if d>='20180910':calls.append(('B','FNQC'))
    groups={};status={}
    for k,fn in calls:
        try:
            with urlopen(f'https://cdn.finra.org/equity/regsho/daily/{fn}shvol{d}.txt',timeout=6) as res:
                raw=res.read(1000001)
            assert len(raw)<=1000000
            groups[k]=parse(raw,d)
            assert all(v[3]=={k} for v in groups[k].values())
            status[k]={'sha256':hashlib.sha256(raw).hexdigest(),'symbols':sorted(groups[k])}
        except (URLError,TimeoutError) as e:
            status[k]={'unavailable':getattr(e,'code',type(e).__name__)}
        time.sleep(1)
    exact=0;scope=0;common={}
    if len(groups)==len(calls):
        for s in tickers:
            vv,ee,tt,ms=merged[s]
            codes={k for k in groups if s in groups[k]}
            scope+=int(codes==ms)
            sums=tuple(sum(groups[k][s][i] for k in codes) for i in range(3))
            exact+=int(sums==(vv,ee,tt))
            if all(s in groups[k] for k in ('N','Q')):
                n,q=groups['N'][s],groups['Q'][s]
                common[s]=round(100*((n[0]+q[0])/(n[2]+q[2])-vv/tt),6)
    result.append(dict(date=d,source=status,component_scopes_equal=scope,
                       component_numerators_denominators_equal=exact,
                       relative_shift_pp_common_scope=common))
print(json.dumps(result,indent=2))
