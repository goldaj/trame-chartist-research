"""WORLD: extend old auction ladder with 2015–16 primary source, date-level only."""
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from collections import Counter
import json,sys,re
from hashlib import sha256
URL="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
F="auction_date:gte:2015-01-01,auction_date:lte:2016-12-31,security_type:eq:Note,inflation_index_security:eq:No,original_security_term:in:(2-Year,7-Year,10-Year)"
C="auction_date,cusip,original_security_term,security_term,reopening,xml_filenm_comp_results,bid_to_cover_ratio"
def main(root):
    root.mkdir(exist_ok=True,parents=True);path=root/"body.json"
    u=URL+"?"+urlencode({"filter":F,"fields":C,"page[size]":250})
    if path.exists():raw=path.read_bytes()
    else:
        with urlopen(u,timeout=10) as f:raw=f.read(524288)
    j=json.loads(raw);a=j["data"]
    assert len(a)==int(j["meta"]["total-count"])>0
    assert len(set((x["cusip"],x["auction_date"]) for x in a))==len(a)
    out={}
    for x in a:
        d=x["auction_date"];assert "2015-01-01"<=d<="2016-12-31"
        q=out.setdefault(x["original_security_term"],Counter())
        q["n"]+=1;q["reopened"]+=x["reopening"]=="Yes"
        q["effective_term_differs"]+=x["security_term"]!=x["original_security_term"]
        q["xml_named"]+=bool(re.fullmatch(r"R_\d{8}_\d+\.xml",x.get("xml_filenm_comp_results") or ""))
    m=[x for x in a if x["auction_date"]=="2015-05-13" and x["original_security_term"]=="10-Year"]
    assert len(m)==1 and float(m[0]["bid_to_cover_ratio"])==2.72
    if not path.exists():path.write_bytes(raw)
    print(json.dumps(dict(by_tenor=out,total=len(a),url=u,sha256=sha256(raw).hexdigest(),pdf_anchor_ratio=2.72,publication_hour_verified=False),sort_keys=True,indent=2))
if __name__=="__main__":main(Path(sys.argv[1]))
