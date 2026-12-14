import urllib.request,json,datetime as dt,collections,csv,sys
URL='https://www.federalreserve.gov/releases/h41/releaseDates.json'
if len(sys.argv)>1:
    with open(sys.argv[1]) as f: index=json.load(f)
else:
    with urllib.request.urlopen(URL,timeout=12) as r: index=json.load(r)
selected=[]
for block in index:
    y=int(block['yearValue'])
    if y not in range(2017,2022):continue
    for m in block['Months']:
        for k in m['Dates']:
            d=dt.datetime.strptime(k,'%Y%m%d').date()
            assert d.year==y
            selected.append(d)
assert len(selected)==len(set(selected))
rows=sorted(selected);out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(('archive_key','weekday','official_directory','date_status'))
for d in rows:
    k=d.strftime('%Y%m%d')
    out.writerow((k,d.strftime('%A'),'https://www.federalreserve.gov/releases/h41/'+k+'/','index_only'))
print(json.dumps({y:dict(collections.Counter(d.strftime('%A') for d in rows if d.year==y)) for y in range(2017,2022)}),file=sys.stderr)
