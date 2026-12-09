"""Audit dated original TWIP tables, not a financial backtest."""
from datetime import date, datetime
from decimal import Decimal
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import time
from urllib.request import Request,urlopen
PROTOCOL="2657b54a569165c8868960f9641fc633ed18d834"
DAYS=("211117","211124","211201","211208")
ROOT="https://www.eia.gov/petroleum/weekly/archive/2021/"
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
    when=re.search(r"Release Date:\s*([A-Z][a-z]+ \d+, 2021)"," ".join(p.buf))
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


def run(folder,out,fetch):
    assert round_tol(Decimal("1.2"),Decimal("1.3"),Decimal(".1"))==Decimal(".15")
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    records={};errors={};prior=None
    for d in DAYS:
        u=ROOT+d+"/includes/analysis_print.php"
        p=folder/f"{d}.html"
        try:
            if not p.exists() and fetch:
                q=Request(u,headers={"User-Agent":"TRAME historical research / 1"})
                with urlopen(q,timeout=10) as res:
                    z=res.read(196609)
                    assert res.geturl()==u and len(z)<=196608
                    p.write_bytes(z)
                time.sleep(.25)
            raw=p.read_bytes()
            now=datetime.strptime(d,"%y%m%d").date()
            obs,v=parse(raw.decode("utf-8-sig"),now)
            sign=[int((u[1]>0)-(u[1]<0)) for u in v]
            frac=[float(x[1]/(x[0]-x[1])) for x in v]
            checks={}
            if prior and (obs-prior[0]).days==7:
                for k,r,p0 in zip(KEYS,v,prior[1]):
                    g=r[0]-p0[0]-r[1]
                    checks[k]=dict(difference=float(g),compatible=abs(g)<=round_tol(r[0],p0[0],r[1]))
            majority=int((sum(sign[1:])>0)-(sum(sign[1:])<0))
            records[d]=dict(url=u,sha256=sha256(raw).hexdigest(),observation=str(obs),edition=str(now),
                delay_days=(now-obs).days,weekly_signs=sign,weekly_relative_change=frac,
                opposed_to_majority=sign[0]*majority<0,reconciliation=checks)
            prior=obs,v
        except Exception as e:
            errors[d]=type(e).__name__+":"+str(e)[:120]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      variables=KEYS,records=records,errors=errors,fit=False,market_labels_loaded=0)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]),len(sys.argv)>3 and sys.argv[3]=="fetch")
