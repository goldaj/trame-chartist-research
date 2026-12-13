from pathlib import Path
from hashlib import sha256
import json
import numpy as np
PINS={39:"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383",
96:"29a687be9dd5c3e74be9bc32531ccaba54b3702905c592ea91818a24ede00091",
103:"d206ccefcd0132d9394140183a2612a34dce97b2489bc227998b539d9bb09e9d",
108:"f9654d817655aacb04b9b6d915cea3cd05b2ab1ce64f5d2af410d0cd046e3df8",
114:"d817c6f18c17eb9cf9bcfe6c82bd05ad375812cf3f1707ff13887213aee2c64c"}
def main():
    panel={}
    for n,h in PINS.items():
        p=Path(f"daily{n}/private_predictions.npz")
        assert sha256(p.read_bytes()).hexdigest()==h
        panel[n]=np.load(p,allow_pickle=False)
    A=panel[39]
    for Z in panel.values():
        for k in ("t","y","prior","additive"):np.testing.assert_array_equal(A[k],Z[k])
    t,y,p,q=[A[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<1640995200 and np.all(np.diff(t)>0)
    W=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=q>p;good=base==y;s0=float(W[good].sum())
    err=W*~good
    flags=np.array([panel[n][k]>p for n,k in [(96,"crosscut"),(103,"quarry"),(108,"tessella")]]).T!=base[:,None]
    votes=flags.sum(1)
    assert (votes>0).sum()==866 and ((votes>0)&~good).sum()==413
    fallback=base^(votes>=3)
    np.testing.assert_array_equal(fallback,panel[114]["union"]>p)
    actual=float(W[fallback==y].sum())
    month=t.astype("datetime64[s]").astype("datetime64[M]")
    far=abs(q-p)>=.02
    rng=np.random.default_rng(20261213)
    O={}
    for tag in ("month_side","month_side_margin"):
        G=[]
        for m in np.unique(month):
            for b in (False,True):
                i=np.flatnonzero((month==m)&(base==b))
                if tag=="month_side_margin":G.extend([i[far[i]],i[~far[i]]])
                else:G.append(i)
        G=[g for g in G if len(g)]
        assert sum(map(len,G))==len(t)
        scores=np.full((1000,3),s0)
        expected=np.full(3,s0)
        mob=np.zeros(3,int)
        for g in G:
            f=flags[g];n=f.sum(1)
            assert len(g)==len(n)
            perm=[]
            for j in range(len(g)):
                r=np.roll(f,j,axis=0)
                assert np.array_equal(np.sort(r@np.array([1,2,4])),np.sort(f@np.array([1,2,4])))
                v=r.sum(1)
                perm.append([err[g][v>=k].sum() for k in (1,2,3)])
            scores+=np.array(perm)[rng.integers(len(g),size=1000)]
            for j,k in enumerate((1,2,3)):
                keep=n>=k
                expected[j]+=err[g].sum()*keep.mean()
                if keep.any() and not keep.all():mob[j]+=len(g)
        O[tag]=dict(groups=len(G),singletons=sum(len(g)==1 for g in G),movable=mob.tolist(),levels=[])
        for j,k in enumerate((1,2,3)):
            observed=s0+err[votes>=k].sum()
            O[tag]["levels"].append(dict(votes=k,oracle=float(observed),expected=float(expected[j]),
                q=np.quantile(scores[:,j],[.025,.5,.975]).tolist(),at_least_real=int((scores[:,j]>=observed-1e-14).sum())))
    print(json.dumps(dict(n=len(t),source_sha=PINS,reference=s0,unanimity=actual,vote_counts=np.bincount(votes,minlength=4).tolist(),controls=O)))
if __name__=="__main__":main()
