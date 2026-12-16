import csv, datetime as dt, hashlib, io, json, math, pathlib, statistics, sys, zipfile

root=pathlib.Path(sys.argv[1])
days=['2020-10-17','2021-04-17','2021-07-17']
offsets=[-15,-10,-5,0,5,10,15]
def rows(p):
    sha=hashlib.sha256(p.read_bytes()).hexdigest()
    assert sha==(p.parent/(p.name+'.CHECKSUM')).read_text().split()[0]
    with zipfile.ZipFile(p) as z:
        assert len(z.namelist())==1
        with io.TextIOWrapper(z.open(z.namelist()[0])) as f:return list(csv.reader(f)),sha

out={}
for d in days:
    fp=root/f'metrics-{d}.zip'
    fq=root/f'markPriceKlines-{d}.zip'
    if not (fp.exists() and fq.exists()):
        out[d]={'missing':[f.name for f in (fp,fq) if not f.exists()]};continue
    M,hm=rows(fp); P,hp=rows(fq)
    assert M[0][:4]==['create_time','symbol','sum_open_interest','sum_open_interest_value']
    vals={}; raw={}; duplicates=0; mismatch=0;bad=0;cross=0
    for r in M[1:]:
        assert len(r)==8 and r[1]=='BTCUSDT'
        t=int(dt.datetime.fromisoformat(r[0]).replace(tzinfo=dt.timezone.utc).timestamp())
        u,v=float(r[2]),float(r[3])
        if not (math.isfinite(u) and math.isfinite(v) and u>0 and v>0):
            bad+=1; continue
        if t%300:
            mismatch+=1;continue
        if dt.datetime.fromtimestamp(t,dt.timezone.utc).date().isoformat()!=d:
            cross+=1;continue
        if t in raw:
            if raw[t]!=r: raise ValueError(f'conflicting duplicate timestamp on {d}')
            duplicates+=1; continue
        raw[t]=r
        vals[t]=v/u
    prices={}
    for i,r in enumerate(P):
        if i==0 and not r[0].isdigit():continue
        c,op=int(r[6]),int(r[0]);v=float(r[4]);assert op%300000==0 and c==op+299999 and v>0 and math.isfinite(v)
        stamp=(c+1)//1000
        assert stamp not in prices;prices[stamp]=v
    eligible=[t for t in vals if all(t+60*k in prices and dt.datetime.fromtimestamp(t+60*k,dt.timezone.utc).date().isoformat()==d for k in offsets)]
    rec={'source_hashes':{'metrics':hm,'marks':hp},'valid_oi_rows':len(vals),'mark_rows':len(prices),'outside_metrics_date':cross,'off_grid':mismatch,'nonpositive':bad,'byte_identical_duplicate_rows':duplicates,'common':len(eligible),'offsets':{}}
    if eligible:
      rec['common_utc']=[dt.datetime.fromtimestamp(t,dt.timezone.utc).isoformat() for t in (min(eligible),max(eligible))]
      for k in offsets:
        e=[abs(math.log(vals[t]/prices[t+60*k]))*10000 for t in eligible]
        rec['offsets'][k]={'median_abs_log_bps':statistics.median(e),'share_within_1bps':sum(x<=1 for x in e)/len(e)}
    out[d]=rec
print(json.dumps(out,indent=2))
