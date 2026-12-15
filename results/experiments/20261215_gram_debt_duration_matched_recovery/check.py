from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
import hashlib,io,contextlib,json,runpy,sys
def main():
    src=Path(sys.argv[1])
    raw=src.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="8055672f726baef8b71292985e5c906991c393ec9a722c223142b2ed9ae7f293"
    with contextlib.redirect_stdout(io.StringIO()):
        b=runpy.run_path(str(src))
    parse=b["parse"]
    a=(-2,-2,0,-2,2,-2);z=(-2,-2,0,2,-2,-2)
    A=parse(a,"frozen");Z=parse(z,"frozen")
    assert [j for j,s in A]==[j for j,s in Z] and sum(a)==sum(z)
    assert sum(map(abs,a))==sum(map(abs,z)) and sorted(s for j,s in A)==sorted(s for j,s in Z)
    assert A!=Z and (a[-2]==a[-1])!=(z[-2]==z[-1])
    sets={k:defaultdict(Counter) for k in ("duration","multiset","ordered")}
    rows=[]
    for r in product(range(-2,3),repeat=6):
        E=parse(r,"frozen");days=tuple(j for j,s in E);word=tuple(s for j,s in E)
        for k in range(1,len(r)):
            assert tuple((j,s) for j,s in E if j<=k)==parse(r[:k],"frozen")
        x=[b["sign"](z) for z in r if z]
        prop=int(x[-2]==x[-1]) if len(x)>=2 else -1
        stem=(len(r),sum(map(abs,r)),sum(r),len(r)-(days[-1] if days else 0),days)
        v={"duration":stem,"multiset":(stem,tuple(sorted(word))),"ordered":(stem,word)}
        for k,j in v.items():sets[k][j][prop]+=1
        rows.append((v,prop))
    def cert(k,v):return len(sets[k][v[k]])==1
    measures={k:dict(groups=len(g),mixed_groups=sum(len(d)>1 for d in g.values()),
                    certified=sum(sum(d.values()) for d in g.values() if len(d)==1)) for k,g in sets.items()}
    added=sum(cert("ordered",v) and not cert("multiset",v) for v,_ in rows)
    # Refining a signature cannot invalidate a certificate.
    assert all(not cert("duration",v) or cert("multiset",v) for v,_ in rows)
    assert all(not cert("multiset",v) or cert("ordered",v) for v,_ in rows)
    assert any(not cert("ordered",v) for v,_ in rows)
    print(json.dumps(dict(paths=len(rows),parser_sha=hashlib.sha256(raw).hexdigest(),
      appearances_by_target=dict(Counter(p for _,p in rows)),ordered_only=added,measures=measures),indent=2))
if __name__=="__main__":main()
