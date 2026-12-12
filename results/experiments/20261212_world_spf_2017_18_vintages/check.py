from pathlib import Path
from datetime import datetime
import re,sys,json
from hashlib import sha256
from decimal import Decimal as D
def sgn(v):return int(v>0)-int(v<0)
def main(d):
    dates={};yr=None
    for line in (d/"release-dates.txt").read_text().splitlines():
        m=re.fullmatch(r"\s*(?:(\d{4})\s+)?Q([1-4])\s+(\d+/\d+/\d+)\s+(\d+/\d+/\d+)\s*",line)
        if not m:continue
        if m[1]:yr=int(m[1])
        if yr in (2017,2018):
            stamp=[datetime.strptime(m[k],"%m/%d/%y").date() for k in (3,4)]
            if any(x.year!=yr for x in stamp): continue
            key=yr,int(m[2]);assert key not in dates
            dates[key]=stamp
    last=None
    report=[];disagree=0
    for y in (2017,2018):
        for k in (1,2,3,4):
            txt=(d/f"{y}-{k}.txt").read_text()
            b,a=dates[y,k]
            rel=datetime.strptime(re.search(r"Release Date:\s*([A-Za-z]+ \d{1,2}, \d{4})",txt)[1],"%B %d, %Y").date()
            assert rel==a
            header=txt.index("Median Short-Run and Long-Run Projections for Inflation")
            front=txt[header:header+7000]
            m=re.search(rf"^\s*{y}-{y+9}\s+(.*)$",front,re.M)
            v=m[1].split()
            assert len(v)==8
            op,cp,pe,pn=(None if v[j]=="N.A." else D(v[j]) for j in (0,1,4,5))
            delta=None
            if k>1:
                assert (op,pe)==last
                delta=(sgn(cp-op),sgn(pn-pe))
                disagree+=delta[0]!=delta[1]
            else:
                assert op is None and pe is None
            if y==2018 and k==1:
                m2=re.search(r"^\s*2017-2026\s+(.*)$",front,re.M)
                z=m2[1].split()
                assert (D(z[0]),D(z[4]))==last and z[1]==z[5]=="N.A."
            last=(cp,pn)
            report.append(dict(year=y,quarter=k,released=a.isoformat(),submit=b.isoformat(),delay_days=(a-b).days,
                cpi_previous=str(op),cpi_new=str(cp),pce_previous=str(pe),pce_new=str(pn),revision_directions=delta,
                sha256=sha256((d/f"{y}-{k}.pdf").read_bytes()).hexdigest()))
    print(json.dumps(dict(edit=report,opposing_class=disagree,delay_days=sum(x["delay_days"] for x in report)),indent=2))
if __name__=="__main__":
    main(Path(sys.argv[1]))
