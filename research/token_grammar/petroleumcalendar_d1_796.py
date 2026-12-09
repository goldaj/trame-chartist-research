"""D1-796: multicohort qualification of archived TWIP table editions."""
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import time
from urllib.request import Request,urlopen
PROTOCOL="94a671ae32ce68598c137169713d7691903fd350"
INDEX="https://www.eia.gov/petroleum/weekly/includes/archive.php"
ROOT="https://www.eia.gov/petroleum/weekly/archive/"
KEYS=("crude oil","gasoline","distillate","propane")


class Tables(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables=[];self.tab=None;self.row=None;self.cell=None;self.buf=[]
    def handle_starttag(self,k,attributes):
        if k=="table":self.tab=[]
        elif k=="tr" and self.tab is not None:self.row=[]
        elif k in ("td","th") and self.row is not None:self.cell=[]
    def handle_endtag(self,k):
        if k in ("td","th") and self.cell is not None:
            self.row.append(" ".join(" ".join(self.cell).split()));self.cell=None
        elif k=="tr" and self.row is not None:
            self.tab.append(self.row);self.row=None
        elif k=="table" and self.tab is not None:
            self.tables.append(self.tab);self.tab=None
    def handle_data(self,d):
        self.buf.append(d.strip())
        if self.cell is not None:self.cell.append(d)


def parse(text,edition):
    p=Tables();p.feed(text)
    when=re.search(r"Release Date:\s*([A-Z][a-z]+ \d+, 20[0-9]{2})"," ".join(p.buf),re.IGNORECASE)
    assert when and datetime.strptime(when[1],"%B %d, %Y").date()==edition
    choices=[]
    for tab in p.tables:
        labels={r[0].lower():r[1:] for r in tab if r}
        if not set(KEYS)<=labels.keys():continue
        dates=[s for r in tab for s in r if re.fullmatch(r"\d{1,2}/\d{1,2}/\d{2}",s)]
        if len(dates)!=1:continue
        obs=datetime.strptime(dates[0],"%m/%d/%y").date()
        if not 0<(edition-obs).days<=8:continue
        vals=[]
        for k in KEYS:
            x=labels[k]
            assert len(x)==3
            hits=[re.match(r"^([+\-−]?\d[\d,]*(?:\.\d+)?)",s) for s in x]
            assert all(hits)
            vals.append([Decimal(h[1].replace(",","").replace("−","-")) for h in hits])
        choices.append((obs,vals))
    assert len(choices)==1,[(len(x),x[:3]) for x in p.tables if x]
    return choices[0]


def round_tol(*xs):
    return sum(Decimal(10)**x.as_tuple().exponent/2 for x in xs)



def pick(blob):
    matches=re.findall(r"archive/(20[0-9]{2})/([0-9]{6})/includes/analysis_print\.php",blob)
    groups={}
    for y,d in matches:
        year=int(y)
        if not 2016<=year<=2021:continue
        obs=datetime.strptime(d,"%y%m%d").date()
        assert obs.year==year
        if obs.month not in (2,5,8,11):continue
        groups.setdefault((year,obs.month),set()).add(d)
    return sorted((year,min(pool)) for (year,m),pool in groups.items())


def load(u,file,fetch,limit):
    if not file.exists() and fetch:
        q=Request(u,headers={"User-Agent":"TRAME historical research / 1"})
        try:
            with urlopen(q,timeout=8) as res:
                z=res.read(limit+1)
                assert res.geturl()==u and len(z)<=limit
                file.write_bytes(z)
        finally:
            time.sleep(.45)
    return file.read_bytes()


def safe_utc(d):
    end=datetime.combine(d+timedelta(days=1),datetime.min.time(),ZoneInfo("America/New_York")).astimezone(timezone.utc)
    return str(end.date()+timedelta(days=1))


def run(folder,out,fetch):
    assert safe_utc(date(2021,12,8))=="2021-12-10"
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    index=load(INDEX,folder/"index.html",fetch,1024*1024)
    urls=pick(index.decode("utf-8-sig"))
    assert 8<=len(urls)<=24
    records={};errors={}
    for year,d in urls:
        u=f"{ROOT}{year}/{d}/includes/analysis_print.php"
        file=folder/f"{d}.html"
        try:
            raw=load(u,file,fetch,196608)
            now=datetime.strptime(d,"%y%m%d").date()
            obs,v=parse(raw.decode("utf-8-sig"),now)
            sign=[int((u[1]>0)-(u[1]<0)) for u in v]
            frac=[float(x[1]/(x[0]-x[1])) for x in v]
            majority=int((sum(sign[1:])>0)-(sum(sign[1:])<0))
            records[d]=dict(url=u,sha256=sha256(raw).hexdigest(),observation=str(obs),edition=str(now),
                safe_utc_midnight=safe_utc(now),delay_days=(now-obs).days,weekly_signs=sign,weekly_relative_change=frac,
                opposed_to_majority=sign[0]*majority<0)
        except Exception as e:
            errors[d]={"type":type(e).__name__,"downloaded":file.exists(),"url":u}
            if file.exists():errors[d]["sha256"]=sha256(file.read_bytes()).hexdigest()
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      variables=KEYS,index_sha256=sha256(index).hexdigest(),selected=urls,records=records,errors=errors,
      fit=False,market_labels_loaded=0)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]),len(sys.argv)>3 and sys.argv[3]=="fetch")
