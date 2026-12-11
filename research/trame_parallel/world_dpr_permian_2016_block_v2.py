"""Qualify May–December 2016 Permian forecasts from original EIA pages."""
import calendar,json,re,subprocess,sys
from datetime import datetime
from pathlib import Path
from hashlib import sha256
from research.trame_parallel import world_dpr_permian_vintage_v3 as base
DIR=Path('experiments-local/world_dpr_permian_2016_block/sources')
URL='https://www.eia.gov/petroleum/drilling/archive/2016/'
ORIG=base.BASE
base.BASE=DIR
def main():
    DIR.mkdir(parents=True,exist_ok=True)
    ed={};overlap=[]
    prior=None
    for m in range(5,13):
        key=f'2016_{m:02d}';url=f'{URL}{m:02d}/';p=DIR/(key+'.html');q=p.with_suffix('.http')
        row=ed[key]=dict(url=url,verified=False)
        if m==12 and not p.exists():
            p.write_bytes((ORIG/(key+'.html')).read_bytes());q.write_text('200 '+url)
        if '--fetch' in sys.argv and not (p.exists() and q.exists()):
            z=subprocess.run(['curl','-sSL','--max-time','5','--max-filesize','1048576','-w','%{http_code} %{url_effective}','-o',str(p),url],capture_output=True)
            q.write_text(z.stdout.decode())
        status=q.read_text().split() if q.exists() else [];row['http']=status[0] if status else None
        if status!=['200',url] or not p.exists():prior=None;continue
        raw=p.read_bytes();s=base.clean(raw.decode(errors='replace'));pin=sha256(raw).hexdigest();row['sha256']=pin
        pub=re.search(r'Release Date:\s*([A-Za-z]+\s+\d{1,2},\s+2016)',s,re.I)
        if not pub:
            row['reject']='release date';prior=None;continue
        try:
            pub=pub[1];date=datetime.strptime(pub,'%B %d, %Y').date();assert date.month==m
            now=f'{calendar.month_name[m]} 2016'
            later=f'{calendar.month_name[m+1]} 2016' if m<12 else 'January 2017'
            a,b,d=base.one(key,pub,now,later,pin)
        except (ValueError,AssertionError,IndexError) as e:
            row['reject']=str(e).splitlines()[0][:130] if str(e) else type(e).__name__
            prior=None;continue
        row.update(verified=True,release=date.isoformat(),projected_month=later,printed_sign=(d>0)-(d<0))
        if prior is not None:
            oldkey,oldlevel,oldd=prior
            overlap.append(dict(old=oldkey,new=key,same_month=now,revision=a-oldlevel,changes_sign_defined_different_months=bool((d>0)!=(oldd>0))))
        prior=(key,b,d)
    return dict(editions=ed,verified=sum(r['verified'] for r in ed.values()),overlap=overlap,fit=False)
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))

