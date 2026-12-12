from collections import Counter
from datetime import date,datetime,timedelta
from hashlib import sha256
import html,json,re
from urllib.request import urlopen
from urllib.error import URLError,HTTPError
BASE='https://www.cftc.gov/sites/default/files/files/dea/cotarchives'
def fetch(d):
    assert d.year<=2021
    url=f"{BASE}/{d.year}/futures/petroleum_lf{d:%m%d%y}.htm"
    with urlopen(url,timeout=4) as response:
        raw=response.read(500001)
    if len(raw)>500000:raise ValueError("size")
    plain=html.unescape(re.sub(r"<[^>]*>","",raw.decode('utf-8','replace')))
    rows=plain.split("Code-06765T")
    if len(rows)!=2 or not rows[0].rstrip().endswith("BRENT CRUDE OIL LAST DAY - NEW YORK MERCANTILE EXCHANGE"):
        raise ValueError("identity")
    block=rows[1]
    obs=re.search(r"Futures Only,\s+([A-Za-z]+ \d{1,2}, \d{4})",block)
    stamp=re.findall(r"Updated\s+([A-Za-z]+ \d{1,2}, \d{4})",plain,re.I)
    if obs is None or datetime.strptime(obs[1],'%B %d, %Y').date()!=d:raise ValueError("date")
    if len(stamp)!=1:raise ValueError("footer")
    pub=datetime.strptime(stamp[0],'%B %d, %Y').date()
    if not d<=pub<date(2022,1,1):raise ValueError("vintage")
    head=block.split('Number of Traders',1)[0]
    if "1,000 BARRELS" not in head:raise ValueError("unit")
    row=re.search(r"(?m)^\s*All\s*:\s*([^\n\r]+)",head)
    if row is None:raise ValueError("positions")
    ns=[int(x.replace(',','')) for x in re.findall(r"\b[\d,]+\b",row[1])]
    if len(ns)!=14:raise ValueError("columns")
    oi,l,s=ns[0],ns[6],ns[7]
    if not (0<=l<=oi and 0<=s<=oi and oi>0):raise ValueError("amount")
    return dict(observed=d.isoformat(),published=pub.isoformat(),guard=(pub+timedelta(days=1)).isoformat(),
                sha=sha256(raw).hexdigest(),net=(l-s)/oi,gross=(l+s)/(2*oi),oi=oi)
def main():
    out={};fail={};cnt=Counter()
    for year in (2019,2020,2021):
        a=date(year,3,1)
        first=a+timedelta(days=(1-a.weekday())%7)
        prev=None
        for w in range(4):
            d=first+timedelta(days=7*w)
            try:
                q=fetch(d)
            except HTTPError as e:fail[str(d)]=f"HTTP {e.code}";prev=None;continue
            except (URLError,TimeoutError,ValueError) as e:
                fail[str(d)]=str(e) if isinstance(e,ValueError) else type(e).__name__
                prev=None;continue
            if prev:
                signs=tuple((q[k]>prev[k])-(q[k]<prev[k]) for k in ('net','gross','oi'))
                cnt['transitions']+=1
                cnt['net_gross_disagreements']+=signs[0]!=signs[1]
                cnt['net_oi_disagreements']+=signs[0]!=signs[2]
                cnt['net_sign_switch']+=(q['net']>0)!=(prev['net']>0)
            prev=q.copy();q.pop('oi');out[str(d)]=q
    print(json.dumps(dict(records=out,failures=fail,counts=cnt),sort_keys=True))
if __name__=="__main__":main()
