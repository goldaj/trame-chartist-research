"""H1-594: hourly Wikimedia public dump availability, no market fit."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from hashlib import sha256
import json,re,subprocess
from pathlib import Path
P="a3148d5ec224b675b146204435bf61c451c0ec7c"
BASE="https://dumps.wikimedia.org/other/pageviews/2019/2019-07/"
def next_hour(x):
    return x.replace(minute=0,second=0,microsecond=0)+timedelta(hours=1)
def timing(h):
    x=datetime(2019,7,1,h,tzinfo=timezone.utc)
    a=next_hour(x+timedelta(hours=3))
    b=next_hour(x+timedelta(hours=4))
    return dict(observed_from=(x-timedelta(hours=1)).isoformat(),observed_through=x.isoformat(),
       hypothetical_gate=a.isoformat(),wrong_beginning_interpretation=b.isoformat())
def head(h):
    name=f"pageviews-20190701-{h:02d}0000.gz"
    u=BASE+name
    r=subprocess.run(["curl","--head","--fail","--silent","--show-error","--proto","=https",
         "--max-time","8",u],capture_output=True,check=False)
    m=dict(url=u,returncode=r.returncode,**timing(h));heads={}
    for line in r.stdout.decode(errors="replace").splitlines():
        p=re.match(r"^(content-length|last-modified|etag|content-type):\s*(.*?)\s*$",line,re.I)
        if p:heads[p[1].lower()]=p[2]
    m["headers"]=heads
    if r.returncode:m["error"]=r.stderr.decode(errors="replace").strip().splitlines()[-1][:250]
    return m
def run(out):
    assert timing(12)["observed_from"].endswith("11:00:00+00:00")
    assert timing(12)["hypothetical_gate"].endswith("16:00:00+00:00")
    assert timing(12)["wrong_beginning_interpretation"].endswith("17:00:00+00:00")
    x=datetime(2019,7,1,15,37,tzinfo=timezone.utc)
    assert next_hour(x).hour==16 and next_hour(x).minute==0
    with ThreadPoolExecutor(max_workers=3) as ex:rows=list(ex.map(head,(11,12,13)))
    out.write_text(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=rows,public_first_availability_verified=False,trained=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
