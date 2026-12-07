"""Audit NY Fed ON RRP entries dated Q3 2021; no market series read."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
from statistics import median

SOURCE = "https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2021-07-01&endDate=2021-09-30"
POLICY = "https://www.newyorkfed.org/markets/opolicy/operating_policy_210922"
START, END, EFFECTIVE = map(date.fromisoformat, ("2021-07-01", "2021-09-30", "2021-09-23"))

def analyze(path):
    body = path.read_bytes()
    if len(body) > 196608:
        raise ValueError("Exceeded size cap")
    rows = json.loads(body)["repo"]["operations"]
    ordinary = {}
    counts = Counter()
    for r in rows:
        day = date.fromisoformat(r["operationDate"])
        if not START <= day <= END:
            raise ValueError(day)
        candidate = r["operationType"] == "Reverse Repo" and r["term"] == "Overnight"
        counts["exercise" if candidate and r.get("note") else "ordinary" if candidate else "other"] += 1
        if not candidate or r.get("note"):
            continue
        if day in ordinary or r["auctionStatus"] != "Results":
            raise ValueError(f"Unqualified row {day}")
        ordinary[day] = r
    dates = [START + timedelta(days=i) for i in range((END - START).days+1)]
    groups = {"before": [], "after_excluding_quarter_end": [], "quarter_end": []}
    rates, clocks = Counter(), Counter()
    suspect, disagreement = [], []
    for day, r in sorted(ordinary.items()):
        group = "quarter_end" if day == END else "before" if day < EFFECTIVE else "after_excluding_quarter_end"
        rates[str(round(r["details"][0]["percentAwardRate"] * 100))] += 1
        clocks[r["closeTime"]] += 1
        accepted = r["totalAmtAccepted"]
        groups[group].append(accepted)
        if accepted != r["totalAmtSubmitted"] or accepted != sum(x["amtAccepted"] for x in r["details"]):
            disagreement.append(day.isoformat())
        end_at = datetime.fromisoformat(day.isoformat()+" "+r["closeTime"])
        updated = datetime.fromisoformat(r["lastUpdated"])
        if updated.date() != day or updated < end_at:
            suspect.append(day.isoformat())
    def aggregate(a):
        return {"n": len(a), "median_accepted_usd":median(a)} if a else {"n":0}
    assert counts["ordinary"] == len(ordinary) and sum(counts.values())==len(rows)
    return dict(cycle="H1-423", fit=False, source=SOURCE, policy=POLICY,
        body_sha256=sha256(body).hexdigest(), script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        body_bytes=len(body), rows=dict(counts), group_stats={k:aggregate(v) for k,v in groups.items()},
        first_after_ratio=median(groups["after_excluding_quarter_end"])/median(groups["before"]),
        close_et_counts=dict(clocks), award_rate_bp_counts=dict(rates), amounts_disagree=disagreement,
        last_updated_suspect=suspect, missing_weekdays=[d.isoformat() for d in dates if d.weekday()<5 and d not in ordinary])
if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("body",type=Path)
    print(json.dumps(analyze(p.parse_args().body),indent=2,sort_keys=True))
