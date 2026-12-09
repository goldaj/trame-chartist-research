"""Audit a public CPI forecast route without downloading its undivided payload."""
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from urllib.parse import urljoin
from lxml import html
import json,re,sys

PROTOCOL="176d3f57f6feec08b7ffff39a83fe265b9d525ed"
BASE="https://www.clevelandfed.org/"
ARTICLE=BASE+"publications/economic-commentary/2023/ec-202306-real-time-assessment-inflation-nowcasting-cleveland-fed"
LAUNCH=BASE+"collections/press-releases/2014/pr-20140520-inflation-nowcasts-now-available-from-frbc"
NY=ZoneInfo("America/New_York")

def permit(release,origin,issue,forecast_month,month):
    # The bank describes publication around 10 a.m.; margin is a test policy,
    # never a substitute for first actual receipt proof.
    available=issue+timedelta(hours=1)
    return forecast_month==month and available<=origin<release and issue<release

def run(root,out):
    evidence={}
    for name in ("inflation-nowcasting","inflation-charting"):
        path=root/(name+".html")
        raw=path.read_bytes()
        doc=html.fromstring(raw)
        routes=[]
        for x in doc.xpath("//chart-nowcasting"):
            assert x.attrib["data-data-config"]==json.loads(x.attrib["data-properties"])["dataFileUrl"]
            routes.append(dict(endpoint=urljoin(BASE,x.attrib["data-data-config"]),
                               series=x.attrib["data-chart-set-name"],license=x.attrib["data-chart-license"]))
        links=[urljoin(BASE,x) for x in doc.xpath("//a/@href") if "/inflationcharting/" in x and ".zip" in x]
        evidence[name]=dict(bytes=len(raw),sha256=sha256(raw).hexdigest(),routes=routes,chart_archive_links=links)
    monthly=[r for r in evidence["inflation-nowcasting"]["routes"] if r["series"]=="month"]
    assert len(monthly)==1
    hd=(root/"head.txt").read_text()
    n=re.search(r"Content-Length:\s*(\d+)",hd,re.I)
    assert n and re.search("HTTP/2 200",hd,re.I)
    at=lambda day,hh,mm=0:datetime(2021,9,day,hh,mm,tzinfo=NY)
    release=at(14,8,30)
    good=permit(release,at(14,8),at(13,10),"2021-08","2021-08")
    bad_now=permit(release,at(14,8),at(14,10),"2021-08","2021-08")
    bad_old=permit(release,at(14,8),at(13,10),"2021-07","2021-08")
    late=permit(release,at(14,12),at(14,10),"2021-08","2021-08")
    assert good and not bad_now and not late and not bad_old
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=evidence,native_monthly_route=monthly[0],metadata_only=dict(content_length=int(n[1]),
      byte_range_advertised=bool(re.search("Accept-Ranges: bytes",hd,re.I)),http_ok=True),
      sources=[ARTICLE,LAUNCH],fixture=dict(prior_business_day_allowed=good,release_day_after_print_allowed=late,
        wrong_month_allowed=bad_old,not_yet_published_allowed=bad_now),raw_rows_verified=0,fit=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(*map(Path,sys.argv[1:3]))
