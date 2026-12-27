import json,hashlib,datetime,collections,decimal,re,subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=Path(sys.argv[1]);raw=(D/"ten_year.json").read_bytes();assert hashlib.sha256(raw).hexdigest()=="c89912dee8595dc65b5294d2e19731ff369289e8370d1d21014a2a6b1c8a1d8d"
data=json.loads(raw)["data"];assert len(data)==182 and all("2012-01-01"<=x["auction_date"]<="2021-12-31" for x in data)
# Select from explicit verified ledger, not filesystem presence. Retry two incomplete once.
verified=set(json.loads(Path(sys.argv[2]).read_text())["verified"])
retry_names={"R_20140312_1.pdf","R_20140409_1.pdf"}
retry=[x for x in data if x["pdf_filenm_comp_results"] in retry_names and x["pdf_filenm_comp_results"] not in verified]
pick=[]
for typ in ["No","Yes"]:
    a=[x for x in data if x["inflation_index_security"]==typ and x["pdf_filenm_comp_results"] not in verified|retry_names]
    pick+=a[:5]
def check(x):
    f=D/x["pdf_filenm_comp_results"];url="https://www.treasurydirect.gov/instit/annceresult/press/preanre/"+x["auction_date"][:4]+"/"+f.name
    out=dict(auction=x["auction_date"],tips=x["inflation_index_security"]=="Yes",file=f.name,url=url)
    z=subprocess.run(["curl","-sS","-L","--max-time","12" if x["pdf_filenm_comp_results"] in retry_names else "8","--fail",url,"-o",str(f),"-w","%{http_code}"],capture_output=True,text=True)
    out.update(http=z.stdout,code=z.returncode)
    if z.returncode:return out
    b=f.read_bytes();out["sha"]=hashlib.sha256(b).hexdigest()
    try:
        s=subprocess.check_output(["pdftotext","-layout",str(f),"-"],text=True)
        p=re.search(r"For Immediate Release[^\n]*\n[^\n]*?([A-Z][a-z]+ \d{1,2}, \d{4})",s);dt=datetime.datetime.strptime(p.group(1),"%B %d, %Y").date().isoformat()
        hi=re.search(r"High Yield\s*\d+\s+([-\d.]+)%",s);med=re.search(r"Median Yield\s*\d+\s+([-\d.]+)%",s);btc=re.search(r"Bid-to-Cover Ratio:[^\n]*?=\s*([\d.]+)",s)
        v=[hi.group(1),med.group(1),btc.group(1)];eq=[decimal.Decimal(vv)==decimal.Decimal(x[k]) for vv,k in zip(v,["high_yield","avg_med_yield","bid_to_cover_ratio"])]
        dealer={}
        for label,field in [("Primary Dealer","primary_dealer_accepted"),("Direct Bidder","direct_bidder_accepted"),("Indirect Bidder","indirect_bidder_accepted"),("Total Competitive","comp_accepted")]:
            p2=re.search(r"^\s*"+label+r"\s*\d*\s*\$([\d,]+)\s+\$([\d,]+)",s,re.M)
            dealer[field]=None if p2 is None else decimal.Decimal(p2.group(2).replace(",",""))==decimal.Decimal(x[field])
        out.update(printed_date=dt,date_match=dt==x["auction_date"],value_matches=eq,dealer_matches=dealer)
    except Exception as e:out["parse_error"]=type(e).__name__
    return out
# Bound concurrency to two read requests; no retries, pause if service fails.
out=[check(x) for x in retry]
with ThreadPoolExecutor(max_workers=2) as ex:out+=list(ex.map(check,pick))
print(json.dumps(dict(batch=len(pick)+len(retry),results=out),indent=2))
