from pathlib import Path
from statistics import median
from datetime import datetime,timezone
from collections import defaultdict, Counter
from decimal import Decimal as D
from zipfile import ZipFile
from hashlib import sha256
import sys,json
def emit(T,off=None):
    state=0
    for a,b in zip(*T):
        if off is not None:a,b=(a+off)//60000,(b+off)//60000
        s=(b>a)-(b<a)
        if state*s<0:return max(a,b) if off is None else (max(a,b)+1)*60000-off,s
        if s:state=s
def run(zipname):
    out=defaultdict(Counter);gaps=defaultdict(list)
    with ZipFile(zipname) as z:
        m=json.loads(z.read('manifest.json'));assert len(m)==405
        names=set(z.namelist())
        for k,r in m.items():
            f='windows/'+k+'.json'
            if f not in names:continue
            raw=z.read(f);assert r['valid'] and r['sha256']==sha256(raw).hexdigest()
            end=int(datetime.strptime(k,'%Y%m%dT%H').replace(tzinfo=timezone.utc).timestamp()*1000)-300000
            A=defaultdict(lambda:[D(0),D(0)])
            for _,t,v,_ in json.loads(raw,parse_float=D):
                assert end-720000<=t<end
                A[t][int(v<0)]+=abs(v)
            for q in (D('.1'),D(1)):
                C=[D(0),D(0)];T=[[],[]]
                for t,v in sorted(A.items()):
                    for side in range(2):
                        C[side]+=v[side]
                        while len(T[side])<20 and C[side]>=q*(len(T[side])+1):T[side].append(t)
                c=out[str(q)];c['windows']+=1
                F=emit(T);c['fine']+=bool(F);E=[]
                for ph in (0,15000,30000,45000):
                    R=emit(T,ph)
                    if R:
                        assert F and R[0]>F[0]
                        c['outside_window']+=R[0]>end
                        if R[0]<=end:
                            E.append(R);c[f'phase_{ph}_valid']+=1
                            c[f'phase_{ph}_reverse']+=R[1]!=F[1]
                            gaps[(str(q),ph)].append(R[0]-F[0])
                c['any_valid']+=bool(E)
                c['all_valid']+=len(E)==4
                c['conflict']+=len({i[1] for i in E})>1
                c['all_same']+=len(E)==4 and len({i[1] for i in E})==1
                c['all_same_wrong']+=len(E)==4 and all(i[1]!=F[1] for i in E)
    assert all(v['windows']==303 for v in out.values())
    return {'counts':out,'median_delay_ms':{f'{q}:{p}':median(v) for (q,p),v in gaps.items()}}
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
