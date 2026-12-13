from pathlib import Path
from hashlib import sha256
import json,sys
import numpy as np
PINS=("a6e48c9749a8fbf5f0ac395e8e31e0a00cead469aeaec6c41f21e2ad45bd2a32",
      "2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
def load(p,pin):
    assert sha256(Path(p).read_bytes()).hexdigest()==pin
    return np.load(p,allow_pickle=False)
def stats(y,h):
    return float((h[y].mean()+h[~y].mean())/2)
def contrast(y,base,p,q,r,mean,agree):
    rows={}
    R=~base
    for name,h in zip(("base","energy","amplitude","phase","mean","agree"),(base,p,q,r,mean,agree)):
        rows[name]=dict(ba=stats(y,h),repairs=int((R&h).sum()),harms=int((base&~h).sum()),oracle=stats(y,base|h))
    rows["pair"]=dict(disagree=int((p!=q).sum()),repair_both=int((R&p&q).sum()),
            repair_only_energy=int((R&p&~q).sum()),repair_only_amplitude=int((R&~p&q).sum()),
            harm_both=int((base&~p&~q).sum()),harm_only_energy=int((base&~p&q).sum()),
            harm_only_amplitude=int((base&p&~q).sum()),pair_oracle=stats(y,base|p|q),
            triple_oracle=stats(y,base|p|q|r),additional_repairs_from_phase=int((R&~p&~q&r).sum()))
    assert rows["pair"]["disagree"]==sum(rows["pair"][k] for k in ("repair_only_energy","repair_only_amplitude","harm_only_energy","harm_only_amplitude"))
    return rows
def main(argv):
    v=lambda a:np.array(a,dtype=bool)
    y=v([0,0,1,1]);b=v([0,1,0,1]);p=v([1,1,0,1]);q=v([0,1,1,1])
    s=contrast(y,b,p,q,b,b,b);assert s["energy"]["ba"]==s["amplitude"]["ba"]==.75 and s["pair"]["pair_oracle"]==1
    C,T=[load(a,p) for a,p in zip(argv,PINS)]
    for k in ("t","y","prior","additive"):np.testing.assert_array_equal(C[k],T[k])
    t=C["t"];y=C["y"].astype(bool);u=C["prior"]
    assert t.size==1826 and not np.any(t>=1640995200) and np.all(np.diff(t)>0)
    x,z,w,v=[C[k] for k in ("additive","scaleecho","plain","phase")]
    b,p,q,r=(e>u for e in (x,z,w,v))
    mean=(z+ w)/2>u
    agree=np.where(p==q,p,b)
    f=[h==y for h in (b,p,q,r,mean,agree)]
    f0=contrast(y,*f)
    yr=t.astype("datetime64[s]").astype("datetime64[Y]")
    f1={str(k):contrast(y[yr==k],*[w[yr==k] for w in f]) for k in np.unique(yr)}
    print(json.dumps(dict(n=len(y),source_sha=PINS,pooled=f0,annual=f1)))
if __name__=="__main__":main(sys.argv[1:])
