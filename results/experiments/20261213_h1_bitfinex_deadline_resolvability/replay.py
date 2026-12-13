from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from itertools import groupby
import json,re,sys,zipfile

SATS=100_000_000
def safe(s,g,b):
    states={0:s}
    mask=(1<<len(g))-1
    for i in range(mask):
        if i not in states: continue
        for j,x in enumerate(g):
            if (i>>j)&1: continue
            z=states[i]+x
            if abs(z)<b: states[i|(1<<j)]=z
    return mask in states

def classify(s,g,b):
    e=s+sum(g)
    if s+sum(max(0,x) for x in g)<b and s+sum(min(0,x) for x in g)>-b:
        return 0,"extremes"
    if abs(e)>=b or max(map(abs,g))>2*(b-1):
        return 1,"forced_fast"
    if max(map(abs,g))<b:
        return 0,"small_steps"
    if len(g)<=12:
        return int(not safe(s,g,b)),"exact"
    return -1,"unknown"

def main(path):
    assert sha256(Path(path).read_bytes()).hexdigest()=="d5f1de6ce4435c11a24b19265e83640ecc8a02c594c6883258a5c80acfdcb2c1"
    B=(1_000_000,10_000_000,SATS)
    counters={b:Counter() for b in B}
    with zipfile.ZipFile(path) as a:
        assert a.testzip() is None
        M=json.loads(a.read("manifest.json")); assert len(M)==105
        fs=sorted(x for x in a.namelist() if re.fullmatch(r'windows/20(19|20|21)\d{4}T\d{2}\.json',x))
        assert len(fs)==37
        for f in fs:
            k=Path(f).stem;raw=a.read(f);assert sha256(raw).hexdigest()==M[k]['sha256']
            d=json.loads(raw,parse_float=Decimal)
            assert len(d)==len(set(z[0] for z in d))==M[k]['rows'] and [z[1] for z in d]==sorted(z[1] for z in d)
            amounts=[(x[1],Decimal(x[2])*SATS) for x in d]
            assert all(q==q.to_integral_value() for _,q in amounts)
            G=[[int(x[1]) for x in group] for _,group in groupby(amounts,key=lambda x:x[0])]
            total=sum(x for g in G for x in g)
            for b,c in counters.items():
                c["windows"]+=1
                c["terminal_outside"]+=int(abs(total)>=b)
                s=0
                for g in G:
                    q,k=classify(s,g,b);c[k]+=1
                    if k!="exact" and len(g)<=12:
                        assert q==int(not safe(s,g,b));c["fast_checked"]+=1
                    s+=sum(g)
                    if q==-1:
                        c["unresolved_windows"]+=1; break
                    if q==1:
                        c["forced_windows"]+=1
                        c["forced_inside_group_end"]+=int(abs(s)<b)
                        c["forced_inside_window_end"]+=int(abs(total)<b)
                        break
                else:
                    c["no_forced_windows"]+=1
    print(json.dumps(counters,indent=2))
if __name__=="__main__":main(sys.argv[1])
