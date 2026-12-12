from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
from decimal import Decimal
import xml.etree.ElementTree as ET
PINS={2015:'64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1',
2016:'88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29',
2017:'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d',
2021:'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'}
def s(x):return '+' if x>0 else '-' if x<0 else '0'
def year(root,y):
    raw=(root/f'{y}.xml').read_bytes();assert sha256(raw).hexdigest()==PINS[y]
    d={}; slots=['TC_'+str(n)+'YEAR' for n in (5,7,10,20,30)]
    for el in ET.fromstring(raw).iter():
        if not el.tag.endswith('}properties'):continue
        row={k.tag.rsplit('}',1)[-1]:k.text for k in el}
        t=row['NEW_DATE'][:10]
        if int(t[:4])!=y or any(row.get(k) is None for k in slots):continue
        a=[Decimal(row[k])*100 for k in slots];assert all(k==int(k) for k in a)
        assert t not in d;d[t]=tuple(map(int,a))
    return d
def go():
    root=Path('rate-treasury-pre2022')
    panels={y:year(root,y) for y in PINS}
    out={};alias=defaultdict(set)
    for y,d in panels.items():
        signs=Counter();bend=Counter();coarse=Counter()
        for row in d.values():
            a,b,c,e,f=row
            coarse_key=s(c-a)+s(f-c)
            fine=s(b-a)+s(c-b)+s(e-c)+s(f-e)
            signs[fine]+=1;coarse[coarse_key]+=1;alias[coarse_key].add(fine)
            bend['hidden turn around 10']+=((fine[1],fine[2]) in [('+-'[0],'+-'[1]),('-','+')]) and coarse_key in ('++','--')
            bend['10 local extremum']+=(fine[1]+fine[2] in ('+-','-+'))
            bend['any hidden reversal']+=(coarse_key=='++' and '-' in fine) or (coarse_key=='--' and '+' in fine)
        out[y]=signs
        print(y,len(d),'symbols',len(signs),'coarse',dict(coarse),'bends',dict(bend),'fine',dict(signs))
    tr=out[2015]+out[2016]
    print('stable common fine motif',[(f,n,out[2017][f],out[2021][f]) for f,n in tr.items() if n>=20 and out[2017][f]>=10 and out[2021][f]>=10])
    print('aliased coarse keys',[(k,len(v)) for k,v in sorted(alias.items())])
if __name__=='__main__':go()
