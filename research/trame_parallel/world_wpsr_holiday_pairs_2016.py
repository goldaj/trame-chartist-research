"""Qualify early-2016 holiday and adjacent crude stock archives, not present-day values."""
from pathlib import Path
from datetime import datetime,timedelta
from hashlib import sha256
import json,re,subprocess,sys
from research.s3r_d1.wpsrfirst_d1_369 import parse,clean
ROOT=Path('experiments-local/world_wpsr_holiday_pairs_2016/sources')
BASE='https://www.eia.gov/petroleum/supply/weekly/archive/2016/'
DATES=('2016_01_13','2016_01_21','2016_02_10','2016_02_18','2016_05_25','2016_06_02')
def collect():
    ROOT.mkdir(parents=True,exist_ok=True)
    ed={}; prior=None; matches=[]
    for k in DATES:
        pub=datetime.strptime(k,'%Y_%m_%d')
        obs=pub-timedelta(days=5 if pub.weekday()==2 else 6)
        row=ed[k]={'observation':obs.date().isoformat(),'verified':False,'files':{}}
        data=[]
        for ext,tail in [('html',f'wpsr_{k}.php'),('csv','csv/table1.csv')]:
            url=BASE+k+'/'+tail
            p=ROOT/f'{k}.{ext}';meta=p.with_suffix(p.suffix+'.http')
            if '--fetch' in sys.argv and not (p.exists() and meta.exists()):
                q=subprocess.run(['curl','-sSL','--max-time','4','--max-filesize','524288','-w','%{http_code} %{url_effective}', '-o',str(p),url],capture_output=True)
                meta.write_text(q.stdout.decode())
            info=meta.read_text().split() if meta.exists() else []
            row['files'][ext]={'url':url,'status':info[0] if info else None}
            if info!=['200',url] or not p.exists():break
            raw=p.read_bytes()
            row['files'][ext]['sha256']=sha256(raw).hexdigest()
            data.append(raw)
        if len(data)!=2:prior=None;continue
        page,tab=data
        try:
            t=clean(page.decode(errors='replace'))
            fmt=lambda d:f'{d:%B} {d.day}, {d:%Y}'
            assert f'Data for week ending {fmt(obs)}' in t,'observation'
            assert f'Release Date: {fmt(pub)}' in t,'release'
            assert re.search(r'href=["\']csv/table1\.csv["\']',page.decode(errors='replace'),re.I),'table link'
            z,a,b=parse(tab,obs)
        except (ValueError,AssertionError,IndexError) as e:
            row['rejection']=str(e) or type(e).__name__
            prior=None;continue
        row.update(verified=True,release=pub.date().isoformat(),weekday=pub.strftime('%A'),imputation_days_early=int(pub.weekday()!=2),conservative_utc_origin=(pub+timedelta(days=2)).date().isoformat(),stock_down=z[2]<0,partition_error=a,printed_error=b)
        if prior is not None and (obs-prior[0]).days==7:matches.append(prior[1]==z[1])
        prior=(obs,z[0])
    return dict(editions=ed,verified=sum(r['verified'] for r in ed.values()),exact_previous=sum(matches),comparisons=len(matches),fit=False)
if __name__=='__main__':print(json.dumps(collect(),indent=2,sort_keys=True))
