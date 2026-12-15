from pathlib import Path
from collections import Counter
import json,sys,hashlib
import numpy as np
p=Path(sys.argv[1]);pin="6f6ab009d4898900a3728764ab6fd1d4098042d4cee73ab523d4ccda42b18f49"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
rows=json.loads(p.read_bytes())
cats={'producer':('prod_merc_positions_long','prod_merc_positions_short'),'swap':('swap_positions_long_all','swap__positions_short_all'),
      'managed':('m_money_positions_long_all','m_money_positions_short_all'),'other':('other_rept_positions_long','other_rept_positions_short')}
dates=[];counts=[];names=set()
for r in rows:
    d=r['report_date_as_yyyy_mm_dd'][:10]
    assert r['cftc_contract_market_code']=='088691' and '2017-01-01'<=d<'2022-01-01'
    name=r['market_and_exchange_names'];assert 'GOLD' in name and 'COMMODITY EXCHANGE' in name;names.add(name)
    oi=int(r['open_interest_all']);assert oi>0
    M=[(int(r[l]),int(r[s])) for l,s in cats.values()]
    assert all(0<=l<=oi and 0<=s<=oi for l,s in M)
    dates.append(d);counts.append((oi,*[l-s for l,s in M]))
ds=np.array(dates,dtype='datetime64[D]');delta=np.diff(ds).astype(int);assert np.all(delta>0)
x=np.array(counts,dtype=float);direction=np.sign(np.diff(x[:,1:],axis=0))
ratio=np.sign(np.diff(x[:,1:]/x[:,:1],axis=0));ok=delta<=9
start=np.datetime64('2018-12-24');release=np.datetime64('2019-02-01');suspend=(ds>=start)&(ds<=np.datetime64('2019-03-08'))
premature=suspend&(ds+np.timedelta64(4,'D')<release)
d0=ds[np.flatnonzero(ds==start).item()]
scale="1970-01-05"
weekday=(ds-np.datetime64(scale)).astype(int)%7
sync={int(k):int(v) for k,v in Counter(weekday.tolist()).items()}
assert np.any(ds==np.datetime64('2021-06-15'))
print(json.dumps(dict(pin=pin,n=len(ds),labels=sorted(names),weekday_mon0=sync,gaps=dict(Counter(delta.tolist())),
    dates_with_shutdown_buffer=int(sum(suspend)),premature_before_first_restart=int(sum(premature)),first_restart_lag_days=int((release-d0).astype(int)),
    contig=int(sum(ok)),ratios={k:dict(direction_disagree=int(sum((direction[:,i]!=ratio[:,i])&ok)),
           strict_opposite=int(sum((direction[:,i]*ratio[:,i]<0)&ok))) for i,k in enumerate(cats)}),indent=2))
