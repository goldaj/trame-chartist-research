"""Close the 2019 Treasury result pair and distinguish floating/fixed notes."""
import json,re,subprocess
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from auctionpairs_h1_464 import minute
P="af9cd52a4441124bd4fcf6ca75a13bfef6d014d1"
D="2019-01-29"
B="https://www.treasurydirect.gov/"
S="R_20190129_1"
def digest(x):return sha256(x).hexdigest()
def run():
    before=Path("exotic464")
    root=Path("exotic467/private")
    rows={r["original_security_term"]:r for r in json.loads(Path("daily379/private/body.json").read_text())["data"]
          if r["auction_date"]==D and r["original_security_term"] in ("2-Year","7-Year")}
    assert len(rows)==2
    checks=json.loads((before/"metrics.json").read_text())["events"][D]["tenors"]
    out={}
    for term,r in rows.items():
        name=r["xml_filenm_comp_results"];url=B+"xml/"+name;k=term=="2-Year"
        p=root if k else before/"private"
        h=name+".http"
        status,*c,actual=(p/h).read_text().split();raw=(p/name).read_bytes()
        assert status=="200" and c[0] in ("text/xml","application/xml") and actual==url
        assert 0<len(raw)<=524288 and all(w not in raw for w in (b"<!DOCTYPE",b"<!ENTITY"))
        b=digest(raw);x=ET.fromstring(raw)
        if not k:assert b==checks[term]["sha256"]
        f={n.tag.split("}")[-1]:n.text for n in x.iter() if len(n)==0 and n.text}
        assert f["CUSIP"]==r["cusip"] and f["AuctionDate"]==D
        assert Decimal(f["BidToCoverRatio"])==Decimal(r["bid_to_cover_ratio"])
        a,b_=[f[j] for j in ("CompetitiveClosingTime","ReleaseTime")]
        assert minute(a) is not None and minute(b_) is not None
        out[term]=dict(xml=url,sha256=b,close=a,release=b_,bid_to_cover=str(Decimal(f["BidToCoverRatio"])),
                      floating_rate=f.get("FloatingRate"),format_explicit_zone=False)
    pp=root/(S+".pdf")
    assert (root/(S+".pdf.http")).read_text().split()[:2]==["200","application/pdf"]
    text=subprocess.check_output(["pdftotext","-layout",pp,"-"]).decode()
    m=re.search(r"Bid-to-Cover Ratio:.*?= (\d+\.\d+)",text)
    assert m and Decimal(m[1])==Decimal(out["2-Year"]["bid_to_cover"])
    assert "January 29, 2019" in text and "2-Year FRN" in text and rows["2-Year"]["cusip"] in text
    assert out["2-Year"]["floating_rate"]=="Y" and out["7-Year"]["floating_rate"]=="N"
    a,b=(out[t] for t in ("2-Year","7-Year"))
    return dict(cycle="H1-467",protocol=P,fit=False,qualified_utc_join=False,events=out,
      publication_difference_minutes=minute(b["release"])-minute(a["release"]),
      close_difference_minutes=minute(b["close"])-minute(a["close"]),
      pdf_two_year_sha256=digest(pp.read_bytes()),pdf_ratio_and_rate_type_match=True,
      implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
