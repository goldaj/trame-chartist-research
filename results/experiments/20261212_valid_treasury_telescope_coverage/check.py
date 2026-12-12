from pathlib import Path
from datetime import date
from source_check import ROOT, Y, rates, xml
from grammar_check import token
from hashlib import sha256
P={2015:'64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1',
2016:'88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29',
2017:'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d',
2021:'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'}
def run():
    n=rates(Path('tmp-world-nominal-alias'))
    total=[0]*5
    for yr in Y:
        path=ROOT/f'{yr}.xml'
        assert sha256(path.read_bytes()).hexdigest()==P[yr]
        r=xml(path,'TC_10YEAR',yr)
        d=sorted(r)
        assert set(d)=={t for t in n if t.year==yr}
        c={t:n[t]-r[t] for t in d}
        counts=[0]*5
        for a,b,z in zip(d,d[1:],d[2:]):
            if max((b-a).days,(z-b).days)>4 or a<date(2021,12,6)<=z:
                counts[4]+=1;continue
            u,v=(token(c[a],c[b],c[z],e) for e in (2,4))
            assert not v[-1] or v[-1]==u[-1]
            counts[0]+=1
            counts[1]+=bool(v[-1])
            counts[2]+=bool(u[-1])
            counts[3]+=bool(u[-1] and not v[-1] and u[0]*u[1]==-1)
        print(yr,counts)
        total=[a+b for a,b in zip(total,counts)]
    print(total)
if __name__=='__main__':run()
