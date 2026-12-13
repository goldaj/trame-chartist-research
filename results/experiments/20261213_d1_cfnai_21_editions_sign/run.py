import hashlib, json, sys
from pathlib import Path
import numpy as np
RELEASES=[["2017-03-20",0.34],["2017-04-24",0.08],["2017-05-22",0.49],["2017-06-26",-0.26],["2017-07-27",0.13],["2018-01-22",0.27],["2018-02-26",0.12],["2018-03-26",0.88],["2018-04-23",0.1],["2019-01-28",0.27],["2019-02-25",-0.43],["2019-03-25",-0.29],["2019-04-22",-0.15],["2020-03-23",0.16],["2020-04-20",-4.19],["2020-05-26",-16.74],["2020-06-22",2.61],["2020-07-21",4.11],["2021-01-25",0.52],["2021-02-22",0.66],["2021-03-22",-1.09]]
def run(path):
    f=Path(path)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","additive","prior")]
    assert len(t)==1826 and (t%86400==0).all() and (np.diff(t)==86400).all() and t[0]==1483228800 and t[-1]<1640995200
    y=y.astype(bool); b=q>p; o=t.astype("datetime64[s]").astype("datetime64[D]")-np.timedelta64(1,"D")
    date=np.array([r[0] for r in RELEASES],dtype="datetime64[D]")
    sign=np.array([r[1]>0 for r in RELEASES])
    age=(o[:,None]-date[None,:]).astype(int)-1
    cells=(age>=0)&(age<7)
    assert (cells.sum(1)<=1).all() and (cells.sum(0)==7).all()
    m=cells.any(1); ix=cells.argmax(1); fresh=np.where(m,sign[ix],b)
    delta=np.diff(date).astype(int); consecutive=np.r_[False,(delta>=21)&(delta<=45)]
    c=m&consecutive[ix]; prev=sign[np.maximum(ix-1,0)]
    matched=np.where(c,sign[ix],b); stale=np.where(c,prev,b)
    def rates(y,s,b,mask):
        w=np.where(y,.5/y.sum(),.5/(~y).sum())
        ok=b==y; good=(s==y)&~ok; bad=(s!=y)&ok
        def by(v):return [int((v&(y==k)).sum()) for k in (0,1)]
        return dict(n=len(y),support=int(mask.sum()),base=100*float(w@ok),
                    score=100*float(w@(s==y)),repairs=by(good),harms=by(bad),
                    ceiling=100*float(w@(ok|mask)))
    early=o<np.datetime64("2020-01-01")
    out={"full":rates(y,fresh,b,m),"fresh_matched":rates(y,matched,b,c),
         "stale_matched":rates(y,stale,b,c),"editions":len(date),
         "matched_editions":int(consecutive.sum()),"sign_swaps":int((c&(sign[ix]!=prev)).sum()/7)}
    for k,j in (("early",early),("late",~early)):
        out[k]=rates(y[j],fresh[j],b[j],m[j])
    assert round(out["full"]["base"],3)==54.521
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(sys.argv[1])
