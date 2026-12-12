from decimal import Decimal
from hashlib import sha256
import json,re,sys
from datetime import date,datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
URL='https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance'
D=('2021-09-01','2021-11-30')
HOL={date.fromisoformat(x) for x in ('2021-09-06','2021-10-11','2021-11-11','2021-11-25')}
def probe():
    q=urlencode({'fields':'record_date,account_type,open_today_bal,close_today_bal',
                 'filter':f'record_date:gte:{D[0]},record_date:lte:{D[-1]}','page[size]':250,'sort':'record_date'})
    try:
        with urlopen(URL+'?'+q,timeout=10) as r:b=r.read(163841)
    except HTTPError as e:return {'state':f'HTTP {e.code}'}
    except (TimeoutError,URLError) as e:return {'state':type(e).__name__}
    if len(b)>163840:return {'state':'size_limit'}
    obj=json.loads(b); assert obj['meta']['total-pages']==1
    selected={}; aliases=set();n=0
    for v in obj['data']:
        day=v['record_date'];label=v['account_type']
        assert D[0]<=day<=D[-1]
        aliases.add(label)
        if not re.fullmatch(r'(?:Federal Reserve Account|Treasury General Account(?: \(TGA\))?)(?:\s*\(1\))?',label,re.I):continue
        n+=1
        assert day not in selected
        selected[day]=(label,Decimal(v['open_today_bal']),Decimal(v['close_today_bal']))
    business=lambda d:d.weekday()<5 and d not in HOL
    first,last=map(date.fromisoformat,D)
    expected={first+timedelta(days=i) for i in range((last-first).days+1) if business(first+timedelta(days=i))}
    seen={date.fromisoformat(k) for k in selected}
    def available(d,work):
        d+=timedelta(days=1)
        while work and not business(d):d+=timedelta(days=1)
        return datetime.combine(d,time(17),ZoneInfo('America/New_York')).astimezone(timezone.utc)
    def latest(origin,work):
        return max((day for day in seen if available(day,work)<=origin),default=None)
    n=diff=concord_when_two=0;counts={}
    for i in range(1,(last-first).days+2):
        o=datetime.combine(first+timedelta(days=i),time(),timezone.utc)
        d=latest(o,False);w=latest(o,True);n+=1
        if d!=w:
            diff+=1
            if d and w:
                concord_when_two+=1
                gap=(d-w).days;counts[gap]=counts.get(gap,0)+1
    assert n==91
    vals=list(sorted(selected.items()))
    return dict(state='ok',sha256=sha256(b).hexdigest(),rows=len(obj['data']),sessions=len(seen),expected=len(expected),
       missing=[str(x) for x in sorted(expected-seen)],extra=[str(x) for x in sorted(seen-expected)],
       continuity=sum(x[1][2]==y[1][1] for x,y in zip(vals,vals[1:])),comparisons=max(0,len(vals)-1),
       origins=n,origins_edition_change=diff,both_present=concord_when_two,day_gap_counts=counts)
if __name__=='__main__':print(json.dumps(probe(),sort_keys=True))
