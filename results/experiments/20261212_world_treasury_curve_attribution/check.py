from datetime import date,timedelta
from pathlib import Path
from statistics import median
from hashlib import sha256
from collections import Counter
import xml.etree.ElementTree as ET
import sys
BREAK=date(2021,12,6)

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
    names=('nominal.xml','real.xml')
    hs=('879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef','ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004')
    for f,h in zip(names,hs):assert sha256((path/f).read_bytes()).hexdigest()==h
    curves=[[xml(path/f,p+str(t)+'YEAR') for t in (5,10,30)] for f,p in zip(names,('BC_','TC_'))]
    n,r=curves
    days=sorted(set.intersection(*(set(s) for s in n+r)))
    assert len(days)==251
    panels=[n,r,[{d:a[d]-b[d] for d in days} for a,b in zip(n,r)]]
    allz=[]
    for panel in panels:
        levels=[tuple(a[d] for a in panel) for d in days]
        slopes=[(b-a,c-b) for a,b,c in levels]
        dz=[];da=[]
        for i in range(1,len(days)):
            if days[i-1]<BREAK<=days[i]:continue
            ds=tuple(a-b for a,b in zip(slopes[i],slopes[i-1]))
            dz.append(ds)
            da.append(levels[i][1]-levels[i-1][1])
        assert len(dz)==249
        allz.append(dz)
        print('levels slope med',*[median(s[i] for s in slopes) for i in (0,1)])
        print('inter-segment sign difference/opposite',
              sum(sgn(a)!=sgn(b) for a,b in dz),sum(a*b<0 for a,b in dz))
        for i in (0,1):
            a=[s[i] for s in dz]
            print('segment',i,'absmed',median(map(abs,a)),'zeros',a.count(0),
                  'diff_vs_10y',sum(sgn(p)!=sgn(q) for p,q in zip(a,da)))
    for n,r,b in zip(*allz):assert all(a==c+d for a,c,d in zip(n,r,b))
    for j in (0,1):
        for u,v in ((0,1),(0,2),(1,2)):
            x=[a[j] for a in allz[u]];y=[a[j] for a in allz[v]]
            print('comparison',j,u,v,sum(sgn(a)!=sgn(b) for a,b in zip(x,y)),sum(a*b<0 for a,b in zip(x,y)))
if __name__=='__main__':run(Path(sys.argv[1]))
