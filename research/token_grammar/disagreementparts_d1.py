"""D1-500: descriptive partition of seven already-resolved comparisons."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
P="1a46dc267d8cf53df11d4b561e106093d50f02e8"
C=(490,491,493,494,495,498,499)
def partition(y,p,c):
    change=p[None,:]!=c
    repaired=change&(c==y)
    harmed=change&(c!=y)
    np.testing.assert_equal(change,repaired|harmed)
    assert not (repaired&harmed).any()
    return change,repaired,harmed
def count(a):return int(a.sum())
def check():
    y=np.array([0,1,1],bool);p=np.array([1,1,0],bool)
    c=np.array([[0,0,0],[0,1,1]],bool)
    a,r,h=partition(y,p,c)
    assert count(a)==4 and count(r)==3 and count(h)==1
def stats(files):
    arrays=[];evidence={}
    for path in files:
        evidence[str(path)]=sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as d:
            arrays.append({k:d[k] for k in ("t","y","base","prior","cross")})
    first=arrays[0]
    for g in arrays[1:]:
        for k in ("t","y","base","prior"):
            np.testing.assert_equal(g[k],first[k]);assert g[k].tobytes()==first[k].tobytes()
    t,y,p,b=(first[k] for k in ("t","y","prior","base"))
    assert len(t)==1826 and t.max()<int(np.datetime64("2022-01-01","s").astype(int))
    c=np.array([g["cross"]>p for g in arrays]);d,r,h=partition(y,b>p,c)
    mass=abs(b-p);lo,hi=np.quantile(mass,[.1,.25]); uniq=r.sum(0)==1
    rows={}
    for i,k in enumerate(C):
        rows[str(k)]=dict(changed=count(d[i]),corrected=count(r[i]),degraded=count(h[i]),
            repaired_up=count(r[i]&y),harmed_up=count(h[i]&y),repaired_nonup=count(r[i]&~y.astype(bool)),
            harmed_nonup=count(h[i]&~y.astype(bool)),exclusive_repair=count(r[i]&uniq),
            lower10_changes=count(d[i]&(mass<=lo)),lower25_changes=count(d[i]&(mass<=hi)))
    de=d.any(0)
    macro=np.array([k in (491,499) for k in C])
    rm=r[macro].any(0);rp=r[~macro].any(0)
    return dict(n=len(t),evidence_sha256=evidence,by_cycle=rows,
      universe_changed=count(de),universe_repairable=count(r.any(0)),exclusive_repairable=count(uniq),
      macro_repairable=count(rm),price_family_repairable=count(rp),macro_only=count(rm&~rp),
      overlap=count(rm&rp),lowest10_n=count(mass<=lo),lowest25_n=count(mass<=hi),
      lowest10_disagreement=count(de&(mass<=lo)),lowest25_disagreement=count(de&(mass<=hi)))
def run(out):
    check()
    paths=[Path("daily"+str(i)+"/a/private_predictions.npz") for i in C[:-1]]
    lr={str(delay):stats(paths+[Path(f"daily499/a/private_{delay}.npz")]) for delay in (2,5)}
    out.write_text(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),guards=lr),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
