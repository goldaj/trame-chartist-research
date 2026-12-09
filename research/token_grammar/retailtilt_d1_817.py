"""Audit three original Census retail sale publications without market data."""
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
import json,re,subprocess,sys
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="443675be0f41da845189170d4fd13df202c1d799"
ROOT="https://www2.census.gov/retail/releases/historical/marts/"
MONTHS={"1606":"JUNE","1609":"SEPTEMBER","1612":"DECEMBER"}
CLOCK={"1606":"2016-07-15T12:30:00+00:00","1609":"2016-10-14T12:30:00+00:00","1612":"2017-01-13T13:30:00+00:00"}
NAMES={"total":r"Retail & food services,\s*\n\s*total[^\n]*?",
       "gas":r"(?m)^\s*447\s+Gasoline stations[^\n]*?",
       "nonstore":r"(?m)^\s*454\s+Nonstore retailers[^\n]*?"}
NUMBER=r"-?\d+\.\d+"


def entry(table,k):
    t=re.search(NAMES[k]+r"\s{2,}("+NUMBER+r"(?:\s+"+NUMBER+r")*)",table)
    assert t,k
    return [Decimal(s) for s in t[1].split()]


def read(path,key):
    assert 0<path.stat().st_size<=2*1024**2
    raw=path.read_bytes()
    assert raw.startswith(b"%PDF")
    s=subprocess.check_output(["pdftotext","-layout",str(path),"-"],encoding="utf-8")
    page=s.split("\f",1)[0]
    h=" ".join(page.splitlines()[:4])
    dt=re.search(r"\b([A-Z]+ \d{1,2}, \d{4})\b",h)
    hour=re.search(r"(\d{1,2}:\d{2})\s*A\.?M\.?\s*(EDT|EST)",h)
    assert dt and hour and re.search(MONTHS[key]+r"\s+2016",page)
    at=datetime.strptime(dt[1]+" "+hour[1],"%B %d, %Y %H:%M").replace(tzinfo=ZoneInfo("America/New_York"))
    assert at.tzname()==hour[2]
    utc=at.astimezone(timezone.utc).isoformat();assert utc==CLOCK[key]
    p=s.index("Table 2. Estimated Change in Monthly Sales")
    q=s.index("Table 3. Estimated Measures of Sampling Variability",p)
    tab=s[p:q];assert all(k in tab for k in ("Advance","Preliminary","Percent Change"))
    series={n:entry(tab,n) for n in NAMES}
    assert all(len(v)>=4 for v in series.values())
    changes={k:float(v[0]) for k,v in series.items()}
    tab3=s[q:s.find("\f",q) if "\f" in s[q:] else len(s)]
    safe_heading=all(v in tab3[:1200] for v in ("Previous Mo.","Current Mo.","Median standard error"))
    se={}
    if safe_heading:
        for n in NAMES:
            row=entry(tab3,n)
            if len(row)==6:se[n]=float(row[1])
    spread=series["nonstore"][0]-series["gas"][0]
    return dict(reference_month=f"20{key[:2]}-{key[-2:]}",source=ROOT+path.name,
        pdf_sha256=sha256(raw).hexdigest(),pdf_bytes=len(raw),scheduled_eastern=at.isoformat(),
        scheduled_utc=utc,nominal_before_2017=at.year<2017,
        med_standard_error_pct_point_table3=se or None,
        growth_mom_pct=changes,nonstore_minus_gas_pp=float(spread),preliminary_prior_mom_pct={k:float(v[2]) for k,v in series.items()})


def run(root,out):
    result={k:read(root/("adv"+k+".pdf"),k) for k in MONTHS}
    assert [r["growth_mom_pct"]["total"] for r in result.values()]==[.6]*3
    assert [r["nonstore_minus_gas_pp"] for r in result.values()]==[-.1,-2.1,-.7]
    doc=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             vintage=result,forecast_test=False,first_machine_receipt_observed=False)
    out.write_text(json.dumps(doc,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
