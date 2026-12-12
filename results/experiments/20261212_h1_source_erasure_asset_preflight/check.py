import csv, io, json, zipfile
from collections import Counter
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
FIRST=1609459200
END=1640995200

def assets(folder,symbol):
    out={};pins={}
    for path in sorted(folder.glob(symbol+'-1h-2021-*.zip')):
        data=path.read_bytes()
        pin=Path(str(path)+'.CHECKSUM').read_text().split()[0].lower()
        assert sha256(data).hexdigest()==pin
        pins[path.name]=pin
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            assert len(z.namelist())==1
            r=csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))
            for row in r:
                if row[0].lower() in ('open_time','opentime'): continue
                start,end=int(row[0]),int(row[6])
                t=(end+1)//1000
                if not FIRST<=t<END:continue
                if start%(H*1000) or end!=start+H*1000-1:continue
                assert t not in out
                out[t]=tuple(float(row[i]) for i in [1,4,5])
    assert pins
    return out,pins

def vec(a,b):
    if not(a and b and min(*a,*b)>0 and np.isfinite((*a,*b)).all()):return None
    return (int(a[1]>a[0])-int(a[1]<a[0]),int(a[2]>b[2])-int(a[2]<b[2]))
def rank(lines):
    q={((x,y) if x>0 or x==0 and y>0 else (-x,-y)) for x,y in lines if x or y}
    return len(q)>=2
def verdict(s,arm):
    if arm=='rank':return rank(set.union(*s))
    if arm=='asset':return all(rank(s[(k+1)%3]|s[(k+2)%3]) for k in range(3))
    return rank(s[0]) and rank(s[1]|s[2])
def parse(grid,packets,arm):
    seen=[set(),set(),set()]
    n=0
    out=[]
    states=0
    for t,p in zip(grid,packets):
        if None in p:
            seen=[set(),set(),set()];n=0;continue
        states+=int(verdict([{v} for v in p],arm))
        for s,v in zip(seen,p):s.add(v)
        n+=1
        good=verdict(seen,arm)
        if good or n==8:
            out.append((int(t),n,good))
            seen=[set(),set(),set()];n=0
    return out,states

if __name__=='__main__':
    a=(1,0);b=(0,1);d=(1,1)
    assert verdict([{a,d},{b},{d}],'asset') and not verdict([{a,b},{d},{d}],'asset')
    assert not verdict([{a},{b},{d}],'platform') and verdict([{a,b},{b},{d}],'platform')
    t,x=read('H1',Path('input'),H)
    j=np.searchsorted(t,END)
    t,x=t[:j],x[:j]
    pin=sha256(t.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    B={int(z):tuple(v) for z,v in zip(t,x[:,[0,3,4]]) if FIRST-H<=z<END}
    E,pe=assets(Path('triangle864_sources'),'ETHUSDT')
    G,pg=assets(Path('gold803/source'),'PAXGUSDT')
    grid=range(FIRST,END,H)
    packets=[tuple(vec(m.get(t),m.get(t-H)) for m in (B,E,G)) for t in grid]
    n=sum(None not in p for p in packets)
    summary={}
    for arm in ('rank','asset','platform'):
        events,s= parse(grid,packets,arm)
        half=len(grid)//2
        assert parse(grid[:half],packets[:half],arm)[0]==[e for e in events if e[0]<grid[half]]
        marks={t for t,k,ok in events if ok}
        if arm=='rank':ref=marks
        lengths=Counter(k for t,k,ok in events if ok)
        summary[arm]=dict(cuts=len(marks),instantaneous=s,expired=sum(not e[2] for e in events),
                          jaccard=len(ref&marks)/len(ref|marks),mean_duration=sum(k*b for k,b in lengths.items())/max(len(marks),1),lengths=lengths)
    print(json.dumps(dict(grid=len(grid),n=n,arms=summary,checksums=pe|pg),sort_keys=True))
