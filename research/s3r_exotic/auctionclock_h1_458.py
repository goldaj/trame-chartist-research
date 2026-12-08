"""Audit two Treasury auction results for their historical availability."""
import argparse,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlparse
P="24bf4816aff648ea13ade2174f9c164b314861ac"
F="cusip:eq:91282CDJ7,comp_auction_close_date:in:(2021-11-09,2021-12-08)"
BASE="https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/"
FILES={"nov":(BASE+"R_20211109_1.pdf","November 09, 2021","10-Year Note"),
       "dec":(BASE+"R_20211208_2.pdf","December 08, 2021","9-Year 11-Month Note")}
API="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/treasury_securities_auctions_v2"

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    def get(job):
        k,ext,url,extra=job
        dest=root/(k+"."+ext);st=root/(k+".http")
        proc=subprocess.run(["curl","-sSL","--max-filesize","524288","--max-time","12",
            "-o",str(dest),"-w","%{http_code} %{url_effective}\n",*extra,url],capture_output=True,check=True)
        st.write_bytes(proc.stdout)
    jobs=[(k,"pdf",v[0],[]) for k,v in FILES.items()]+[("api","json",API,["-G","--data-urlencode","filter="+F])]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(get,jobs))

def inspect(root):
    h={}
    for k,path in [*((k,url) for k,(url,_,_) in FILES.items()),("api",API)]:
        status,url=(root/(k+".http")).read_text().split()
        assert status=="200" and urlparse(url)._replace(query="").geturl()==path
        h[k]=status
    ratios={};pdfs={}
    for k,(url,dt,term) in FILES.items():
        p=root/(k+".pdf");raw=p.read_bytes()
        assert 0<len(raw)<=524288 and raw.startswith(b"%PDF")
        t=subprocess.check_output(["pdftotext","-layout",p,"-"]).decode()
        info=subprocess.check_output(["pdfinfo",p]).decode()
        assert dt in t and term in t and "91282CDJ7" in t and "For Immediate Release" in t
        m=re.search(r"Bid-to-Cover Ratio:.*?= (\d+\.\d+)",t)
        ratios[k]=float(m[1])
        pdfs[k]=dict(url=url,sha256=sha256(raw).hexdigest(),printed_date=dt,term=term,
           bid_to_cover=ratios[k],declared_clock_strings=re.findall(r"\b\d{1,2}:\d{2}(?::\d{2})?\b",t),
           creation_metadata_present=bool(re.search(r"^CreationDate:",info,re.M)))
    raw=(root/"api.json").read_bytes()
    assert 0<len(raw)<=524288
    a=json.loads(raw);dates=("2021-11-09","2021-12-08")
    rows=a["data"];labels=a["meta"]["labels"]
    assert all(r["cusip"]=="91282CDJ7" and r["comp_auction_close_date"] in dates for r in rows)
    checks={r["comp_auction_close_date"]:float(r["bid_to_cover_ratio"])==ratios[k] for r in rows for
            k,d in zip(("nov","dec"),dates) if r["comp_auction_close_date"]==d}
    return dict(cycle="H1-458",protocol=P,pdfs=pdfs,fit=False,hour_verified=False,
      api=dict(endpoint=API,filter=F,status=h["api"],sha256=sha256(raw).hexdigest(),rows=len(rows),
        competitive_close_label=labels.get("comp_auction_close_time"),
        result_date_time_field_candidates=sorted(k for k in labels if re.search(r"result.*(?:date|time)|(?:date|time).*result",k)),
        ratio_matches=checks),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("exotic458/private")
    if a.fetch:fetch(root)
    print(json.dumps(inspect(root),sort_keys=True,indent=2))
