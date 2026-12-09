"""H1-763: incremental oracle/error overlap audit, not a forecast."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.metaheadroom_h1_740 import PINS as old,ba
from research.token_grammar.wickchoir import summary
PROTOCOL="411e5c514c608f7be9afb03c994eaba597ae1813"
NEW={"innovation":752,"suffix":753,"tree":754,"dialect":759,"macro":761,"rank":762}
def outside(y,b,older,new):
    a=~(b==y)&~np.any(older==y,axis=0)
    z=(new==y)&a
    return a,z
def check():
    y=np.array([0,1,1],bool);b=np.array([0,0,0],bool)
    a,z=outside(y,b,np.array([[0,1,0]],bool),np.array([[1,0,1]],bool))
    np.testing.assert_equal(a,[False,False,True]);np.testing.assert_equal(z,[[False,False,True]])
def run(out):
    check();record={};sc=[];hashes={};columns={**old,**NEW}
    for k,j in columns.items():
        p=Path(f"exotic{j}/a/private_predictions.npz");hashes[k]=sha256(p.read_bytes()).hexdigest()
        with np.load(p,allow_pickle=False) as f:
            if not record:record={n:f[n] for n in ("t","y","prior","base")}
            else:
                for n,v in record.items():np.testing.assert_equal(f[n],v)
            x=f["cross"];assert np.isfinite(x).all()
            if "adjustable" in f:
                a=f["adjustable"].astype(bool);np.testing.assert_equal(x[~a],f["base"][~a])
            sc.append(x)
    t,y,pr,q=(record[n] for n in ("t","y","prior","base"))
    assert len(t)==43800 and t.max()<tr.END and np.all(np.diff(t)>0)
    y=y.astype(bool);b=q>pr;v=np.array(sc);d=v>pr;first,second=d[:5],d[5:]
    orig=(b==y)|np.any(first==y,axis=0);assert np.isclose(ba(y,orig),.63069,atol=.00001)
    blind,z=outside(y,b,first,second);count=z.sum(0);covered=(count>0);years=t.astype("datetime64[s]").astype("datetime64[Y]")
    score=dict(cross=v.mean(0),base=q)
    est=summary(t,y,pr,score)
    major=d.sum(0)>=6;un=np.where(d.all(0),True,np.where((~d).all(0),False,b))
    out.write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=hashes,n=len(t),blind=int(blind.sum()),novel=int(covered.sum()),new_cases={k:[int(a.sum()),int((a&(count==1)).sum())] for k,a in zip(NEW,z)},
      by_year={str(j):[int((blind&(years==j)).sum()),int((covered&(years==j)).sum())] for j in np.unique(years)},
      old_ceiling=ba(y,orig),new_ceiling=ba(y,orig|covered),majority=ba(y,major==y),unanimity=ba(y,un==y),actual=est),indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
