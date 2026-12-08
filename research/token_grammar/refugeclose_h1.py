"""H1-588: historical session timing and bounded GLD schema check, no fit."""
import datetime as dt
from hashlib import sha256
from io import BytesIO
import json,re,subprocess
from pathlib import Path
from zipfile import ZipFile
from zoneinfo import ZoneInfo
P="16d0b7ebd29f8c1ca8dd870c148bad48f85a2a6a"
US=ZoneInfo("America/New_York")
URL="https://api.spdrgoldshares.com/api/v1/historical-archive?exchange=NYSE&lang=en&product=gld"
CAP=12*1024*1024
D=("2019-11-27","2019-11-29","2020-11-25","2020-11-27","2021-11-24","2021-11-26")
def utc(d,h):
    return dt.datetime.combine(dt.date.fromisoformat(d),dt.time(h),US).astimezone(dt.timezone.utc)
def rows():
    out=[]
    for i,d in enumerate(D):
        early=bool(i%2)
        close=utc(d,13 if early else 16)
        gate=close+dt.timedelta(hours=2)
        out.append(dict(date=d,main_utc=close.isoformat(),hypothetical_h1=gate.isoformat(),
           late_session_utc=utc(d,17).isoformat() if early else None))
    assert out[1]["main_utc"].endswith("18:00:00+00:00")
    assert out[1]["hypothetical_h1"].endswith("20:00:00+00:00")
    assert out[0]["hypothetical_h1"].endswith("23:00:00+00:00")
    assert utc("2019-07-03",13).hour==17
    return out
def scan(raw):
    with ZipFile(BytesIO(raw)) as z:
        if sum(x.file_size for x in z.infolist())>128*1024*1024 or "xl/workbook.xml" not in z.namelist():
            return dict(reason="workbook schema or decompression cap")
    import openpyxl
    w=openpyxl.load_workbook(BytesIO(raw),read_only=True,data_only=True)
    results=[]
    for sheet in w:
        heads=[];present=set()
        for i,row in enumerate(sheet.iter_rows(values_only=True)):
            if i<32:
                heads.extend(v.strip() for v in row if isinstance(v,str) and
                   re.search(r"close|bid|ask|date|nav|spot|lbma",v,re.I) and len(v)<=120)
            for x in row[:4]:
                day=x.date().isoformat() if isinstance(x,dt.datetime) else x.isoformat() if isinstance(x,dt.date) else x
                if isinstance(day,str) and day in D:present.add(day)
        results.append(dict(sheet=sheet.title,selected_header_labels=sorted(set(heads)),fixture_dates=sorted(present)))
    return dict(sheets=results)
def run(out):
    sched=rows()
    r=subprocess.run(["curl","--silent","--show-error","--fail","--proto","=https","--max-time","10",
      "--max-filesize",str(CAP),URL],capture_output=True,check=False)
    m=dict(url=URL,returncode=r.returncode,bytes_received=len(r.stdout))
    if r.returncode:m["reason"]=r.stderr.decode(errors="replace").strip().splitlines()[-1][:250]
    elif len(r.stdout)<=CAP:
        m["sha256"]=sha256(r.stdout).hexdigest()
        try:m.update(scan(r.stdout))
        except (ValueError,OSError,ImportError) as e:m["reason"]=type(e).__name__
    out.write_text(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive=m,fixtures=sched,first_publication_verified=False,trained=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
