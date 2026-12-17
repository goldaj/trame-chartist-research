import json
from urllib.request import urlopen
import pandas as pd
import numpy as np
from pathlib import Path
src={}
for rate in ['sofr','bgcr']:
    url=f'https://markets.newyorkfed.org/api/rates/secured/{rate}/search.json?startDate=2020-01-01&endDate=2021-12-31&type=rate'
    with urlopen(url,timeout=10) as res: 
        raw=json.load(res)['refRates']
    src[rate]=pd.DataFrame(raw).set_index('effectiveDate').sort_index()
a,b=src.values()
assert a.index.equals(b.index) and a.index.is_unique and len(a)==501
assert a.index.min() >= '2020-01-01' and a.index.max() < '2022-01-01'
get=lambda frame,key: pd.to_numeric(frame[key],errors='coerce')
w=lambda frame: get(frame,'percentPercentile99')-get(frame,'percentPercentile1')
# Each date on this identical calendar is the next effective (publishing-business) day of its predecessor.
clock=(pd.DatetimeIndex(a.index[1:])+pd.Timedelta(hours=15)).tz_localize('America/New_York')
assert np.all(clock[1:] > clock[:-1])
edge=pd.DataFrame({'avail':clock.asi8//10**9,'tail':np.round(100*(w(a)-w(b)).iloc[:-1].values),'median':np.round(100*(get(a,'percentRate')-get(b,'percentRate')).iloc[:-1].values)})
edge.to_csv(__import__('sys').argv[1],index=False)

