import numpy as np
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import xml.etree.ElementTree as ET
from decimal import Decimal
import pilot_input as p
CN={'base':'TWIN','level':'relative curvature','change':'raw curvature','slope':'coarse normalized',
    'all':'calendar','calendar':'one release delayed','lag':'thresholded curvature'}
PINS={2015:'64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1',
2016:'88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29',
2017:'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d',
2021:'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'}
def run():
    root=Path('../rate-treasury-pre2022')
    days,old,usable,fps,_=p.inputs(root)
    assert fps==PINS
    data={}
    for y in PINS:
        raw=(root/f'{y}.xml').read_bytes()
        assert sha256(raw).hexdigest()==PINS[y]
        for el in ET.fromstring(raw).iter():
            m={k.tag.split('}')[-1]:k.text for k in el}
            if 'NEW_DATE' not in m:continue
            u=m['NEW_DATE'];assert int(u[:4])==y
            cols=[m.get(f'TC_{n}YEAR') for n in (5,7,10,20,30)]
            if None in cols or '' in cols:continue
            k=p.dt(u);assert k not in data
            data[k]=[float(Decimal(x)*100) for x in cols]
    a,b,c,d,e=np.array([data[k] for k in days]).T
    depth=np.maximum(5,e-a)
    raw=np.c_[b-(3*a+2*c)/5,d-(e+c)/2]
    base=raw/depth[:,None];coarse=np.c_[c-a,e-c]/depth[:,None]
    threshold=np.sign(raw)*np.maximum(0,abs(raw)-np.array([2.2,1.]))/depth[:,None]
    old_align=p.align;rel=days+p.DAY+6*p.H
    def align(o,a,f,u):
        G,ok=old_align(o,a,f,u)
        ix=np.clip(np.searchsorted(rel,o,side='right')-1,0,len(days)-1)
        il=np.clip(ix-1,0,len(days)-1)
        print('matched days and editions',int(sum(ok)),len(np.unique(days[ix[ok]])))
        return [base[ix],raw[ix],coarse[ix],G[4],base[il],threshold[ix]],ok
    p.align=align
    r=p.run('d1',days,old,usable)
    for k in ('matched','complete'):
        z=r[k];print(k,z['n'])
        for name,value in z['scores'].items():
            print(CN[name],value)
if __name__=='__main__':run()
