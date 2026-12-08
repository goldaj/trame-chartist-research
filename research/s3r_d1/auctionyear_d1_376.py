"""Audit whether ten-year Treasury auction fields suffice to form demand ratios."""
import argparse,json,re,subprocess
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlparse
P="6a5da22d464376d9298ff8e1726a7809a11dbc56"
U="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
F="auction_date:gte:2021-01-01,auction_date:lte:2021-12-31,security_type:eq:Note,original_security_term:eq:10-Year"

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    res=subprocess.run(["curl","-sSLG","--max-filesize","524288","--max-time","15",
        "-o",str(root/"body.json"),"-w","%{http_code} %{url_effective}\n","--data-urlencode","filter="+F,
        "--data-urlencode","page[size]=60",U],capture_output=True,check=True)
    (root/"status.http").write_bytes(res.stdout)

def run(root):
    raw=(root/"body.json").read_bytes()
    status,url=(root/"status.http").read_text().split()
    assert urlparse(url)._replace(query="").geturl()==U and 0<len(raw)<=524288
    out=dict(cycle="D1-376",protocol=P,fit=False,hour_verified=False,http=int(status),
             endpoint=U,filter=F,sha256=sha256(raw).hexdigest(),
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    if status!="200":return out
    a=json.loads(raw);rows=a["data"]
    assert all(r["auction_date"].startswith("2021-") and r["security_type"]=="Note" and
               r["original_security_term"]=="10-Year" for r in rows)
    d=[r["auction_date"] for r in rows];assert len(set(d))==len(d)
    m=Counter(x[:7] for x in d)
    cols=("primary_dealer_accepted","direct_bidder_accepted","indirect_bidder_accepted")
    shares={k:[] for k in cols};part=ratio=pdf=xml=0;bad=[]
    matched=0
    known={r["auction_date"]:r for r in json.loads(Path("daily374/private/legacy.json").read_text())["data"]}
    for r in rows:
        day=r["auction_date"]
        if day in known:
            matched+=all(r[k]==known[day][k] for k in ("cusip","bid_to_cover_ratio","xml_filenm_comp_results"))
        pdf+=bool(re.fullmatch(r"R_\d{8}_\d+\.pdf",r.get("pdf_filenm_comp_results") or ""))
        xml+=bool(re.fullmatch(r"R_\d{8}_\d+\.xml",r.get("xml_filenm_comp_results") or ""))
        def dec(k):return Decimal(r[k])
        a0=dec("comp_accepted")
        partition=sum(dec(k) for k in cols)==a0
        cover=(dec("total_tendered")-dec("soma_tendered"))/(dec("total_accepted")-dec("soma_accepted"))
        check=round(cover,2)==dec("bid_to_cover_ratio")
        ratio+=check;part+=partition
        if not check or not partition:
            bad.append(dict(cover_matches=check,partition_matches=partition))
        for k in cols:shares[k].append(float(100*dec(k)/a0))
    return dict(out,rows=len(rows),total_count=a.get("meta",{}).get("total-count"),
        monthly_counts=dict(sorted(m.items())),inflation_indexed_counts=dict(Counter(r["inflation_index_security"] for r in rows)),
        unique_cusips=len({r["cusip"] for r in rows}),
        reopening_counts=dict(Counter(r["reopening"] for r in rows)),known_pdf_api_matches=matched,
        bidder_partition_matches=part,cover_excluding_soma_matches=ratio,issues=bad,
        with_pdf_name=pdf,with_xml_name=xml,shares_pct={k:[min(v),max(v)] for k,v in shares.items() if v})
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("daily376/private")
    if a.fetch:fetch(root)
    print(json.dumps(run(root),sort_keys=True,indent=2))
