from datetime import datetime,time,date
from zoneinfo import ZoneInfo
from collections import Counter
import json,sys,hashlib,runpy
from pathlib import Path
src,arc=map(Path,sys.argv[1:3])
pins=('185047508ff8b65eb17ef926ffe28bd3d05bc742f1857fc6a4245f722ca49548','b1de4fd7d2b33847157352dac79442b964ef58fdf401436b0dc0da4de564bcc8')
assert tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in (src,arc))==pins
R=runpy.run_path(str(src))['read'](arc)
assert len(R)==3954 and max(R)<'2022-01-01'
LDN=ZoneInfo('Europe/London');NY=ZoneInfo('America/New_York')
before=sum(d<'2014-08-15' for d in R)
def table(year):
    C=Counter()
    for d in R:
        if int(d[:4])!=year:continue
        y=date.fromisoformat(d)
        benchmark=datetime.combine(y,time(12),LDN)
        ref=datetime.combine(y,time(16),NY)
        g=(ref-benchmark).total_seconds()/3600
        C[g]+=1
    return C
print(json.dumps(dict(pins=pins,before_benchmark_change=before,after_and_inclusive=len(R)-before,
    nominal_timezone_hours={str(y):table(y) for y in (2020,2021)}),indent=2))
