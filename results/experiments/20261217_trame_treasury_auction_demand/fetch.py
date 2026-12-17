#!/usr/bin/env python3
"""Download the public nominal 10-year auction research panel."""
import json,urllib.parse,urllib.request,sys
BASE="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
QUERY={"filter":"auction_date:gte:2012-01-01,auction_date:lte:2021-12-31,original_security_term:eq:10-Year,security_type:eq:Note,inflation_index_security:eq:No",
       "fields":"cusip,auction_date,security_type,inflation_index_security,security_term,original_security_term,reopening,bid_to_cover_ratio,high_yield,indirect_bidder_accepted,primary_dealer_accepted,comp_accepted,pdf_filenm_comp_results,xml_filenm_comp_results",
       "page[size]":400,"sort":"auction_date"}
with urllib.request.urlopen(BASE+"?"+urllib.parse.urlencode(QUERY),timeout=15) as f:
    data=f.read()
j=json.loads(data)
assert len(j["data"])==j["meta"]["total-count"]
assert all(x["security_type"]=="Note" and x["inflation_index_security"]=="No" and x["original_security_term"]=="10-Year" for x in j["data"])
sys.stdout.buffer.write(data)
