import sys,json,hashlib
from pathlib import Path
import numpy as np
from datetime import datetime,timezone,timedelta
f,p=map(Path,sys.argv[1:])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(p.read_bytes()).hexdigest()=="73d020f42f9e9c47e3cc4e8011cc93cc4bca6ec1559cae77bf06242a66bf1e19"
raw=json.loads(p.read_bytes());assert raw['unit']=='millions USD'
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and np.all(np.diff(t)>0)
y=z['y'].astype(bool);cut=z['additive']>z['prior'];o=t-86400
def utc(s):return datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
def ba(p):return sum(float(np.mean(p[y==b]==b)) for b in (0,1))/2
assert len(raw['rows'])==6
S={}
for name,rows,delta in [('exact',raw['rows'],[0]),('around',raw['rows'],[-1,0,1]),('placebo',raw['rows'],[-8,-7,-6]),('large', [v for v in raw['rows'] if v['net']>=50000],[-1,0,1])]:
    days=[]
    for row in rows:
        a,b=utc(row['notice']),utc(row['settlement'])
        assert row['net']==row['gross']-row['matured'] and b.year==2019 and (b-a).days>=11
        for d in delta:
            c=b+timedelta(days=d)
            assert c>a+timedelta(days=1)
            days.append(int(c.timestamp()))
    assert len(set(days))==len(days)
    mask=np.isin(o,days);assert sum(mask)==len(days)
    repair=(cut!=y)&mask
    S[name]=dict(n=len(days),errors=int(sum(repair)),ceiling=ba(np.where(repair,y,cut)),by_class=[int(sum(repair&(y==k))) for k in (0,1)])
print(json.dumps(dict(n=len(y),ref=ba(cut),pan_sha=hashlib.sha256(p.read_bytes()).hexdigest(),arms=S)))
