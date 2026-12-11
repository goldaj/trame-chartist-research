"""Qualify historical EIA Drilling Productivity Report issue dates and linked PDFs."""
from pathlib import Path
from datetime import datetime
from urllib.parse import urljoin
from hashlib import sha256
from html import unescape
import json,re,subprocess,sys
BASE='https://www.eia.gov/petroleum/drilling/archive/'
DIR=Path('experiments-local/world_dpr_first_archive/sources')
MONTHS=('2016/11','2016/12','2017/01')
DATE=r'([A-Za-z]+\s+\d{1,2},\s+20\d{2})'
def main():
    DIR.mkdir(parents=True,exist_ok=True)
    ed=[]
    for mo in MONTHS:
        url=BASE+mo+'/';p=DIR/(mo.replace('/','_')+'.html');q=p.with_suffix('.http')
        if '--fetch' in sys.argv and not (p.exists() and q.exists()):
            z=subprocess.run(['curl','-sSL','--max-time','7','--max-filesize','1048576','-w','%{http_code} %{url_effective}','-o',str(p),url],capture_output=True)
            q.write_text(z.stdout.decode())
        status=q.read_text().split() if q.exists() else [];r=dict(url=url,http=status[0] if status else None,verified=False);ed.append(r)
        if status!=['200',url] or not p.exists():continue
        raw=p.read_bytes();s=raw.decode(errors='replace');r['sha256']=sha256(raw).hexdigest()
        t=' '.join(unescape(re.sub(r'<[^>]+>',' ',s)).split())
        a=re.search(r'Release Date:\s*'+DATE,t,re.I);b=re.search(r'Next Release:\s*'+DATE,t,re.I)
        pdfs=[urljoin(url,h) for h in re.findall(r'href=["\']([^"\']+\.pdf)["\']\s*[^>]*>\s*full report',s,re.I)]
        if not (a and pdfs):continue
        parse=lambda x:datetime.strptime(' '.join(x.split()),'%B %d, %Y').date()
        pub=parse(a[1]);assert pub.strftime('%Y/%m')==mo
        r.update(verified=True,release=pub.isoformat(),next_date=parse(b[1]).isoformat() if b else None,
            same_origin_full_report_pdfs=sorted(set(x for x in pdfs if x.startswith('https://www.eia.gov/'))),
            permian_mentioned=bool(re.search(r'\bPermian\b',t,re.I)))
    pairs=[a['next_date']==b['release'] for a,b in zip(ed,ed[1:]) if a['verified'] and b['verified'] and a['next_date']]
    return dict(editions=ed,adjacent=len(pairs),matched_next=sum(pairs),fit=False)
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
