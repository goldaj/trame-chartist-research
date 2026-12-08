"""Audit printed weekly US claims during 2020 shock; no BTC labels."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
import json,re,sys
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="2ebe74e2bd18813ee44bb2cf9905de5d10393683"
DATES="20200319 20200326 20200402 20200409 20200416 20200423".split()
# Independently transcribed prior-week levels printed in the same releases.
PRIORS=[(211000,1699000),(282000,1702000),(3307000,1784000),
        (6867000,3059000),(6615000,7446000),(5237000,11912000)]
def parse(s):
    m=re.search(r"week ending ([A-Za-z]+ \d+).*?was ([\d,]+), an? (increase|decrease) of ([\d,]+)",s)
    day,v,tag,k=m.groups()
    return datetime.strptime(day+" 2020","%B %d %Y"),int(v.replace(",","")),int(k.replace(",",""))*(1 if tag=="increase" else -1)
def run(infile,out):
    evidence=json.loads(infile.read_text())
    assert [r["date"] for r in evidence]==DATES
    rows=[]
    for z,ref in zip(evidence,PRIORS):
        now=datetime.strptime(z["embargo"],"%B %d, %Y")
        assert now.strftime("%Y%m%d")==z["date"] and now.weekday()==3
        utc=now.replace(hour=8,minute=30,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
        gate=(utc+timedelta(hours=1)).replace(minute=0)+timedelta(hours=1)
        fields=[]
        for i,k in enumerate(("initial","continuing")):
            week,first,delta=parse(z[k])
            assert (now-week).days==5+7*i and first-delta==ref[i]
            last=rows[-1][k]["advance"] if rows else None
            fields.append(dict(week=week.date().isoformat(),advance=first,previous_as_printed=ref[i],change=delta,
                               pct=100*delta/ref[i],against_last_advance=None if last is None else first-last))
        rows.append(dict(date=now.date().isoformat(),url=z["url"],embargo_utc=utc.isoformat(),gate_utc=gate.isoformat(),
                         initial=fields[0],continuing=fields[1]))
    opposite=sum(r["initial"]["change"]*r["continuing"]["change"]<0 for r in rows)
    first_decreases={k:next((r["date"] for r in rows if r[k]["change"]<0),None) for k in ("initial","continuing")}
    out.write_text(json.dumps(dict(protocol=PROTOCOL,implementation=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_sha256=sha256(infile.read_bytes()).hexdigest(),paired_rows=len(rows),opposite=opposite,first_decreases=first_decreases,
      sign_reversals_vs_previous_headline={k:sum(r[k]["change"]*r[k]["against_last_advance"]<0 for r in rows[1:]) for k in ("initial","continuing")},releases=rows),indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
