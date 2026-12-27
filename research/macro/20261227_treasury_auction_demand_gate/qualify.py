"""Fetch a bounded official archive and qualify six deterministic witnesses; no market fit."""
import urllib.request,urllib.parse,json,hashlib,datetime,collections,decimal,re,subprocess
from pathlib import Path
import sys
D=Path(sys.argv[1]);D.mkdir(parents=True,exist_ok=True)
URL="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
fields="record_date,cusip,security_type,security_term,original_security_term,auction_date,announcemt_date,issue_date,maturity_date,closing_time_comp,bid_to_cover_ratio,high_yield,avg_med_yield,offering_amt,comp_accepted,primary_dealer_accepted,direct_bidder_accepted,indirect_bidder_accepted,pdf_filenm_comp_results,xml_filenm_comp_results,reopening,inflation_index_security"
q={"filter":"auction_date:gte:2012-01-01,auction_date:lte:2021-12-31,original_security_term:eq:10-Year","fields":fields,"sort":"auction_date,cusip","page[size]":"1000"}
def get(url,p):
    if not p.exists():
        with urllib.request.urlopen(url,timeout=20) as r:p.write_bytes(r.read())
    return p.read_bytes()
raw=get(URL+"?"+urllib.parse.urlencode(q),D/"ten_year.json");data=json.loads(raw);a=data["data"];assert len(a)==data["meta"]["total-count"] and all("2012-01-01"<=x["auction_date"]<="2021-12-31" for x in a)
assert len({(x["cusip"],x["auction_date"]) for x in a})==len(a)
out=[]
for typ in ["No","Yes"]:
    r=[x for x in a if x["inflation_index_security"]==typ];pick=[r[0],next(x for x in r if x["auction_date"]>="2019-01-01"),r[-1]]
    for x in pick:
        f=D/x["pdf_filenm_comp_results"];b=get("https://www.treasurydirect.gov/instit/annceresult/press/preanre/"+x["auction_date"][:4]+"/"+f.name,f)
        s=subprocess.check_output(["pdftotext","-layout",str(f),"-"],text=True)
        p=re.search(r"For Immediate Release[^\n]*\n[^\n]*?([A-Z][a-z]+ \d{1,2}, \d{4})",s);dt=datetime.datetime.strptime(p.group(1),"%B %d, %Y").date().isoformat()
        hi=re.search(r"High Yield\s*\d+\s+([-\d.]+)%",s);med=re.search(r"Median Yield\s*\d+\s+([-\d.]+)%",s);btc=re.search(r"Bid-to-Cover Ratio:[^\n]*?=\s*([\d.]+)",s)
        v=[hi.group(1),med.group(1),btc.group(1)];eq=[decimal.Decimal(vv)==decimal.Decimal(x[k]) for vv,k in zip(v,["high_yield","avg_med_yield","bid_to_cover_ratio"])]
        out.append(dict(auction=x["auction_date"],tips=typ=="Yes",file=f.name,sha=hashlib.sha256(b).hexdigest(),printed_date=dt,date_match=dt==x["auction_date"],value_matches=eq,record_delay=(datetime.date.fromisoformat(x["record_date"])-datetime.date.fromisoformat(x["auction_date"])).days))
print(json.dumps(dict(api_sha=hashlib.sha256(raw).hexdigest(),count=len(a),types=dict(collections.Counter(x["inflation_index_security"] for x in a)),record_eq_issue=sum(x["record_date"]==x["issue_date"] for x in a),announcement_lag=dict(collections.Counter((datetime.date.fromisoformat(x["auction_date"])-datetime.date.fromisoformat(x["announcemt_date"])).days for x in a)),witnesses=out),indent=2))
