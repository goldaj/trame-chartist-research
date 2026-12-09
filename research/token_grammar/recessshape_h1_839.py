"""Verify publication dates and fixed-quarter probability revisions."""
import json,re,sys,subprocess
from hashlib import sha256
from pathlib import Path
from datetime import datetime

PROTOCOL="9a2d12c681e3fa46cd85c06379f1cb7f7dd0ef8f"
BASE="https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters"
def iso(value,pattern):
    return datetime.strptime(value,pattern).date()
def audit(root):
    cal=root/"dates.txt"
    results=[]
    for yr in (2016,2020):
        i=cal.read_text().split(f"{yr} Q1",1)[1]
        dates=re.findall(r"(\d{1,2}/\d{1,2}/\d{2})\s+(\d{1,2}/\d{1,2}/\d{2})",i)[:4]
        assert len(dates)==4
        prior={}
        for q,(deadline,d) in enumerate(dates,1):
            doc=root/f"{yr}_{q}.pdf"
            text=subprocess.check_output(["pdftotext","-layout",str(doc),"-"],text=True)
            announced=iso(re.search(r"Release Date:\s*([A-Za-z]+ \d{1,2}, \d{4})",text)[1],"%B %d, %Y")
            assert announced==iso(d,"%m/%d/%y")
            start=iso(deadline,"%m/%d/%y")
            assert announced>start
            section=text.split("Risk of a Negative Quarter (%)",1)[1][:1100]
            rows={
              (int(y),int(qq)):(None if prev=="N.A." else float(prev),float(new))
              for y,qq,prev,new in re.findall(r"(\d{4}):\s*Q([1-4])\s+(N\.A\.|\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)",section)[:5]
            }
            assert len(rows)==5 and list(rows)[0]==(yr,q)
            related=[k for k in rows if k in prior and rows[k][0] is not None]
            assert len(related)==(0 if q==1 else 4)
            assert all(rows[k][0]==prior[k][1] for k in related)
            p=list(rows.values())
            rev=[round(new-old,1) for old,new in p if old is not None]
            assert len(rev)==4
            results.append(dict(year=yr,quarter=q,release=announced.isoformat(),deadline=start.isoformat(),delay_days=(announced-start).days,
              url=f"{BASE}/{yr}/spfq{q}{str(yr)[-2:]}.pdf?la=en", sha256=sha256(doc.read_bytes()).hexdigest(),
              known_pairwise_matches=len(related),current_next_opposite=rev[0]*rev[1]<0,
              mixed_sign=(min(rev)<0<max(rev)),
              quarterly_growth_risk_revision_pp=rev, anxious_index_next_quarter_pct=p[1][1]))
            prior=rows
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      calendar=dict(url=BASE+"/spf-release-dates.txt",sha256=sha256(cal.read_bytes()).hexdigest()),editions=results)
if __name__=="__main__":
    Path(sys.argv[2]).write_text(json.dumps(audit(Path(sys.argv[1])),indent=2,sort_keys=True)+"\n")
