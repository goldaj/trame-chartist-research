"""Reconcile printed Fed clocks and archived 2017 HTML dates."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from urllib.parse import urljoin
from zoneinfo import ZoneInfo
import argparse,json,re,subprocess
P="813cb837b5ac20c53b41bc36e3bd847f931565cd"
DOC={"2017-01":"201702","2017-04":"201705","2017-07":"201708","2017-10":"201710"}
def digest(x):return sha256(x).hexdigest()
def clocks(x):
    m=re.findall(r"^For release at (\d{1,2}:\d{2})\s*([ap])\.m\.\s*ET\s*[-–—]?\s*(\w+ \d{1,2}, 2017)\s*$",x,re.M|re.I)
    if len(m)!=1:return None
    clock,meridiem,d=m[0]
    dt=datetime.strptime(f"{d} {clock}{meridiem.upper()}M","%B %d, %Y %I:%M%p")
    u=dt.replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    return dt,u,u.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
def run(fetch):
    old=Path("daily392")
    b=(old/"metrics.json").read_bytes()
    earlier=json.loads(b)["editions"]
    root=Path("exotic477/private");root.mkdir(parents=True,exist_ok=True)
    ed={}
    for k,j in DOC.items():
        h=(old/"private"/f"summary-{j}.htm").read_bytes()
        e=earlier[k];assert digest(h)==e["summary_sha256"]
        refs=set(re.findall(r'href="([^"]*fullreport\.pdf)"',h.decode("utf-8-sig",errors="replace"),re.I))
        assert len(refs)==1
        url=urljoin(e["summary"],next(iter(refs)))
        assert url.startswith("https://www.federalreserve.gov/")
        p=root/(j+".pdf");meta=root/(j+".http")
        if fetch:
            r=subprocess.run(["curl","-sSL","--max-filesize","2097152","--max-time","12",
                                  "-o",str(p),"-w","%{http_code} %{content_type} %{url_effective}\n",url],
                                 capture_output=True,check=True)
            meta.write_bytes(r.stdout)
        status,ct,actual=meta.read_text().split();raw=p.read_bytes()
        assert status=="200" and ct=="application/pdf" and actual==url and 0<len(raw)<=2097152 and raw.startswith(b"%PDF")
        txt=subprocess.check_output(["pdftotext","-layout","-f","1","-l","1",p,"-"]).decode()
        good=clocks(txt)
        x=dict(url=url,pdf_sha256=digest(raw),zone="America/New_York" if good else None)
        if good:
            dt,u,g=good;d=dt.date().isoformat()
            x.update(local_printed=dt.strftime("%Y-%m-%d %H:%M"),
                     matches_table=d==e["table_last_update"],matches_summary=d==e["summary_last_update"],
                     printed_release_utc=u.isoformat(),conservative_first_full_hour_utc=g.isoformat())
        else:x["status"]="missing_explicit_clock"
        ed[k]=x
    return dict(cycle="H1-477",protocol=P,fit=False,first_network_delivery_measured=False,editions=ed,
       d1_measurements_sha256=digest(b),implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.fetch),sort_keys=True,indent=2))
