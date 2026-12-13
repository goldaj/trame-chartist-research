from datetime import datetime,timezone,date,timedelta
from zoneinfo import ZoneInfo
from html.parser import HTMLParser
from pathlib import Path
import sys,re,hashlib,calendar,json,statistics
from collections import Counter
class Text(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.buf=[]
    def handle_data(self,d):self.buf.append(d)
def rows(b):
    h=Text();h.feed(b.decode())
    pat=r'(\d\d/\d\d/\d{4})\s*TIC\s+Data\s+for\s+('+'|'.join(calendar.month_name[1:])+r')\s+(20\d\d)'
    z=[]
    for d,mon,y in re.findall(pat,''.join(h.buf),flags=re.I):
        rel=datetime.strptime(d,'%m/%d/%Y')
        if not 2017<=rel.year<=2021:continue
        m=list(calendar.month_name).index(mon.title());y=int(y)
        end=date(y,m,calendar.monthrange(y,m)[1])
        nominal=rel.replace(hour=16,tzinfo=ZoneInfo('America/New_York')).astimezone(timezone.utc)
        assert end<rel.date()
        z.append(dict(release=rel.date().isoformat(),obs=f'{y}-{m:02}',nominal_utc=nominal.isoformat(),lag_caldays=(rel.date()-end).days))
    return sorted(z,key=lambda x:x['release'])
def run(path):
    b=Path(path).read_bytes();assert hashlib.sha256(b).hexdigest()=='cd8c032b64af698971ebbfdde3d6e22f70ab7af9cd57512336e6013b48e90f19'
    t=rows(b);assert len(t)==len(set(v['release'] for v in t))==len(set(v['obs'] for v in t))
    lag=[x['lag_caldays'] for x in t]
    assert [int(r['obs'][:4])*12+int(r['obs'][5:]) for r in t]==list(range(2016*12+11,2021*12+11))
    print(json.dumps(dict(n=len(t),min_median_max=[min(lag),statistics.median(lag),max(lag)],
       lag_hist=Counter(lag),release_year_hist=Counter(x['release'][:4] for x in t),hour_utc_hist=Counter(x['nominal_utc'][11:13] for x in t),
       releases_weekend=sum(date.fromisoformat(x['release']).weekday()>4 for x in t),
       diff_end_plus45=dict(premature=sum(x>45 for x in lag),late=sum(x<45 for x in lag),same=sum(x==45 for x in lag),max_premature_days=max(lag)-45,max_late_days=45-min(lag)),
       cross_year=sum(x['obs'][:4]!=x['release'][:4] for x in t),rows=t),indent=2))
if __name__=='__main__':run(sys.argv[1])
