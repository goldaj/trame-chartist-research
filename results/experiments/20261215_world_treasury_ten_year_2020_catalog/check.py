from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from datetime import datetime
import json,re,subprocess,xml.etree.ElementTree as ET
BASE="https://www.treasurydirect.gov"
FALLBACK={"20200108":"912828YS3","20200212":"912828Z94","20200311":"912828Z94","20200407":"912828Z94","20200512":"912828ZQ6","20200609":"912828ZQ6","20200708":"912828ZQ6","20200812":"91282CAE1","20200909":"91282CAE1","20201007":"91282CAE1","20201110":"91282CAV3","20201209":"91282CAV3"}
NAMES="R_20200212_1 R_20200407_3 R_20200512_3 R_20200609_3 R_20200812_3 R_20200909_3 R_20201007_3 R_20201110_1 R_20201209_3".split()
for date in ("20200108","20200311","20200708"):
    NAMES.extend(f"R_{date}_{j}" for j in range(1,5))
def get(u, secs, lim):
    r=subprocess.run(["curl","-fsSL","--max-time",str(secs),"--max-filesize",str(lim),u],capture_output=True,timeout=secs+2)
    return r
def fetch(item):
    n,cusip=item
    url=BASE+"/xml/"+n+".xml"
    r=get(url,5,120000)
    if r.returncode:return n,{"status":"fetch_error","error":r.stderr.decode(errors="replace").strip()[:140]}
    if b"<!DOCTYPE" in r.stdout.upper():return n,{"status":"unexpected_doctype"}
    try:
        root=ET.fromstring(r.stdout)
    except ET.ParseError:
        return n,{"status":"not_xml"}
    d={z.tag.split("}")[-1]:(z.text or "").strip() for z in root.iter() if not len(z)}
    if d.get("CUSIP")!=cusip or d.get("AuctionDate","").replace("-","")!=n[2:10] or d.get("SecurityType")!="NOTE" or d.get("InflationIndexSecurity")!="N":return n,{"status":"other_auction"}
    keep="CUSIP AuctionDate OriginalIssueDate AnnouncementDate IssueDate MaturityDate CompetitiveClosingTime ReleaseTime".split()
    content={k:v for k,v in d.items() if re.search(r'(HighYield|BidToCover|(?:PrimaryDealer|DirectBidder|IndirectBidder).*Accepted)',k,re.I) and v}
    return n,{"status":"ok","url":url,"sha256":sha256(r.stdout).hexdigest(),"fields":{k:d[k] for k in keep if k in d},"result_field_names":sorted(content)}
def main():
    caturl=BASE+"/TA_WS/securities/search?"+urlencode({"startdate":"2020-01-01","enddate":"2020-12-31","format":"json","type":"Note"})
    r=get(caturl,7,1500000)
    cat=dict(url=caturl,exit_code=r.returncode)
    if r.returncode:cat["error"]=r.stderr.decode(errors="replace").strip()[:140]
    else:
        try:
            a=json.loads(r.stdout)
            cat["json_type"]=type(a).__name__
            if isinstance(a,list):
                cat.update(rows=len(a),sha256=sha256(r.stdout).hexdigest())
                cat["span"]=sorted({str(k.get("auctionDate",""))[:10] for k in a if isinstance(k,dict)})[::max(1,len(a)-1)]
                cat["original_term_fields"]=sorted({k for j in a if isinstance(j,dict) for k in j if "original" in k.lower() and "term" in k.lower()})
        except (ValueError,TypeError):
            cat["parse"]="not_json"
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows=dict(ex.map(fetch,[(n,FALLBACK[n[2:10]]) for n in NAMES]))
    ok={k:v for k,v in rows.items() if v["status"]=="ok"}
    missing={k[2:10] for k in rows}-{k[2:10] for k in ok}
    retry=[(n,FALLBACK[n[2:10]]) for n,m in rows.items() if n[2:10] in missing and "timed out" in m.get("error","")]
    with ThreadPoolExecutor(max_workers=4) as ex:
        ret=dict(ex.map(fetch,retry))
    ok.update({k:v for k,v in ret.items() if v["status"]=="ok"})
    assert len({k[2:10] for k in ok})==len(ok)
    for v in ok.values():
        u=v["fields"]
        assert datetime.strptime(u["CompetitiveClosingTime"],"%H:%M")<=datetime.strptime(u["ReleaseTime"],"%H:%M")
    print(json.dumps({"catalog":cat,"verified":ok,"candidate_outcomes":{k:v for k,v in rows.items() if v["status"]!="ok"},"retry_outcomes":ret},indent=2))
if __name__=="__main__":main()
