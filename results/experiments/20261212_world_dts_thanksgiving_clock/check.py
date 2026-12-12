from decimal import Decimal
from hashlib import sha256
import json,re,sys
from datetime import date,datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
URL='https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance'
D=('2021-11-22','2021-11-30')
HOL=date(2021,11,25)
def probe():
    q=urlencode({'fields':'record_date,account_type,open_today_bal,close_today_bal',
                 'filter':f'record_date:gte:{D[0]},record_date:lte:{D[-1]}','page[size]':50,'sort':'record_date'})
    try:
        with urlopen(URL+'?'+q,timeout=10) as r:b=r.read(102401)
    except HTTPError as e:return {'state':f'HTTP {e.code}'}
    except (TimeoutError,URLError) as e:return {'state':type(e).__name__}
    if len(b)>102400:return {'state':'size_limit'}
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
    business=lambda d:d.weekday()<5 and d!=HOL
    first,last=map(date.fromisoformat,D)
    expected=[first+timedelta(days=i) for i in range((last-first).days+1) if business(first+timedelta(days=i))]
    days=sorted(date.fromisoformat(k) for k in selected)
    ts=lambda d:datetime.combine(d,time(16),ZoneInfo('America/New_York')).astimezone(timezone.utc)
    def move(d,eligible):
        d+=timedelta(days=1)
        while not eligible(d):d+=timedelta(days=1)
        return d
    assert (ts(move(date(2021,11,24),business))-ts(date(2021,11,25))).total_seconds()==86400
    dc={str(d):int((ts(move(d,business))-ts(d+timedelta(days=1))).total_seconds()/3600) for d in days}
    dw={str(d):int((ts(move(d,business))-ts(move(d,lambda g:g.weekday()<5))).total_seconds()/3600) for d in days}
    vals=list(sorted(selected.items()))
    return dict(state='ok',sha256=sha256(b).hexdigest(),rows=len(obj['data']),sessions=len(days),
       expected_matches=days==expected,holiday_present=HOL in days,continuity=sum(x[1][2]==y[1][1] for x,y in zip(vals,vals[1:])),comparisons=max(0,len(vals)-1),
       delta_civil_hours=dc,delta_weekday_hours=dw)
if __name__=='__main__':print(json.dumps(probe(),sort_keys=True))
