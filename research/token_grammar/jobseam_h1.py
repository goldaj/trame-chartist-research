"""Audit two cached BLS releases, not a series qualified for training."""
from argparse import ArgumentParser
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import html,json,re
from research.s3r_exotic.workprint_source import ARCHIVE, EMBARGO, parse

PROTOCOL="6fd424efc042ad5aa7028195ebd3404e4696dc33"
DAYS=("2020-03-06","2020-04-03")
FORCE=re.compile(r"the labor force participation rate(?: remained)?(?:,)? at (\d+\.\d+) percent",re.I)
REV=re.compile(r"The change in total nonfarm payroll employment for [A-Za-z]+ was revised .{0,350}?(?:With these revisions|\(Monthly)",re.I)
PAIR=re.compile(r"from ([+-][0-9,]+) to ([+-][0-9,]+)",re.I)

def times(day, us_time, zone):
    a=datetime.fromisoformat(day+"T"+us_time.zfill(5)).replace(tzinfo=ZoneInfo("America/New_York"))
    assert zone in ("ET",a.tzname())
    b=a.astimezone(timezone.utc)
    ready=b+timedelta(minutes=90)
    hour=ready.replace(minute=0,second=0,microsecond=0)
    if hour<ready: hour+=timedelta(hours=1)
    return b,ready,hour

def check():
    a,b,c=times(DAYS[0],"8:30","EST")
    d,e,f=times(DAYS[1],"8:30","EDT")
    assert a.hour==13 and d.hour==12 and c==b and f==e
    assert (c-timedelta(hours=1))<b<=c and (f-timedelta(hours=1))<e<=f
    assert times(DAYS[1],"8:31","EDT")[-1].hour==15

def row(root,day):
    name="empsit_"+datetime.fromisoformat(day).strftime("%m%d%Y")+".htm"
    raw=(root/(name+".prefix")).read_bytes()
    assert 0<len(raw)<=98304
    text=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
    m=EMBARGO.search(text)
    assert m and datetime.strptime(m[3],"%B %d, %Y").date().isoformat()==day
    b,a,h=times(day,m[1],m[2])
    valid,why=parse(raw,day)
    after=text[m.end():]
    f=FORCE.search(after[:6500])
    x=REV.search(after[:24000])
    deltas=[int(v.replace(",",""))-int(u.replace(",","")) for u,v in PAIR.findall(x.group(0))] if x else []
    return dict(day=day,source=ARCHIVE+name,sha256=sha256(raw).hexdigest(),bytes=len(raw),
                embargo_utc=b.isoformat(),eligible_with_90m_utc=a.isoformat(),
                first_h1_origin_utc=h.isoformat(),headline=valid,headline_rejection=why,
                observed_not_certified_participation_pct=float(f[1]) if f else None,
                observed_not_certified_prior_payroll_revisions=deltas if len(deltas)==2 else None,
                publication_certified_for_fit=False)

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--private",type=Path,default=Path("workprint_sources"))
    p.add_argument("--out",type=Path,required=True)
    arg=p.parse_args()
    check()
    m=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           records=[row(arg.private,k) for k in DAYS],trained=False)
    arg.out.parent.mkdir(exist_ok=True,parents=True)
    arg.out.write_text(json.dumps(m,indent=2,sort_keys=True)+"\n")
    print(arg.out.read_text())
