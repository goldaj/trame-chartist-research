"""Audit monthly BLS hours and hourly pay from pinned historical prefixes."""
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json,re
from pathlib import Path
from zoneinfo import ZoneInfo
from research.token_grammar.payhours_d1 import extracts,CORRECTION
PROTOCOL="7205adb4aff4e9acc0f0910a5af7e8ee8f063852"
NUM=r"(\d+(?:\.\d+)?)"
W0=r"average hourly earnings for all employees on private nonfarm payrolls "
H0=r"average workweek for all employees on private nonfarm payrolls "
UP=r"(increased|rose|decreased|fell|declined|edged up|edged down)"
W=re.compile(W0+UP+r" by (\$?)"+NUM+r"\s*(cents?|dollars?)? to \$"+NUM,re.I)
H=re.compile(H0+UP+r" by "+NUM+r" hours? to "+NUM+r" hours",re.I)
WZ=re.compile(W0+r"(?:(?:was|were|remained) unchanged at \$"+NUM+r"|(?:was|were) \$"+NUM+r" for the (?:second|third|fourth) (?:consecutive month|month in a row))",re.I)
HZ=re.compile(H0+r"(?:(?:was|remained) unchanged at "+NUM+r" hours|was "+NUM+r" hours for the (?:second|third|fourth) (?:consecutive month|month in a row))",re.I)
HZE=re.compile(H0+r"(?:was|remained) unchanged (?:in [A-Z][a-z]+ )?at "+NUM+r" hours",re.I)
WZE=re.compile(W0+r"(?:was|were|remained) unchanged (?:in [A-Z][a-z]+ )?at \$"+NUM,re.I)
CLOCK=re.compile(r"8:30 a\.m\. \((ET|EST|EDT)\) (?:Monday|Tuesday|Wednesday|Thursday|Friday), ([A-Z][a-z]+ \d{1,2}, 20\d\d)")
def sign(x):
    return -1 if x.lower() in {"decreased","fell","declined","edged down"} else 1
def extract(text):
    z=" ".join(text.split())
    ew=[]
    for s,ds,dx,u,w in W.findall(z):
        if not (ds or u):continue
        ew.append((float(w),sign(s)*float(dx)/(100 if u.lower().startswith("cent") else 1)))
    ew.extend((float(a or b),0.) for a,b in WZ.findall(z))
    ew.extend((float(a),0.) for a in WZE.findall(z))
    eh=[(float(h),sign(s)*float(dx)) for s,dx,h in H.findall(z)]
    eh.extend((float(a or b),0.) for a,b in HZ.findall(z))
    eh.extend((float(a),0.) for a in HZE.findall(z))
    return sorted(set(ew)),sorted(set(eh)),CLOCK.findall(z),bool(CORRECTION.search(z))
def check():
    a=W0+"increased by $1.34 to $30.01. The "+H0+"was 34.9 hours for the third month in a row."
    assert extract(a)[:2]==([(30.01,1.34)],[(34.9,0.)])
    a=W0+"changed little at $30.01. The "+H0+"declined by 0.1 hour to 34.8 hours."
    assert extract(a)[:2]==([],[(34.8,-.1)])
def run(out):
    check();folder=Path("workprint_sources")
    db=(folder/"empsit-dates-2017-2021.json").read_bytes()
    dates=json.loads(db);assert len(dates)==len(set(dates))==60 and dates==sorted(dates)
    rows={};bad={};pins={};enc={};by=Counter();clock=Counter();opposite=[];flipped=[];corrected=[];dec=0
    for ds in dates:
        dt=datetime.fromisoformat(ds);assert 2017<=dt.year<=2021
        raw=(folder/f"empsit_{dt:%m%d%Y}.htm.prefix").read_bytes();pins[ds]=sha256(raw).hexdigest()
        try:text=raw.decode("utf-8",errors="strict");enc[ds]="utf-8"
        except UnicodeDecodeError:
            text=raw.decode("cp1252",errors="strict");enc[ds]="cp1252"
        w,h,c,mark=extract(text)
        if mark:corrected.append(ds)
        if len(c)!=1 or datetime.strptime(c[0][1],"%B %d, %Y")!=dt:
            bad[ds]="clock";continue
        u=dt.replace(hour=8,minute=30,tzinfo=ZoneInfo("America/New_York")).astimezone(ZoneInfo("UTC"))
        if c[0][0]!="ET":assert c[0][0]==("EST" if u.hour==13 else "EDT")
        clock[u.hour]+=1
        if len(w)!=1 or len(h)!=1:
            bad[ds]=dict(wage_matches=len(w),hours_matches=len(h));continue
        (a,da),(b,db0)=w[0],h[0]
        if dt.month==12:
            f,g,*_=extracts(text);assert f==w[0] and g==h[0]
            dec+=1
        x=a/(a-da);y=b/(b-db0)
        rows[ds]=dict(wage_pct=round(100*(x-1),8),hours_pct=round(100*(y-1),8),weekly_pct=round(100*(x*y-1),8),gate=u.isoformat())
        by[dt.year]+=1
        if da*db0<0:opposite.append(ds)
        if da*(x*y-1)<0:flipped.append(ds)
    assert dec==5
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      dates_sha256=sha256(db).hexdigest(),prefix_sha256=pins,prefix_encodings=dict(Counter(enc.values())),december_matches=dec,
      qualified_by_year=dict(by),printed_clock_utc_hours=dict(clock),correction_markers=corrected,
      hours_and_wage_opposite=opposite,wage_vs_weekly_flip=flipped,excluded=bad,rows=rows,btc_fit=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
