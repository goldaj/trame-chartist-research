from pathlib import Path
from decimal import Decimal as D
from collections import defaultdict, Counter
from zipfile import ZipFile
from hashlib import sha256
import sys,json
def sign(x):return (x>0)-(x<0)
def event(G,q,j):
    C=[D(0),D(0)];T=[[],[]]
    for t,g in sorted(G.items()):
        for i in range(2):
            C[i]+=g[i+j]
            while len(T[i])<20 and C[i]>=q*(len(T[i])+1):
                T[i].append(t)
    old=0;first=0;contrary=False
    for a,b in zip(*T):
        s=sign(b-a)
        if old*s<0 and not first:
            first=s
            contrary=sign(sum(g[0]-g[1] for t,g in G.items() if t<=max(a,b)))==-s
        if s:old=s
    return first,contrary,old
def run(zipname):
    days=defaultdict(dict)
    with ZipFile(zipname) as z:
        m=json.loads(z.read('manifest.json'));assert len(m)==405
        for k,r in m.items():
            f='windows/'+k+'.json'
            if f not in z.namelist():continue
            raw=z.read(f);assert r['valid'] and r['sha256']==sha256(raw).hexdigest()
            G=defaultdict(lambda:[D(0)]*4)
            for _,t,v,_ in json.loads(raw,parse_float=D):
                i=int(v<0);G[t][i]+=abs(v);G[t][i+2]+=1
            days[k[:8]][k[-2:]]=tuple(event(G,q,j) for q,j in ((D('.1'),0),(D(1),0),(D(1),2)))
    out=defaultdict(Counter)
    assert sum(map(len,days.values()))==303
    for d,H in days.items():
        if set(H)!={'01','07','13','19'}:continue
        L=list(H.values())
        for i,label in enumerate(('0.1BTC','1BTC','count')):
            for year in (d[:4],'all'):
                c=out[year+':'+label];c['days']+=1
                F=[x[i] for x in L if x[i][0]]
                signs={x[0] for x in F}
                c['events']+=len(F);c['one_or_more']+=len(F)>=1;c['two_or_more']+=len(F)>=2
                c['conflict']+=len(signs)>1
                c['agree_multi']+=len(F)>=2 and len(signs)==1
                c['agree_multi_some_opposite_net']+=len(F)>=2 and len(signs)==1 and any(x[1] for x in F)
                c['agree_multi_two_opposite_net']+=len(F)>=2 and len(signs)==1 and sum(x[1] for x in F)>=2
                c['agree_multi_terminal']+=len(F)>=2 and len(signs)==1 and all(x[0]==x[2] for x in F)
    return out
if __name__=='__main__': print(json.dumps(run(sys.argv[1]),indent=2))
