"""Read the Table 1 PDF explicitly linked by archived WPSR pages."""
from datetime import datetime,timedelta
from pathlib import Path
from hashlib import sha256
from decimal import Decimal
import re,subprocess,sys,json
from research.s3r_d1.wpsrfirst_d1_369 import clean
DIR=Path('experiments-local/world_wpsr_table1_pdf_2016/sources')
PAGES=Path('experiments-local/world_wpsr_holiday_pairs_2016/sources')
DATES=('2016_02_18','2016_05_25','2016_06_02')
BASE='https://www.eia.gov/petroleum/supply/weekly/archive/2016/'
def matchdate(t,d):
    a,b,c=d.month,d.day,d.year
    return bool(re.search(rf'\b0?{a}/0?{b}/(?:{c}|{c%100:02d})\b',t)) or f'{d:%B} {d.day}, {d:%Y}' in t or f'{d:%B} {d.day} {d:%Y}' in t
def row(t,k):
    for line in t.splitlines():
        if re.match(r'^\s*'+k+r'(?:\d+(?:,\d+)*)?\s*(?:\.{2,}|\s{2,})',line,re.I):
            nums=re.findall(r'-?[0-9][0-9,]*\.\d+',line);assert len(nums)>=3
            if len(nums)>=3:return [Decimal(x.replace(',','')) for x in nums[:3]]
    raise ValueError(f'not found: {k}')
def run():
    DIR.mkdir(parents=True,exist_ok=True)
    ed={}; prior=None; same=[]
    for k in DATES:
        pub=datetime.strptime(k,'%Y_%m_%d')
        obs=pub-timedelta(days=5 if pub.weekday()==2 else 6)
        page=(PAGES/(k+'.html')).read_bytes();t=clean(page.decode(errors='replace'));url=BASE+k+'/pdf/table1.pdf'
        a=ed[k]={'url':url,'page_sha256':sha256(page).hexdigest(),'verified':False}
        try:
            fmt=lambda d:f'{d:%B} {d.day}, {d:%Y}'
            assert f'Data for week ending {fmt(obs)}' in t,'page observation'
            assert f'Release Date: {fmt(pub)}' in t,'page date'
            assert re.search(rb"""href=["']pdf/table1\.pdf["']""",page,re.I),'linked PDF'
            a['page_dated']=True
            p=DIR/(k+'.pdf');m=p.with_suffix('.http')
            if '--fetch' in sys.argv and not (p.exists() and m.exists()):
                r=subprocess.run(['curl','-sSL','--max-time','7','--max-filesize','1048576','-w','%{http_code} %{url_effective}','-o',str(p),url],capture_output=True)
                m.write_text(r.stdout.decode())
            status=m.read_text().split() if m.exists() else [];a['http']=status[0] if status else None
            assert status==['200',url] and p.exists(),'PDF unavailable'
            raw=p.read_bytes();assert raw.startswith(b'%PDF-') and len(raw)<=1048576,'invalid PDF'
            a['pdf_sha256']=sha256(raw).hexdigest()
            q=subprocess.run(['pdftotext','-layout','-f','1','-l','1',str(p),'-'],capture_output=True,check=True)
            pdf=q.stdout.decode(errors='replace')
            assert 'million barrels' in pdf.lower() and matchdate(pdf,obs) and matchdate(pdf,obs-timedelta(days=7)),'date or units'
            total=row(pdf,r'Crude Oil(?:\s+Stocks)?');com=row(pdf,r'Commercial\s*\(Excluding SPR\)');spr=row(pdf,r'Strategic Petroleum Reserve\s*\(SPR\)')
            part=max(abs(total[i]-com[i]-spr[i]) for i in [0,1])
            diff=max(abs(z[0]-z[1]-z[2]) for z in [total,com,spr])
            assert part<=Decimal('.2') and diff<=Decimal('.2'),'rounded identities'
            a.update(verified=True,release=pub.date().isoformat(),observation=obs.date().isoformat(),
                first_daily_origin=(pub+timedelta(days=2)).date().isoformat(),stock_down=com[2]<0,
                max_partition_residue=float(part),max_difference_residue=float(diff))
            if prior and (obs-prior[0]).days==7:same.append(abs(prior[1]-com[1])<=Decimal('.1'))
            prior=(obs,com[0])
        except (ValueError,AssertionError,OSError,subprocess.SubprocessError) as e:
            a['rejection']=str(e) or type(e).__name__
    return dict(editions=ed,verified=sum(x['verified'] for x in ed.values()),adjacent_comparisons=len(same),adjacent_match=sum(same),fit=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))

