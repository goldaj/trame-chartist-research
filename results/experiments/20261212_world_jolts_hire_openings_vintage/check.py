from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import subprocess,re,sys
DAYS={'10122021':('August','48f5b9264ce38ec1684aaa08a26278cb7bf1f537a1ce54adcbb012ade1b6adbc'),
 '11122021':('September','6a54eeba840b7aaf8e4ce4c2f9aea0290ae1faa70dccdf3e022538fc9593a2f4'),
 '12082021':('October','4c0faa587bafff55fe6a941113a284383e1466d994dd07e3533ee83ce3bc6c74')}
def go(p):
 records=[]
 for d,(obs,h) in DAYS.items():
    f=p/f'{d}.pdf';assert sha256(f.read_bytes()).hexdigest()==h
    s=subprocess.check_output(['pdftotext','-layout',f,'-'],timeout=5,text=True)
    pub=datetime.strptime(d,'%m%d%Y')
    assert obs.upper()+' 2021' in s[:1500] and 'For release 10:00 a.m. (ET)' in s[:1500] and f'{pub:%B} {pub.day}, {pub:%Y}' in s[:500]
    u=pub.replace(hour=10,tzinfo=ZoneInfo('America/New_York')).astimezone(timezone.utc)
    first=[]
    for i,typ in ((1,'Job openings'),(2,'Hires')):
        m=re.search(rf'(?m)^\s*Table {i}\. {typ} levels and rates.+?seasonally adjusted[^\n]*\n([\s\S]*?)(?=\f|\Z)',s)
        assert m
        head=m[1].split('Total',1)[0];assert 'Levels (in thousands)' in head and (obs[:3]+'.' in head or obs[:4]+'.' in head) and '2021p' in head
        row=re.search(r'(?m)^Total[. ]+([0-9][^\n]+)',m[1]);assert row
        v=row[1].split();assert len(v)==12 and all('.' not in x for x in v[:6])
        first.append([int(x.replace(',','')) for x in v[4:6]])
    (o0,o),(a0,a)=first
    records.append((o,a,o0,a0))
    print(obs,u.isoformat(),'hires/openings',float(Fraction(a,o))*100)
 for (o0,a0,*_),(o,a,orv,arv) in zip(records,records[1:]):
    print('revision openings hires (%)',(orv/o0-1)*100,(arv/a0-1)*100)
    print('first vs revised comparison signs', a-a0,a-arv,o-o0,o-orv,
          float(Fraction(a,o)-Fraction(a0,o0))*100,float(Fraction(a,o)-Fraction(arv,orv))*100)
if __name__=='__main__':go(Path(sys.argv[1]))
