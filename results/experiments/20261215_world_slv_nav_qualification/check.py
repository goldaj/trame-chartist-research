from datetime import datetime
import hashlib,sys,json,io
import xml.etree.ElementTree as ET
from pathlib import Path
from decimal import Decimal
PINS=('b1de4fd7d2b33847157352dac79442b964ef58fdf401436b0dc0da4de564bcc8',
      '54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32')
def read(path):
    raw=Path(path).read_bytes()
    pre=b'<ss:Worksheet ss:Name="Historical">'
    assert raw.count(pre)==1
    a=raw.index(pre);b=raw.index(b'</ss:Worksheet>',a)+len(b'</ss:Worksheet>')
    ns='{urn:schemas-microsoft-com:office:spreadsheet}'
    root=ET.fromstring(b'<wrap xmlns:ss="urn:schemas-microsoft-com:office:spreadsheet">'+raw[a:b]+b'</wrap>')
    all_rows=root.iter(ns+'Row')
    assert [v.text for v in next(all_rows).iter(ns+'Data')]==['As Of','NAV per Share','Ex-Dividends','Shares Outstanding']
    R={};old='';n=0
    for row in all_rows:
        it=iter(row.iter(ns+'Data'));a=next(it).text
        dt=datetime.strptime(a,'%b %d, %Y').date()
        d=dt.isoformat()
        assert old=='' or d<old
        old=d
        if d>='2022-01-01':continue
        nav,div,shares=list(it)
        assert nav.get(ns+'Type')==shares.get(ns+'Type')=='Number'
        v=Decimal(nav.text);z=int(shares.text)
        assert v.is_finite() and v>0 and z>0 and dt.weekday()<5
        R[d]=(v,z);n+=1
    assert len(R)==n and n>2000
    return R
def main():
    a,b=map(Path,sys.argv[1:3])
    assert tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in (a,b))==PINS
    R=read(a);G=set(d for d,_ in json.loads(b.read_bytes()))
    assert max(R)<'2022-01-01' and max(G)<'2022-01-01'
    D=sorted(R);A={}
    for y in range(int(D[0][:4]),2022):
        m=[d for d in D if d.startswith(str(y))];g={d for d in G if d.startswith(str(y))}
        seq=[R[d][0] for d in m]
        A[str(y)]=dict(n=len(m),gld=len(g),both=len(set(m)&g),only_slv=len(set(m)-g),only_gld=len(g-set(m)),
           equal_nav=sum(a==b for a,b in zip(seq,seq[1:])))
    s='\n'.join(f'{d},{R[d][0]:f},{R[d][1]}' for d in D)+'\n'
    print(json.dumps(dict(pins=PINS,n=len(R),first=D[0],last=D[-1],overlap=len(set(R)&G),pre2022_semantic_pin=hashlib.sha256(s.encode()).hexdigest(),
        annual=A),indent=2))
if __name__=="__main__":main()
