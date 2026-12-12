from datetime import date,timedelta
from pathlib import Path
from statistics import median
from hashlib import sha256
from collections import Counter
import xml.etree.ElementTree as ET
import sys
BREAK=date(2021,12,6)
SPF=[('2020-11-17',212,190),('2021-02-13',220,203),('2021-05-15',230,210),('2021-08-14',244,220),('2021-11-16',255,230)]
def sgn(x):return int(x>0)-int(x<0)
def xml(p,k):
    b=p.read_bytes()
    print(p.name,sha256(b).hexdigest())
    rows={}
    for entry in ET.fromstring(b).iter('{http://www.w3.org/2005/Atom}entry'):
        props=next(e for e in entry.iter() if e.tag.endswith('}properties'))
        attrs={e.tag.split('}')[-1]:e.text for e in props}
        d=date.fromisoformat(attrs['NEW_DATE'][:10])
        assert d.year==2021 and d not in rows
        if attrs.get(k) is not None:rows[d]=round(100*float(attrs[k]))
    return rows
def run(path):
    n=xml(path/'nominal.xml','BC_10YEAR');r=xml(path/'real.xml','TC_10YEAR')
    days=sorted(n.keys()&r.keys())
    print('coverage',len(n),len(r),len(days))
    rows=[]
    for d in days:
        a=d+timedelta(days=1)
        j=next(i for i in range(len(SPF)-1,-1,-1) if SPF[i][0]<=a.isoformat())
        rows.append((d,j,n[d],r[d],n[d]-r[d],n[d]-SPF[j][1],n[d]-SPF[j][2]))
    for name,i in [('CPI',5),('PCE',6)]:
        dif=[row[i]-row[3] for row in rows]
        print(name,'level_sign_diff',sum(sgn(row[i])!=sgn(row[3]) for row in rows),'level_range_med',min(dif),median(dif),max(dif))
    co=Counter()
    for a,b in zip(rows,rows[1:]):
        if a[0]<BREAK<=b[0]:
            co['break']+=1;continue
        co['total']+=1
        updated=a[1]!=b[1]
        delta=[b[i]-a[i] for i in range(2,len(a))]
        n0,r0,be,c,p=delta
        assert n0-r0==be
        if not updated:assert n0==c==p
        else:print('edition',str(b[0]+timedelta(days=1)),delta)
        for label,j in [('CPI',c),('PCE',p),('nominal',n0),('compensation',be)]:
            if sgn(j)!=sgn(r0):co[label]+=1;co[label+str(updated)]+=1
            if sgn(j)*sgn(r0)==-1:co[label+'_opposite']+=1
    print(dict(co))
if __name__=='__main__':run(Path(sys.argv[1]))
