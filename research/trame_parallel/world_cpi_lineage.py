"""Measure CPI state changes hidden by repeating the same categorical values."""
from collections import Counter
from datetime import datetime,timedelta,timezone
from pathlib import Path
import bisect,json
from research.trame_parallel.world_cpi_leader import PIN,read
def run():
    rows=read(Path("printtime_sources"))
    gates=[v[0] for v in rows];n=Counter();daily=Counter();interval=[]
    for a,b in zip(rows,rows[1:]):
        z=b[0]-a[0];interval.append(z.total_seconds()/86400)
        n['new_edition']+=1
        n['same_word_new_edition']+=a[1:]==b[1:]
        n['same_headline_new_edition']+=a[1]==b[1]
        n['longer_31d']+=z>timedelta(days=31)
        n['longer_35d']+=z>timedelta(days=35)
    now=datetime(2017,1,1,tzinfo=timezone.utc)
    until=datetime(2022,1,1,tzinfo=timezone.utc)
    while now<until:
        i=bisect.bisect_right(gates,now)-1
        if i>=0:
            dt=now-gates[i]
            assert dt>=timedelta()
            daily['eligible']+=1
            daily['stale31']+=dt>timedelta(days=31)
            daily['stale35']+=dt>timedelta(days=35)
            daily['day_calendar_month_diff']+=(now.year,now.month)!=(gates[i].year,gates[i].month)
        else:daily['no_vintage_yet']+=1
        now+=timedelta(days=1)
    return dict(n=len(rows),years='2017-2021',editions=n,daily=daily,longest_gap_in_archive_days=max(interval),pin=PIN)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
