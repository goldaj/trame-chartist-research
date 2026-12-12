from decimal import Decimal
from hashlib import sha256
import json,re,sys
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
URL='https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance'
D=('2020-03-13','2020-03-16','2020-03-17')
def probe(expected):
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
        date=v['record_date'];label=v['account_type']
        assert D[0]<=date<=D[-1]
        aliases.add(label)
        if not re.fullmatch(r'(?:Federal Reserve Account|Treasury General Account(?: \(TGA\))?)(?:\s*\(1\))?',label,re.I):continue
        n+=1
        assert date not in selected
        selected[date]=(label,Decimal(v['open_today_bal']),Decimal(v['close_today_bal']))
    pairs={f'{a}/{b}':bool(selected[a][2]==selected[b][1]) if a in selected and b in selected else None for a,b in zip(D,D[1:])}
    return dict(state='ok',sha256=sha256(b).hexdigest(),rows=len(obj['data']),selected=n,
       matched_pdf_dates=[d for d,entry in selected.items() if entry[1:]==expected],
       matched_labels={d:v[0] for d,v in selected.items()},row_labels=sorted(aliases),
       consecutive_balance_equal=pairs)
if __name__=='__main__': print(json.dumps(probe(tuple(map(Decimal,sys.argv[1:]))),sort_keys=True))
