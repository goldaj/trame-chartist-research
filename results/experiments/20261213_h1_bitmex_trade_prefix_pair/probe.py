import csv, io, json, re, subprocess, tempfile, zlib
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from collections import Counter

CAP=524288
DAY='2021-07-01'
def ts(s):
    m=re.fullmatch(r'(\d{4}-\d{2}-\d{2})[DT ](\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?(?:Z|\+00:00)?',s)
    if not m: raise ValueError('UTC format')
    d,h,frac=m.groups()
    return int(datetime.fromisoformat(d+'T'+h+'+00:00').timestamp())*10**9+int((frac or '').ljust(9,'0'))
begin=ts(DAY+'T00:01:00Z'); end=ts(DAY+'T00:02:00Z')
def run(path,url,extra):
    result=subprocess.run(['curl','-sS','--max-time','12','--max-filesize',str(CAP),'-w','%{http_code}',
                           '-o',str(path),url]+extra,capture_output=True,text=True)
    return dict(code=result.returncode,http=result.stdout.strip(),bytes=path.stat().st_size if path.exists() else 0)
def row(a):
    assert a['symbol']=='XBTUSD'
    return (ts(a['timestamp']),a['side'].lower(),Decimal(str(a['size'])),Decimal(str(a['price'])))
def reference(a):
    return a.get('trdMatchID') or a.get('trdMatchId')
def overlaps(N,T):
    shared=N.keys()&T.keys()
    return dict(shared_ids=len(shared),exact_ids=sum(N[k]==T[k] for k in shared),
                native_only_ids=len(N.keys()-T.keys()),vendor_only_ids=len(T.keys()-N.keys()))
def group(records):
    a={}
    for k,v in records:
        if not k: raise ValueError('missing trade id')
        if k in a and a[k]!=v: raise ValueError('same trade id different tuple')
        a[k]=v
    return a
with tempfile.TemporaryDirectory() as d:
    p=Path(d)
    bx=run(p/'native','https://public.bitmex.com/data/trade/20210701.csv.gz',
            ['-H','Range: bytes=0-524287'])
    out={'native':bx}
    if bx['code']==0 and bx['http']=='206' and 0<bx['bytes']<=CAP:
        raw=zlib.decompressobj(31).decompress((p/'native').read_bytes(),4*1024*1024)
        head=raw.split(b'\n')
        rows=csv.DictReader(io.StringIO(b'\n'.join(head[:-1]).decode()))
        assert {'timestamp','symbol','side','size','price','trdMatchID'}<=set(rows.fieldnames or [])
        acts=[]; pre=post=False; prev=0; sorted_records=True
        for a in rows:
            tick=ts(a['timestamp'])
            sorted_records &= tick>=prev
            prev=tick
            pre |= tick<begin
            post |= tick>=end
            if begin<=tick<end and a['symbol']=='XBTUSD':
                acts.append((reference(a),row(a)))
        N=group(acts)
        bx.update(trades=len(acts),ids=len(N),all_symbol_time_order=bool(sorted_records),
                  bound_pre=pre,bound_post=post,size_mult_100=sum(t[2]%100==0 for t in N.values()))
        if pre and post and sorted_records:
            ex=['--compressed','--get','--data-urlencode','from='+DAY,'--data-urlencode','offset=1',
                '--data-urlencode','sliceSize=1','--data-urlencode','filters=[{"channel":"trade","symbols":["XBTUSD"]}]']
            td=run(p/'tardis','https://api.tardis.dev/v1/data-feeds/bitmex',ex)
            out['tardis']=td
            if td['http']=='200' and not td['code']:
                assert td['bytes']<=CAP
                lines=(p/'tardis').read_text().splitlines()
                acts=[]; ignored=0; outside=0; delays=[]
                for l in lines:
                    tick,s=l.split(' ',1)
                    a=json.loads(s)
                    if a.get('table')!='trade' or a.get('action')!='insert':
                        ignored+=1; continue
                    for b in a['data']:
                        if b['symbol']!='XBTUSD': continue
                        x=row(b)
                        if begin<=x[0]<end:
                            acts.append((reference(b),x));delays.append((ts(tick)-x[0])/10**6)
                        else: outside+=1
                T=group(acts)
                td.update(trades=len(acts),ids=len(T),excluded_records=outside,ignored_messages=ignored,
                          receipt_delay_ms=[min(delays),max(delays)] if delays else None)
                out['matched']=overlaps(N,T)
    print(json.dumps(out,sort_keys=True))
