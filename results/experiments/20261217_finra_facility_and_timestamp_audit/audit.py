import csv,hashlib,io,json,re,sys
from pathlib import Path
src=Path(sys.argv[1])
symbols={'SPY','QQQ','GLD'}
fields=['Date','Symbol','ShortVolume','ShortExemptVolume','TotalVolume','Market']
dates=['20180801','20190801','20200102','20200312','20210104','20211230']
out=[]
for d in dates:
    raw=(src/f'{d}.txt').read_bytes()
    rows=list(csv.reader(io.StringIO(raw.decode('utf-8-sig')),delimiter='|'))
    assert rows[0]==fields and len(rows[-1])==1 and int(rows[-1][0])==len(rows)-2
    assert all(len(q)==6 and q[0]==d for q in rows[1:-1])
    panel={}
    for dt,s,short,exempt,total,m in rows[1:-1]:
        if s not in symbols:continue
        assert s not in panel and re.fullmatch(r'[BNQD](,[BNQD])*',m)
        codes=set(m.split(','))
        assert len(codes)==len(m.split(','))
        short,exempt,total=map(int,(short,exempt,total))
        assert 0<=exempt<=short<=total and total>0
        panel[s]={'facilities':','.join(sorted(codes)),'inflate_pp':round(100*exempt/total,6)}
    assert panel.keys()==symbols
    out.append(dict(date=d,rows=len(rows)-2,sha256=hashlib.sha256(raw).hexdigest(),
                    facilities={s:panel[s]['facilities'] for s in sorted(panel)},
                    matched=len({v['facilities'] for v in panel.values()})==1))
    row=max(panel,key=lambda k:panel[k]['inflate_pp'])
    if len(out)==1 or panel[row]['inflate_pp']>best['pp']:
        best=dict(date=d,symbol=row,pp=panel[row]['inflate_pp'])
print(json.dumps(dict(trailer_passes=len(out),assets_present=3*len(out),matched_days=sum(x['matched'] for x in out),max_doublecount_inflation=best,checks=out),indent=2))
