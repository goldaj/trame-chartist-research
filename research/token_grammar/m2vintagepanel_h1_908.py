"""Audit the eleven monthly original H.6 editions in 2021."""
import argparse,json,re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from threading import Event
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler,Request,build_opener
from zoneinfo import ZoneInfo
from lxml import html

PROTOCOL="0d4202c337653557b32d3f2801116d62577fe2b1"
ROOT="https://www.federalreserve.gov/releases/h6/"
DATES="20210223 20210323 20210427 20210525 20210622 20210727 20210824 20210928 20211026 20211123 20211228".split()
OLD={"20210223":"daily296/private/20210223.html","20211228":"daily291/private/20211228.html"}
LIMIT=512*1024
MONTHS="jan feb mar apr may jun jul aug sep oct nov dec".split()


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*a,**kw):
        return None


def acquire(folder):
    folder.mkdir(parents=True,exist_ok=True)
    stopped=Event()
    def f(day):
        p=folder/(day+".html")
        if day in OLD:
            raw=Path(OLD[day]).read_bytes()
            assert 0<len(raw)<=LIMIT
            p.write_bytes(raw)
            return day,dict(cached=True,status=200)
        if stopped.is_set():return day,dict(result="stopped-after-429")
        u=ROOT+day+"/"
        try:
            q=Request(u,headers={"User-Agent":"TRAME historical H.6 vintage audit"})
            with build_opener(NoRedirect()).open(q,timeout=8) as r:
                assert r.geturl()==u and r.status==200
                raw=r.read(LIMIT+1)
            if len(raw)>LIMIT:return day,dict(result="cap")
            p.write_bytes(raw)
            return day,dict(status=200)
        except (URLError,TimeoutError) as e:
            code=getattr(e,"code",None)
            if code==429:stopped.set()
            return day,dict(status=code,result=type(e).__name__)
    with ThreadPoolExecutor(max_workers=2) as pool:
        a=dict(pool.map(f,DATES))
    (folder/"attempts.json").write_text(json.dumps(a,sort_keys=True)+"\n")


def parse(raw,day):
    date=datetime.strptime(day,"%Y%m%d")
    t=html.fromstring(raw)
    texts=[" ".join(x.split()) for x in t.xpath("//text()") if x.strip()]
    needle="Release Date: "+date.strftime("%B")+f" {date.day}, {date.year}"
    k=texts.index(needle)
    explicit=None
    for v in texts[k+1:k+3]:
        z=re.fullmatch(r"(\d{1,2}:\d{2})\s*([ap])\.?m\.?\s+Eastern Time",v,re.I)
        if z:
            local=datetime.strptime(z[1]+" "+z[2].upper()+"M","%I:%M %p")
            explicit=date.replace(hour=local.hour,minute=local.minute,tzinfo=ZoneInfo("America/New_York"))
            break
    gate=(explicit+timedelta(hours=1)).astimezone(timezone.utc) if explicit else date.replace(tzinfo=timezone.utc)+timedelta(days=1)
    ns=t.xpath("//table[@id='t1tg1']")
    assert len(ns)==1
    s=" ".join(ns[0].text_content().split())
    assert "Seasonally adjusted" in s and "M2" in s and "Not seasonally adjusted" in s
    book={}
    for row in ns[0].xpath(".//tr"):
        cells=[" ".join(x.text_content().split()) for x in row.xpath("./th|./td")]
        if not cells:continue
        z=re.fullmatch(r"([A-Za-z]+)\.?\s+(20\d\d)",cells[0])
        if not z:continue
        m=MONTHS.index(z[1].lower()[:3])+1
        key=int(z[2])*12+m-1
        a,b=[float(c.replace(",","")) for c in cells[1:3]]
        assert key not in book and 1000<a<=b<100000
        book[key]=b
    expected=date.year*12+date.month-2
    assert max(book)==expected and all(expected-j in book for j in range(3))
    return book,expected,gate,explicit


def speed(b,t):
    a=100*(b[t]/b[t-1]-1)
    p=100*(b[t-1]/b[t-2]-1)
    d=a-p
    label="acceleration" if d>=.05 else "deceleration" if d<=-.05 else "steady"
    return dict(growth_pct=round(a,8),accel_pp=round(d,8),word=label)


def asof(records,clock):
    choices=[(x,v) for x,v in records if x<=clock]
    return max(choices)[1] if choices else None


def run(root,out):
    old=datetime(2021,11,23,19,tzinfo=timezone.utc)
    future=datetime(2021,12,29,tzinfo=timezone.utc)
    assert asof([(old,1)],old-timedelta(seconds=1)) is None
    assert asof([(old,1),(future,80)],future-timedelta(seconds=1))==1
    assert asof([(old,1),(future,80)],future)==80
    attempts=json.loads((root/"attempts.json").read_text())
    panel={}
    for d,meta in attempts.items():
        p=root/(d+".html")
        if meta.get("status")!=200 or not p.exists():continue
        raw=p.read_bytes()
        panel[d]=parse(raw,d)
        meta.update(sha256=sha256(raw).hexdigest(),bytes=len(raw))
    dec=panel.get(DATES[-1],({},None,None,None))[0]
    out_rows={};shifts=0
    for day,(b,k,gate,explicit) in panel.items():
        old=speed(b,k)
        new=speed(dec,k) if all(k-i in dec for i in range(3)) else None
        if new and new["word"]!=old["word"]:shifts+=1
        out_rows[day]=dict(reference_month=f"{k//12:04d}-{k%12+1:02d}",source=ROOT+day+"/",
            first_encoding=old,december_vintage=new,threshold_gate_utc=gate.isoformat(),
            explicit_release_eastern=explicit.isoformat() if explicit else None)
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              expected=len(DATES),verified=len(panel),attempts=attempts,rows=out_rows,word_revisions=shifts,fit=False)
    out.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--acquire",action="store_true")
    x=p.parse_args()
    if x.acquire:acquire(x.folder)
    run(x.folder,x.out)
