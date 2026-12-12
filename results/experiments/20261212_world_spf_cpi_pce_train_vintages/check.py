import sys, json, xml.etree.ElementTree as ET
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from datetime import datetime,timedelta
from hashlib import sha256
from decimal import Decimal
P=[("2016-02-12",212,197),("2016-05-13",220,200),("2016-08-12",215,200),("2016-11-14",222,200)]
U='https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve&field_tdr_date_value=2016'
def rates(b,field):
    result={}
    for e in ET.fromstring(b).iter():
        d={k.tag.split('}')[-1]:k.text for k in e}
        if 'NEW_DATE' not in d or not d.get(field):continue
        t=datetime.fromisoformat(d['NEW_DATE'][:10])
        assert t.year==2016 and t not in result
        result[t]=int(100*Decimal(d[field]))
    assert 242<=len(result)<=260
    return result
def sign(x):return int(x>0)-int(x<0)
def report(m,r):
    dates=m.keys()&r.keys()
    out=[]
    for s,c,p in P:
        d=datetime.fromisoformat(s)
        k=max(t for t in dates if t+timedelta(days=1,hours=6)<=d)
        n=m[k];tips=r[k]
        out.append(dict(release=s,market_date=k.date().isoformat(),
            cpi_minus_pce_expectation_bp=c-p,cpi_proxy_minus_tips_bp=(n-c)-tips,
            pce_proxy_minus_tips_bp=(n-p)-tips,
            proxy_sign_match=sign(n-c)==sign(n-p),same_sign_cpi_tips=sign(n-c)==sign(tips)))
    return out
if __name__=='__main__':
    obs=[(sign(c1-c0),sign(p1-p0)) for (_,c0,p0),(_,c1,p1) in zip(P,P[1:])]
    result=dict(editions=len(P),same_window='2016–25',sign_disagreements=sum(a!=b for a,b in obs),direction_pairs=obs)
    r=Path(sys.argv[1]).read_bytes()
    assert sha256(r).hexdigest()=='88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29'
    rr=rates(r,'TC_10YEAR')
    try:
        if len(sys.argv)>2:b=Path(sys.argv[2]).read_bytes()
        else:
            with urlopen(U,timeout=7) as f:b=f.read(800_001)
        assert len(b)<=800_000
        m=rates(b,'BC_10YEAR')
        result.update(matched=report(m,rr),nominal_sha=sha256(b).hexdigest(),usable_sessions=len(m.keys()&rr.keys()))
    except (TimeoutError,URLError) as e:
        result.update(matched=None,nominal_status=type(e).__name__)
    print(json.dumps(result,indent=2))
