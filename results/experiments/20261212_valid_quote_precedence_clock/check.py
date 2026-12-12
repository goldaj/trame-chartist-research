from pathlib import Path
from collections import Counter
from itertools import groupby
from research.s3r_exotic.bookstate_h1_286 import unpack,CHANNEL
def s(x):return (x>0)-(x<0)
def run():
    path=Path('booktick_sources/bitstamp-2019-07-01-m0.gz')
    rows=[];skips=Counter()
    for t,msg in unpack(path.read_bytes()):
        evt=msg.get('event')
        if evt!='data':
            skips[evt]+=1;continue
        assert t is not None and msg.get('channel')==CHANNEL
        raw=msg['data']['microtimestamp']
        assert str(raw).isdigit()
        rows.append((t,int(raw)*1000))
    assert len(rows)>1
    assert all(a[0]<=b[0] for a,b in zip(rows,rows[1:]))
    sign=Counter((s(b[0]-a[0]),s(b[1]-a[1])) for a,b in zip(rows,rows[1:]))
    groups=[]
    for t,g in groupby(rows,lambda v:v[0]):
        g=[x for _,x in g];groups.append((min(g),max(g),len(g)))
    group=Counter('same' if a[1]<b[0] else 'reversed' if b[1]<a[0] else 'touch_or_overlap'
                  for a,b in zip(groups,groups[1:]))
    print('deltas',len(rows),'skips',dict(skips),'adjacent receipt/exchange signs',dict(sign))
    print('receipt groups',len(groups),'multi',sum(n>1 for a,b,n in groups),
          'within-group exchange spread',sum(n>1 and a!=b for a,b,n in groups),'relationships',dict(group))
if __name__=='__main__':run()
