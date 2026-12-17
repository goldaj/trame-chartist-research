import csv,json,sys
from urllib.request import urlopen
with open(sys.argv[1],"w",newline="",encoding="utf-8") as file:
    w=csv.writer(file,lineterminator="\n")
    w.writerow(("date","close_local","last_updated_local","accepted_usd","participants","rate_pct"))
    for year in (2020,2021):
        url=f"https://markets.newyorkfed.org/api/rp/results/search.json?startDate={year}-01-01&endDate={year}-12-31"
        with urlopen(url,timeout=15) as response:
            operations=json.load(response)["repo"]["operations"]
        for r in sorted(operations,key=lambda a:a["operationDate"]):
            if (r.get("operationType"),r.get("term"),r.get("operationMethod"),r.get("auctionStatus"))!=("Reverse Repo","Overnight","Fixed Rate","Results"):
                continue
            assert year==int(r["operationDate"][:4])
            w.writerow((r["operationDate"],r["closeTime"],r["lastUpdated"],r["totalAmtAccepted"],r.get("participatingCpty"),r["details"][0].get("percentAwardRate")))
