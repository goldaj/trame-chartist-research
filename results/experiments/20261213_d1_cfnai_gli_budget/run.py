
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
CF=["2020-03-23","2020-04-20","2020-05-26","2020-06-22","2020-07-21"]
GL=["2019-01-31","2019-04-30","2019-07-31","2020-04-27","2020-07-30","2020-10-26","2021-01-28","2021-04-27","2021-07-28","2021-10-27"]
def run(file):
    f=Path(file)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","additive","prior")]
    assert len(t)==1826 and t[0]==1483228800 and t[-1]<1640995200 and (t%86400==0).all() and (np.diff(t)==86400).all()
    y=y.astype(bool);ok=(q>p)==y;origin=t.astype("datetime64[s]").astype("datetime64[D]")-np.timedelta64(1,"D")
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=100*float(w@ok);assert round(base,3)==54.521
    def mask(d,N):
        age=(origin[:,None]-np.array(d,dtype="datetime64[D]")[None,:]).astype(int)-1
        return ((age>=0)&(age<N)).any(1)
    def score(m):
        e=m&~ok
        return dict(n=int(m.sum()),err=[int((e&(y==c)).sum()) for c in (0,1)],
                    ceil=100*float(w@(ok|m)),weighted_gain=100*float(w@e))
    out={"n":len(t),"base":base}
    for N in (7,30):
        g=mask(GL,N)
        out[N]={"gli":score(g)}
        assert round(out[N]["gli"]["ceil"],3)=={7:56.283,30:62.038}[N]
        for k,d in (("CF5",CF),("CF_revisions4",CF[1:])):
            m=mask(d,N)
            out[N][k]=dict(cf=score(m),intersection=score(m&g),
                      unique_CF=score(m&~g),union=score(m|g))
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(sys.argv[1])
