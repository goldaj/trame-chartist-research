"""D1-721: NOAA RSGA declared clocks and fixed-vintage Ap comparisons."""
from datetime import datetime,date,timedelta,timezone
from hashlib import sha256
from pathlib import Path
import json,re,sys
DAYS=("20170906","20170907","20170908","20211103","20211104","20211105")
PROTOCOL="528d911e67292cafe7e486d9c5c23d1b61633b4b"
DIR="https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/reports_solar_geophysical_activity/"
def eligible(v):return datetime.combine(v.date()+timedelta(days=1),datetime.min.time(),timezone.utc)
def group(s):
    k=re.search(r"^:Issued: (\d{4} \w{3} \d{2} \d{4}) UTC$",s,re.M)[1]
    issue=datetime.strptime(k,"%Y %b %d %H%M").replace(tzinfo=timezone.utc)
    day=issue.date()
    h=re.search(r"^SDF Number (\d+) Issued at (\d{4})Z on (\d{2} \w{3} \d{4})$",s,re.M)
    title=datetime.strptime(h[3]+" "+h[2],"%d %b %Y %H%M").replace(tzinfo=timezone.utc)
    assert title.date()==day and "IIA." in s and "IIB." in s
    out={}
    for kind,offset in (("Observed",-1),("Estimated",0),("Predicted",1)):
        line=re.search(r"^"+kind+r" Afr/Ap\s+(.*?)\s+((?:\d{3}/\d{3})(?:-\d{3}/\d{3})*)$",s,re.M)
        stamps=line[1].split("-")
        values=[int(i) for i in re.findall(r"/(\d{3})",line[2])]
        assert stamps[0]==(day+timedelta(days=offset)).strftime("%d %b")
        assert len(values)==(3 if offset==1 else 1)
        if offset==1:assert stamps[-1]==(day+timedelta(days=3)).strftime("%d %b")
        out[kind]={day+timedelta(days=offset+i):j for i,j in enumerate(values)}
    return issue,title,int(h[1]),out
def run(path):
    t=datetime(2017,9,6,22,tzinfo=timezone.utc);assert eligible(t)>t and eligible(t).day==7
    er=[];hist={}
    for d in DAYS:
        blob=(path/(d+".txt")).read_bytes();assert len(blob)<16384
        issue,title,idx,out=group(blob.decode("ascii").replace("\r",""))
        assert issue.strftime("%Y%m%d")==d
        for kind,vals in out.items():
            for dd,j in vals.items():
                hist.setdefault(dd,{}).setdefault(kind,[]).append((issue,j))
        er.append(dict(file=DIR+d[:4]+"/"+d[4:6]+"/"+d+"RSGA.txt",sha256=sha256(blob).hexdigest(),
          size=len(blob),edition=idx,header=issue.isoformat(),internal_title=title.isoformat(),
          discrepancy_minutes=(issue-title).total_seconds()/60,
          first_boundary=eligible(issue).isoformat(),boundary_extra_day=(eligible(issue)+timedelta(days=1)).isoformat()))
    delta={}
    for k,j in (("Predicted","Estimated"),("Estimated","Observed")):
        d=[]
        for date,h in sorted(hist.items()):
            if k not in h or j not in h:continue
            u,x=h[k][-1];v,y=h[j][0]
            assert u<v
            d.append(dict(target=date.isoformat(),delta=y-x))
        delta[k+"_"+j]=d
    delta["next_forecast_same_target"]=[dict(target=d.isoformat(),delta=b[1]-a[1])
       for d,h in sorted(hist.items()) for a,b in zip(h.get("Predicted",[]),h.get("Predicted",[])[1:])]
    print(json.dumps(dict(protocol=PROTOCOL,editions=er,changes_in_ap=delta,btc_scores=None),sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
