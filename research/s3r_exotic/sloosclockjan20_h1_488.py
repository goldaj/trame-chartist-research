"""Verify date, clock and sample counts in the January 2020 Fed release."""
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
import argparse,json,re,subprocess
P="87d6e619d0de07c712a9f1b7b8f2fc82a6c99f6d"
NAME="sloos-202001-fullreport.pdf"
URL="https://www.federalreserve.gov/data/documents/"+NAME
def digest(x):return sha256(x).hexdigest()
def clocks(x):
    m=re.findall(r"^For release at (\d{1,2}:\d{2})\s*([ap])\.m\.\s*ET\s*[-–—]?\s*(\w+ \d{1,2}, 2020)\s*$",x,re.M|re.I)
    assert len(m)==1
    clock,meridiem,d=m[0]
    dt=datetime.strptime(f"{d} {clock}{meridiem.upper()}M","%B %d, %Y %I:%M%p")
    u=dt.replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    gate=u.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
    return dt,u,gate
def check_jan(root,old,earlier):
    p=root/"sloos-202001-fullreport.pdf"
    source=subprocess.check_output(["pdftotext","-layout",p,"-"]).decode()
    labels=("Tightened considerably","Tightened somewhat","Remained basically unchanged",
            "Eased somewhat","Eased considerably","Total")
    raw=(old/"private"/"sloos-202001-table-1.htm").read_bytes()
    assert digest(raw)==earlier["202001"]["table_sha256"]
    h=raw.decode("utf-8-sig");data={}
    for i,heading in enumerate(("A. Standards for large and middle-market firms",
                                "B. Standards for small firms"),1):
        m=[x for x in source.split(heading)[1:] if "All Respondents" in x[:500]]
        assert len(m)==1
        segment=m[0].split("Total",1)
        assert len(segment)==2
        segment=segment[0]+"Total"+segment[1].splitlines()[0]
        pdf=[];web=[]
        for j,label in enumerate(labels):
            a=re.findall(r"^"+re.escape(label)+r" +([0-9]+) ",segment,re.M)
            rid=f"t1-{i}-"+(str(j+1) if j<5 else "t")
            b=re.findall(fr'<td[^>]*headers="t1-{i}-col1 t1-{i}-col1-b {rid}"[^>]*>\s*([0-9]+)\s*</td>',h)
            assert len(a)==len(b)==1
            pdf.append(int(a[0]));web.append(int(b[0]))
        assert sum(pdf[:-1])==pdf[-1] and sum(web[:-1])==web[-1]
        data[str(i)]=dict(pdf=pdf,html=web,identical=pdf==web)
    return data


def run(fetch):
    old=Path("daily403");metrics=(old/"metrics.json").read_bytes()
    earlier=json.loads(metrics)["editions"]
    e=earlier["202001"]
    assert e["pdf_urls"]==[URL] and e["comparable"] and not earlier["202009"]["comparable"]
    root=Path("exotic488/private");root.mkdir(exist_ok=True,parents=True)
    p=root/NAME;meta=root/"status.txt"
    if fetch:
        c=subprocess.run(["curl","-sSL","--max-filesize","2097152","--max-time","12",
            "-o",str(p),"-w","%{http_code} %{content_type} %{url_effective}\n",URL],
            capture_output=True,check=True)
        meta.write_bytes(c.stdout)
    status,kind,actual=meta.read_text().split();raw=p.read_bytes()
    assert status=="200" and kind=="application/pdf" and actual==URL and raw.startswith(b"%PDF") and 0<len(raw)<=2097152
    txt=subprocess.check_output(["pdftotext","-layout","-f","1","-l","1",p,"-"]).decode()
    dt,u,g=clocks(txt)
    d=dt.date().isoformat()
    return dict(cycle="H1-488",protocol=P,fit=False,first_network_delivery_measured=False,pdf_sha256=digest(raw),
       source_audit_sha256=digest(metrics),implementation_sha256=digest(Path(__file__).read_bytes()),
       printed_release_utc=u.isoformat(),conservative_first_full_hour_utc=g.isoformat(),url=URL,
       matches_summary=d==e["summary_last_update"],matches_table=d==e["table_last_update"],
       table_matches=check_jan(root,old,earlier))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.fetch),sort_keys=True,indent=2))
