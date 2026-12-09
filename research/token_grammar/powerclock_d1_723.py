"""D1-723: NYISO source access and DST contract-hour qualification."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json,re,sys
DAYS=("20210313","20210314","20211106","20211107")
MONTH=("20210301","20211101")
PROTOCOL="eb7f91c9beadfc46b8a8b715f9a890d0282927cb"
TZ=ZoneInfo("America/New_York")
def dst(d):
    midnight=datetime.strptime(d,"%Y%m%d").replace(tzinfo=TZ)
    start=midnight.astimezone(timezone.utc);end=(midnight+timedelta(days=1)).astimezone(timezone.utc)
    n=int((end-start).total_seconds()//3600)
    intervals=[(start+timedelta(hours=i)).astimezone(TZ) for i in range(n)]
    return dict(potential_utc_delivery_hours=n,start_utc=start.isoformat(),end_utc=end.isoformat(),
       local_1_utc=[x.astimezone(timezone.utc).isoformat() for x in intervals if x.hour==1],
       local_2_count=sum(x.hour==2 for x in intervals))
def run(path):
    d={k:dst(k) for k in DAYS}
    assert [v["potential_utc_delivery_hours"] for v in d.values()]==[24,23,24,25]
    assert len(set(d["20211107"]["local_1_utc"]))==2 and d["20210314"]["local_2_count"]==0
    src={}
    for k in DAYS+MONTH:
        b=(path/(k+".headers")).read_bytes()
        statuses=re.findall(rb"^HTTP/[\d.]+\s+(\d+)",b,re.M)
        assert statuses
        ending="damlbmp_zone.csv" if k in DAYS else "damlbmp_zone_csv.zip"
        src[k]=dict(url="https://mis.nyiso.com/public/csv/damlbmp/"+k+ending,
          status=int(statuses[-1]),header_sha256=sha256(b).hexdigest(),
          downloaded=(path/(k+(".csv" if k in DAYS else ".zip"))).is_file())
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      expected_calendar=d,source=src,actual_rows_verified=0,btc_score=None),sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
