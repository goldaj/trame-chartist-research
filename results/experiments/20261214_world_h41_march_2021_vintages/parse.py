import re,sys,datetime as dt,hashlib,csv
from pathlib import Path
DATES=('20210304','20210311','20210318','20210325')
KEYS={'reserve_bank_credit':r'Reserve Bank credit','reverse_repo_total':r'Reverse repurchase agreements\s+\(12\)','tga':r'U\.S\. Treasury, General Account','reserve_balances':r'Reserve balances with Federal Reserve Banks'}
writer=csv.writer(sys.stdout,lineterminator='\n')
writer.writerow(['archive','release_utc_scheduled','reference_wednesday','raw_sha256','field','weekly_average_usd_mn','weekly_change_usd_mn','wednesday_usd_mn'])
for k in DATES:
    b=(Path(sys.argv[1])/(k+'.html')).read_bytes()
    plain=re.sub('<[^>]*>','',b.decode('utf-8',errors='replace'))
    date=dt.datetime.strptime(k,'%Y%m%d')
    assert re.search(fr'Release Date:\s*March\s+0?{date.day}, 2021',plain)
    ref=(date-dt.timedelta(days=1)).date().isoformat()
    for field,lab in KEYS.items():
        hit=re.search(fr'^\s*{lab}\s+(\d[\d,]*)\s+([+-])\s*(\d[\d,]*)\s+[+-]\s*\d[\d,]*\s+(\d[\d,]*)',plain,re.M)
        assert hit,(k,field)
        w,sgn,d,v=hit.groups()
        writer.writerow([k,(date.date().isoformat()+('T21:30:00Z' if date.day<14 else 'T20:30:00Z')),ref,hashlib.sha256(b).hexdigest(),field,int(w.replace(',','')),int(d.replace(',',''))*(-1 if sgn=='-' else 1),int(v.replace(',',''))])
