"""Cross-check Treasury Fiscal Data archival coverage on two known auctions."""
import argparse,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlparse
P="3659910160f046be8771afb4fb7483f6162ebabc"
END="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/"
CUSIP="91282CDJ7"
DATES={"2021-11-09":("nov","2.35"),"2021-12-08":("dec","2.43")}
QUERIES={"legacy":("auctions_query",f"cusip:eq:{CUSIP},auction_date:in:(2021-11-09,2021-12-08)"),
    "updated_2021":("treasury_securities_auctions_v2",f"cusip:eq:{CUSIP},record_date:gte:2021-01-01,record_date:lte:2021-12-31")}

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    def get(job):
        k,(endpoint,f)=job
        dst=root/(k+".json")
        res=subprocess.run(["curl","-sSLG","--max-filesize","524288","--max-time","12",
            "-o",str(dst),"-w","%{http_code} %{url_effective}\n","--data-urlencode","filter="+f,
            END+endpoint],capture_output=True,check=True)
        (root/(k+".http")).write_bytes(res.stdout)
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(get,QUERIES.items()))

def run(root):
    old=Path("exotic458/private"); pdfs={}
    for d,(slug,r) in DATES.items():
        p=old/(slug+".pdf")
        t=subprocess.check_output(["pdftotext","-layout",p,"-"]).decode()
        assert CUSIP in t and Decimal(re.search(r"Bid-to-Cover Ratio:.*?= (\d+\.\d+)",t)[1])==Decimal(r)
        pdfs[d]=sha256(p.read_bytes()).hexdigest()
    stats={}
    for k,(endpoint,f) in QUERIES.items():
        status,url=(root/(k+".http")).read_text().split(); raw=(root/(k+".json")).read_bytes()
        assert urlparse(url)._replace(query="").geturl()==END+endpoint and 0<len(raw)<=524288
        s=dict(http=int(status),endpoint=END+endpoint,filter=f,sha256=sha256(raw).hexdigest())
        if status=="200":
            x=json.loads(raw);rows=x["data"];labels=x["meta"]["labels"]
            assert all(y["cusip"]==CUSIP for y in rows)
            s.update(row_count=len(rows),schema_clock_fields=sorted(field for field in labels if "time" in field))
            named=[];seen=set()
            for y in rows:
                d=y.get("auction_date") or y.get("comp_auction_close_date")
                if k=="legacy":assert d in DATES and d not in seen
                else: assert y["record_date"].startswith("2021-")
                seen.add(d)
                if d in DATES:
                    r=y.get("bid_to_cover_ratio")
                    named.append(dict(auction_date=d,bid_to_cover_matches_pdf=(
                        Decimal(r)==Decimal(DATES[d][1]) if r and r!="null" else None),
                       competitive_clock_fields={name:y.get(name) for name in y if "comp" in name and "time" in name},
                       result_xml_candidates=sorted(str(value) for name,value in y.items()
                            if "xml" in name and "result" in name and value not in (None,"null",""))))
            s["matched_events"]=sorted(named,key=lambda a:a["auction_date"])
        stats[k]=s
    return dict(cycle="D1-374",protocol=P,original_pdfs_sha256=pdfs,fit=False,publication_hour_verified=False,
        requests=stats,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("daily374/private")
    if a.fetch:fetch(root)
    print(json.dumps(run(root),sort_keys=True,indent=2))
