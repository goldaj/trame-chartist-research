"""Read the printed US Eastern release time, not PDF metadata."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
import json,re,subprocess
from pathlib import Path
from zoneinfo import ZoneInfo
P="e8768cb93d1245063b51ddf6cbb50b2c444d264a"
BASE="https://www.federalreserve.gov/data/documents/"
DOC={"202004":"042020","202007":"202007","202010":"202010"}
def digest(x):return sha256(x).hexdigest()
def clocks(x):
    m=re.findall(r"^For release at (\d{1,2}:\d{2})\s*([ap])\.m\.\s*ET\s*[-–—]?\s*(\w+ \d{1,2}, 2020)\s*$",x,re.M|re.I)
    assert len(m)==1
    clock,meridiem,d=m[0]
    dt=datetime.strptime(f"{d} {clock}{meridiem.upper()}M","%B %d, %Y %I:%M%p")
    u=dt.replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    gate=u.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
    return dt,u,gate
def run():
    old=Path("daily386")
    metrics=(old/"metrics.json").read_bytes()
    earlier=json.loads(metrics)["editions"]
    root=Path("exotic471/private");ed={}
    for k,j in DOC.items():
        name=f"sloos-{j}-fullreport.pdf";p=root/name
        status,ct,url=(root/(j+".http")).read_text().split();raw=p.read_bytes()
        assert status=="200" and ct=="application/pdf" and url==BASE+name and 0<len(raw)<=2097152
        assert raw.startswith(b"%PDF")
        html=(old/"private"/f"sloos-{k}.htm").read_bytes()
        assert digest(html)==earlier[k]["summary_sha256"] and f"/data/documents/{name}".encode() in html
        text=subprocess.check_output(["pdftotext","-layout","-f","1","-l","1",p,"-"]).decode()
        dt,u,g=clocks(text)
        assert dt.date().isoformat()==earlier[k]["last_update_on_both"]
        em=datetime.strptime(k,"%Y%m").strftime("%B %Y")
        assert em in text
        ed[k]=dict(url=url,pdf_sha256=digest(raw),zone="America/New_York",
                   local_printed=dt.strftime("%Y-%m-%d %H:%M"),
                   printed_release_utc=u.isoformat(),conservative_first_full_hour_utc=g.isoformat())
    assert len({datetime.fromisoformat(x["printed_release_utc"]).hour for x in ed.values()})==2
    return dict(cycle="H1-471",protocol=P,fit=False,first_network_delivery_measured=False,editions=ed,
       d1_measurements_sha256=digest(metrics),implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
