"""Read the printed US Eastern release time, not PDF metadata."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
import argparse,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo
P="fab4ce5cfc0165ece49c7fd3c61838e7aa7c7343"
BASE="https://www.federalreserve.gov/data/documents/"
DOC={k:k for k in ("201801","201804","201807","201810")}
def digest(x):return sha256(x).hexdigest()
def clocks(x):
    m=re.findall(r"^For release at (\d{1,2}:\d{2})\s*([ap])\.m\.\s*ET\s*[-–—]?\s*(\w+ \d{1,2}, 2018)\s*$",x,re.M|re.I)
    assert len(m)==1
    clock,meridiem,d=m[0]
    dt=datetime.strptime(f"{d} {clock}{meridiem.upper()}M","%B %d, %Y %I:%M%p")
    u=dt.replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    gate=u.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
    return dt,u,gate
def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    def get(j):
        name=f"sloos-{j}-fullreport.pdf"
        p=subprocess.run(["curl","-sSL","--max-filesize","2097152","--max-time","12",
            "-o",str(root/name),"-w","%{http_code} %{content_type} %{url_effective}\n",BASE+name],
            capture_output=True,check=True)
        (root/(j+".http")).write_bytes(p.stdout)
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(get,DOC.values()))

def april_check(root,old,earlier):
    p=root/"sloos-201804-fullreport.pdf"
    source=subprocess.check_output(["pdftotext","-layout",p,"-"]).decode()
    labels=("Tightened considerably","Tightened somewhat","Remained basically unchanged",
            "Eased somewhat","Eased considerably","Total")
    raw=(old/"private"/"sloos-201804-table1.htm").read_bytes()
    assert digest(raw)==earlier["201804"]["table_sha256"]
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

def run():
    old=Path("daily391")
    metrics=(old/"metrics.json").read_bytes()
    earlier=json.loads(metrics)["editions"]
    root=Path("exotic476/private");ed={}
    for k,j in DOC.items():
        name=f"sloos-{j}-fullreport.pdf";p=root/name
        status,ct,url=(root/(j+".http")).read_text().split();raw=p.read_bytes()
        assert status=="200" and ct=="application/pdf" and url==BASE+name and 0<len(raw)<=2097152
        assert raw.startswith(b"%PDF")
        html=(old/"private"/(f"sloos-{k}.htm" if k!="201801" else "sloos-201802.htm")).read_bytes()
        assert digest(html)==earlier[k]["summary_sha256"] and f"/data/documents/{name}".encode() in html
        text=subprocess.check_output(["pdftotext","-layout","-f","1","-l","1",p,"-"]).decode()
        dt,u,g=clocks(text)
        d=dt.date().isoformat()
        em=datetime.strptime(k,"%Y%m").strftime("%B %Y")
        assert em in text
        ed[k]=dict(url=url,pdf_sha256=digest(raw),zone="America/New_York",
                   local_printed=dt.strftime("%Y-%m-%d %H:%M"),
                   matches_table=d==earlier[k]["table_last_update"],matches_summary=d==earlier[k]["summary_last_update"],
                   printed_release_utc=u.isoformat(),conservative_first_full_hour_utc=g.isoformat())
    assert len({datetime.fromisoformat(x["printed_release_utc"]).hour for x in ed.values()})==2
    return dict(cycle="H1-476",protocol=P,fit=False,first_network_delivery_measured=False,editions=ed,
       april_all_respondent_counts=april_check(root,old,earlier),d1_measurements_sha256=digest(metrics),implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    if a.fetch:fetch(Path("exotic476/private"))
    print(json.dumps(run(),sort_keys=True,indent=2))
