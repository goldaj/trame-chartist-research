"""Public standalone SPX recap versus rolling-story revision and EOD file gate."""
import json,sys
from hashlib import sha256
from pathlib import Path
from datetime import date,datetime,timedelta,timezone
from research.token_grammar.equityclock_h1_909 import schedule,SOURCES
from research.token_grammar.fileclock_h1_918 import row
PROTOCOL="0fb0446befa7bd60ecf63b617b349674a08c3de4"
AP="https://mynews13.com/fl/orlando/ap-online/2021/11/26/how-major-us-stock-indexes-fared-friday"
ROLL="https://www.live5news.com/2021/11/26/stocks-sink-new-covid-19-variant-dow-jones-loses-900-points/"
H=timedelta(hours=1)
UNIT={"hour":3600,"day":86400}

def utc(s):
    return datetime.fromisoformat(s).astimezone(timezone.utc)

def align(t,n):
    x=int(t.timestamp())
    return datetime.fromtimestamp((x+n-1)//n*n,timezone.utc)

def run(out):
    day=date(2021,11,26)
    _,close=schedule(day)
    observed=utc("2021-11-26T13:41:00-05:00")
    first=utc("2021-11-26T10:22:00-05:00")
    updated=utc("2021-11-26T16:46:00-05:00")
    assert first+H<close<observed<updated
    keys=dict(closeplus1=close+H,public_plus1=observed+H,rolling_naive=first+H,
              rolling_metadata_safe=updated+H,file_not_before=utc(row(day)["earliest_hour_not_ruled_out"]))
    grid={k:{g:align(t,n).isoformat() for g,n in UNIT.items()} for k,t in keys.items()}
    at=lambda k:utc(grid[k]["hour"])
    assert at("public_plus1")==utc("2021-11-26T20:00:00+00:00")
    assert at("rolling_naive")<close and at("rolling_metadata_safe")==utc("2021-11-26T23:00:00+00:00")
    assert at("file_not_before")-at("public_plus1")==67*H
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=dict(standalone=AP,rolling=ROLL,exchange=SOURCES["2021"]),
      publication=dict(standalone_utc=observed.isoformat(),rolling_initial_utc=first.isoformat(),
                       rolling_updated_utc=updated.isoformat(),close_utc=close.isoformat()),
      grid=grid,delta_public_to_file_h1=67,
      delta_public_to_file_d1=int((utc(grid["file_not_before"]["day"])-utc(grid["public_plus1"]["day"])).total_seconds()//3600),
      archive_receipt_verified=False,prices_ingested=False,fit=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
