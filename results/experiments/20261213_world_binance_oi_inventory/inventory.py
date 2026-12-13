from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError,URLError
from concurrent.futures import ThreadPoolExecutor
from datetime import date,timedelta,datetime
from collections import Counter
import xml.etree.ElementTree as ET
import re, json

cap=524288
host='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision'
key='data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-'
def fetch(y):
    u=host+'?'+urlencode({'list-type':2,'max-keys':1000,'prefix':key+str(y)+'-'})
    try:
        with urlopen(u,timeout=12) as res:
            assert res.geturl()==u
            raw=res.read(cap+1)
            assert len(raw)<=cap
    except (HTTPError,URLError,TimeoutError) as e:
        return y,dict(error=type(e).__name__,http=getattr(e,'code',None))
    xml=ET.fromstring(raw)
    ns={'s':'http://s3.amazonaws.com/doc/2006-03-01/'}
    trunc=xml.findtext('s:IsTruncated',namespaces=ns)
    if xml.tag!='{'+ns['s']+'}ListBucketResult' or trunc!='false':
        return y,dict(unverified_tree=True,truncated=trunc,bytes=len(raw))
    dates={}; sts=Counter(); ages=[]; counts=Counter()
    for c in xml.findall('s:Contents',ns):
        k=c.findtext('s:Key',namespaces=ns)
        m=re.fullmatch(re.escape(key)+r'(\d{4}-\d{2}-\d{2})\.zip(\.CHECKSUM)?',k)
        if not m:
            sts['other']+=1; continue
        d=date.fromisoformat(m.group(1))
        assert d.year==y
        kind='checksum' if m.group(2) else 'zip'
        counts[d,kind]+=1
        dates.setdefault(d,set()).add(kind)
        if kind=='zip':
            stamp=datetime.fromisoformat(c.findtext('s:LastModified',namespaces=ns).replace('Z','+00:00')).date()
            ages.append((stamp-d).days)
    n=int(xml.findtext('s:KeyCount',namespaces=ns))
    assert n==sum(counts.values())+sts['other']
    windows=[('pre_sep',date(2020,1,1),date(2020,9,1)),('sep_dec',date(2020,9,1),date(2021,1,1))] if y==2020 else [('2021',date(2021,1,1),date(2022,1,1))]
    a={}
    for name,l,u in windows:
        day=[l+timedelta(days=i) for i in range((u-l).days)]
        a[name]={'calendar_days':len(day),'zip':sum('zip' in dates.get(d,set()) for d in day),
                 'checksum':sum('checksum' in dates.get(d,set()) for d in day),
                 'paired':sum(dates.get(d)=={'zip','checksum'} for d in day)}
    return y,dict(bytes=len(raw),listed=n,other=sts['other'],duplicates=sum(v-1 for v in counts.values()),
                  mod_age_days=[min(ages),max(ages)] if ages else None,windows=a)
with ThreadPoolExecutor(max_workers=2) as ex: out=dict(ex.map(fetch,(2020,2021)))
print(json.dumps(out,sort_keys=True,indent=2))
