"""Bounded Treasury auction data and contemporaneous public release comparison."""
import argparse,json,re,subprocess
from datetime import date,timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from research.token_grammar.refugeopen_h1 import NoRedirect

PROTOCOL="c8bc2c331186f413e11c0bbe478dd0a8e861fff8"
FIELDS=["cusip","auction_date","issue_date","security_type","security_term",
        "bid_to_cover_ratio","comp_accepted","primary_dealer_accepted"]
BASE="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?"
API=BASE+urlencode({"fields":",".join(FIELDS),
                    "filter":"auction_date:gte:2019-01-01,auction_date:lte:2019-03-31,security_type:eq:Note,security_term:eq:7-Year",
                    "sort":"auction_date","page[size]":6})
PDF="https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190328_3.pdf"

def acquire(url,path,limit):
    try:
        try:
            fd=build_opener(NoRedirect()).open(Request(url,headers={"User-Agent":"TRAME-historical-research/1.0"}),timeout=12)
        except HTTPError as exc:
            fd=exc
        with fd:
            r=fd.read(limit+1)
            m=dict(status=fd.code)
            if len(r)<=limit: path.write_bytes(r)
            else: m["limit_exceeded"]=True
        return m
    except (TimeoutError,URLError,OSError) as exc:
        return dict(error=type(exc).__name__)

def reduce_api(raw):
    obj=json.loads(raw)
    r=obj["data"]
    assert isinstance(r,list) and len(r)<=6 and int(obj["meta"]["total-count"])==len(r)
    out={}
    prev=""
    for v in r:
        uid=v["cusip"]; d=v["auction_date"]
        assert uid not in out and re.fullmatch(r"[A-Z0-9]{9}",uid)
        assert prev<d<=v["issue_date"] and "2019-01-01"<=d<="2019-03-31"
        assert v["security_type"]=="Note" and v["security_term"]=="7-Year"
        cover,comp,dealer=(Decimal(v[k]) for k in FIELDS[-3:])
        assert 1<cover<10 and 0<=dealer<=comp and comp>0
        out[uid]=dict(day=d,bid_to_cover=float(cover),dealer_share_pct=float(100*dealer/comp))
        prev=d
    return out

def reduce_pdf(path):
    v=subprocess.run(["pdftotext","-layout",str(path),"-"],capture_output=True,check=True,timeout=8).stdout.decode()
    assert "For Immediate Release" in v and "March 28, 2019" in v and "7-Year Note" in v and "9128286L9" in v
    cover=re.search(r"Bid-to-Cover Ratio:[^\n]*=\s*(\d+\.\d+)",v)
    def accepted(label):
        row=next(l for l in v.splitlines() if l.strip().startswith(label))
        amount=int(re.findall(r"\$([\d,]+)",row)[-1].replace(",",""))
        assert amount>0
        return amount
    d=date(2019,3,28)
    return dict(cusip="9128286L9",day=str(d),bid_to_cover=float(cover[1]),
                dealer_share_pct=100*accepted("Primary Dealer")/accepted("Total Competitive"),
                next_utc_day=str(d+timedelta(days=1)),exact_hour_known=False)

def run(root,out,replay):
    root.mkdir(exist_ok=True,parents=True)
    data={}
    for name,url,cap in (("api",API,32768),("pdf",PDF,131072)):
        mp=root/(name+".meta")
        bp=root/(name+".body")
        if not replay and not mp.exists(): mp.write_text(json.dumps(acquire(url,bp,cap)))
        x=data[name]=json.loads(mp.read_text())
        if bp.exists():
            raw=bp.read_bytes()
            x.update(bytes=len(raw),body_sha256=sha256(raw).hexdigest())
            if x["status"]==200:
                try: x["result"]=reduce_api(raw) if name=="api" else reduce_pdf(bp)
                except (KeyError,ValueError,TypeError,IndexError,StopIteration,AssertionError,subprocess.SubprocessError) as e:
                    x["qualification_error"]=type(e).__name__
    p=data["pdf"].get("result",{})
    a=data["api"].get("result",{}).get(p.get("cusip"),{})
    same=bool(p and a and p["day"]==a["day"] and p["bid_to_cover"]==a["bid_to_cover"]
              and abs(p["dealer_share_pct"]-a["dealer_share_pct"])<1e-10)
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           concordance=same,trained=False,**data)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(out.read_text())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    x=p.parse_args()
    run(x.private,x.out,x.replay)
