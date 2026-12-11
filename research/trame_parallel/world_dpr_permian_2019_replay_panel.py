"""Build the as-of Permian panel from earlier pinned original archives."""
import json,re,calendar
from datetime import datetime,timedelta
from pathlib import Path
from collections import Counter
from hashlib import sha256
from research.trame_parallel import world_dpr_permian_vintage_v3 as parser
groups=["2015_gaps","bridge_2015_16","2016_block","2017_start","2017_end","2018_start","2018_end","2018_july_gap","2019_start","2019_end","2019_feb_gap"]
rows={};files={};pairs={}
for g in groups:
    p=Path('experiments-local/world_dpr_permian_'+g)
    x=json.loads((p/('v2a.json' if g=='2016_block' else 'a.json')).read_text())
    for k,v in x['editions'].items():
        if not v['verified']:continue
        pin=v['sha256']
        q=p/'sources'/(k+'.html')
        assert sha256(q.read_bytes()).hexdigest()==pin
        if k in rows:assert rows[k]['sha256']==pin and rows[k]['release']==v['release']
        rows[k]=v;files[k]=q
    for v in x['overlap']:
        if v['new'] in pairs:assert pairs[v['new']]==v['revision']
        pairs[v['new']]=v['revision']
out=[];last=None
for k in sorted(rows):
    v=rows[k];d=datetime.fromisoformat(v['release'])
    year,mo=map(int,k.split('_'));assert (d.year,d.month)==(year,mo)
    first=d.replace(day=1);nextmo=(first+timedelta(days=32)).replace(day=1)
    cur=f'{calendar.month_name[mo]} {year}';later=v['projected_month']
    assert later==f'{calendar.month_name[nextmo.month]} {nextmo.year}'
    parser.BASE=files[k].parent
    a,b,c=parser.one(k,f'{calendar.month_name[mo]} {d.day}, {year}',cur,later,v['sha256'])
    sign=(c>0)-(c<0);assert sign==v['printed_sign']
    revision=a-last[1] if last is not None and last[0]==first else None
    if k in pairs:assert revision==pairs[k]
    if k=='2017_01':assert revision==1
    h1=(d+timedelta(days=1)).replace(hour=6);d1=(d+timedelta(days=2))
    assert d<h1<d1
    if 'h1_gated' in v:assert h1.isoformat()+'Z'==v['h1_gated'] and d1.isoformat()+'Z'==v['d1_gated']
    out.append(dict(id=k,release=d.date().isoformat(),h1=h1.isoformat()+'Z',d1=d1.isoformat()+'Z',sha256=v['sha256'],url=v['url'],revision=revision,projected_sign=sign))
    last=nextmo,b
assert len(out)==60 and sum(z['revision'] is None for z in out)==1
def summarize(y0,y1):
    t=[z for z in out if y0<=int(z['id'][:4])<=y1]
    return dict(editions=len(t),revision_count=dict(Counter((z['revision']>0)-(z['revision']<0) if z['revision'] is not None else 'initial' for z in t)),projection_sign=dict(Counter(z['projected_sign'] for z in t)))
prior=Path('experiments-local/world_dpr_permian_event_panel/a.json')
assert sha256(prior.read_bytes()).hexdigest()=='1ee56b64f06cf9f26afa99a8ef6ae6dbd02e7812460bd9d97efe4856d3e6ac55'
assert out[:48]==json.loads(prior.read_text())['panel']
print(json.dumps(dict(panel=out,train=summarize(2015,2016),monitor=summarize(2017,2018),extension=summarize(2019,2019),fit=False),indent=2))

