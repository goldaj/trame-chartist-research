import json
from hashlib import sha256
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import URLError,HTTPError
BASE='https://publicreporting.cftc.gov/resource/72hh-3qpy.json'
OLD={'2021-06-15':(197694,0,26118),'2021-12-07':(211254,9487,21007),
     '2021-12-14':(217274,8609,21603),'2021-12-21':(224110,6792,22024)}
D='report_date_as_yyyy_mm_dd'
QUERY={'$where':"cftc_contract_market_code='06765T' AND "+D+" IN ("+
       ",".join("'"+d+"T00:00:00.000'" for d in OLD)+") AND "+D+" < '2022-01-01T00:00:00.000'",
       '$order':D,'$limit':5}
def run():
    with urlopen(BASE+'?'+urlencode(QUERY),timeout=10) as res:
        bytes_=res.read(100001)
    if len(bytes_)>100000:raise ValueError("size")
    feed=json.loads(bytes_)
    seen={}
    for q in feed:
        d=q[D][:10]
        if d in seen or d not in OLD or q.get('cftc_contract_market_code')!='06765T':
            raise ValueError("wrong identity/date or duplicate")
        nm=q.get('market_and_exchange_names','').upper()
        if 'BRENT CRUDE OIL LAST DAY' not in nm or 'NEW YORK MERCANTILE EXCHANGE' not in nm:
            raise ValueError("wrong instrument")
        v=tuple(int(q[k]) for k in ('open_interest_all','m_money_positions_long_all','m_money_positions_short_all'))
        seen[d]=[x-y for x,y in zip(v,OLD[d])]
    return {'state':'OK','sha':sha256(bytes_).hexdigest(),'delta':seen,
            'missing':sorted(set(OLD)-seen.keys())}
if __name__=="__main__":
    try:out=run()
    except HTTPError as err:out={'state':'HTTP '+str(err.code)}
    except (URLError,TimeoutError) as err:out={'state':type(err).__name__}
    except (ValueError,KeyError) as err:out={'state':'validation error','reason':str(err)}
    print(json.dumps(out,sort_keys=True))
