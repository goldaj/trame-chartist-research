"""Qualify December 2019–June 2020 Permian forecasts from original EIA pages."""
import calendar,json,re,subprocess,sys
from datetime import datetime,timedelta
from pathlib import Path
from hashlib import sha256
from research.trame_parallel import world_dpr_permian_vintage_v3 as base
DIR=Path('experiments-local/world_dpr_permian_2020_start/sources')
URL='https://www.eia.gov/petroleum/drilling/archive/'
ORIG=Path('experiments-local/world_dpr_permian_bridge_2015_16/sources')
base.BASE=DIR
CACHE=Path('experiments-local/world_dpr_permian_2019_end/sources')
def main():
    DIR.mkdir(parents=True,exist_ok=True)
    ed={};overlap=[]
    prior=None
    for year,m in [(2019,12)]+[(2020,k) for k in range(1,7)]:
        key=f'{year}_{m:02d}';url=f'{URL}{year}/{m:02d}/';p=DIR/(key+'.html');q=p.with_suffix('.http')
        row=ed[key]=dict(url=url,verified=False)
        cache=CACHE/p.name
        if (year,m)==(2019,12) and not p.exists():
            q0=CACHE/q.name
            if cache.exists() and q0.exists():
                p.write_bytes(cache.read_bytes());q.write_bytes(q0.read_bytes())
        if '--fetch' in sys.argv and not (p.exists() and q.exists()):
            z=subprocess.run(['curl','-sSL','--max-time','7','--max-filesize','1048576','-w','%{http_code} %{url_effective}','-o',str(p),url],capture_output=True)
            q.write_text(z.stdout.decode())
        status=q.read_text().split() if q.exists() else [];row['http']=status[0] if status else None
        if status!=['200',url] or not p.exists():prior=None;continue
        raw=p.read_bytes();s=base.clean(raw.decode(errors='replace'));pin=sha256(raw).hexdigest();row['sha256']=pin
        pub=re.search(r'Release Date:\s*([A-Za-z]+\s+\d{1,2},\s+20\d{2})',s,re.I)
        if not pub:
            row['reject']='release date';prior=None;continue
        try:
            pub=pub[1];date=datetime.strptime(pub,'%B %d, %Y').date();assert (date.year,date.month)==(year,m)
            now=f'{calendar.month_name[m]} {year}'
            later=f'{calendar.month_name[m+1]} {year}' if m<12 else f'January {year+1}'
            a,b,d=base.one(key,pub,now,later,pin)
        except (ValueError,AssertionError,IndexError) as e:
            row['reject']=str(e).splitlines()[0][:130] if str(e) else type(e).__name__
            prior=None;continue
        row.update(verified=True,release=date.isoformat(),projected_month=later,printed_sign=(d>0)-(d<0),h1_gated=(date+timedelta(days=1)).isoformat()+'T06:00:00Z',d1_gated=(date+timedelta(days=2)).isoformat()+'T00:00:00Z')
        if prior is not None:
            oldkey,oldlevel,oldd=prior
            overlap.append(dict(old=oldkey,new=key,same_month=now,revision=a-oldlevel,changes_sign_defined_different_months=bool((d>0)!=(oldd>0))))
        prior=(key,b,d)
    return dict(editions=ed,verified=sum(r['verified'] for r in ed.values()),overlap=overlap,fit=False)
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))








