"""Bounded discovery of archived EIA WPSR 2016 edition links."""
from datetime import date
from hashlib import sha256
from pathlib import Path
from collections import Counter
import json,re,subprocess,sys
ROOT=Path('experiments-local/world_wpsr_calendar_2016/sources')
BASE='https://www.eia.gov/petroleum/supply/weekly/archive/'
URLS=(BASE+'2016/',BASE+'2016/index.php',BASE+'2016/2016.php',BASE+'index.php')
def one(raw):
    links=re.findall(rb'''href\s*=\s*["'][^"'<>]*wpsr_(2016_\d\d_\d\d)\.php(?:[?#][^"'<>]*)?["']''',raw,re.I)
    return {date.fromisoformat(x.decode().replace('_','-')) for x in links}
def run():
    ROOT.mkdir(parents=True,exist_ok=True)
    diagnostics=[]; dates=set()
    for i,url in enumerate(URLS):
        p=ROOT/f'{i}.html';m=ROOT/f'{i}.http'
        if '--fetch' in sys.argv and not (p.exists() and m.exists()):
            z=subprocess.run(['curl','-sSL','--max-time','5','--max-filesize','1048576','-w','%{http_code} %{url_effective}','-o',str(p),url],capture_output=True)
            m.write_text(z.stdout.decode())
        status=m.read_text().split() if m.exists() else []
        r=dict(url=url,http=status[0] if status else None,links=0)
        if status and status[0]=='200' and len(status)==2 and status[1].startswith(BASE) and p.exists():
            raw=p.read_bytes();assert len(raw)<=1048576
            items=one(raw);dates.update(items);r.update(links=len(items),sha256=sha256(raw).hexdigest())
        diagnostics.append(r)
    ds=sorted(dates)
    return dict(pages=diagnostics,count=len(ds),weekdays=Counter(x.strftime('%A') for x in ds),exceptions=[x.isoformat() for x in ds if x.weekday()!=2],days_between=Counter((y-x).days for x,y in zip(ds,ds[1:])),date_labels=[x.isoformat() for x in ds],observed_week_and_hour_validated=False)
if __name__=='__main__':
    assert one(b"<a href='2016/2016_12_29/wpsr_2016_12_29.php'>x</a>")=={date(2016,12,29)}
    print(json.dumps(run(),indent=2,sort_keys=True))
