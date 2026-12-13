from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
RELEASES=["2017-03-20","2017-04-24","2017-05-22","2017-06-26","2017-07-27","2018-01-22","2018-02-26","2018-03-26","2018-04-23","2019-01-28","2019-02-25","2019-03-25","2019-04-22","2020-03-23","2020-04-20","2020-05-26","2020-06-22","2020-07-21","2021-01-25","2021-02-22","2021-03-22"]
SHA="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
def report(file):
    f=Path(file);assert sha256(f.read_bytes()).hexdigest()==SHA
    with np.load(f,allow_pickle=False) as z:t,y,p,q=[z[k] for k in ("t","y","prior","cut")]
    assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0) and np.all(np.diff(t)>0)
    y=y.astype(bool);ok=(q>p)==y;origin=t-3600
    day=np.array(RELEASES,dtype="datetime64[D]")
    admissible=(day+np.timedelta64(1,"D")).astype("datetime64[s]").astype("int64")
    y2020=np.array([r.startswith('2020') for r in RELEASES]);assert len(RELEASES)==21 and y2020.sum()==5
    age=origin[:,None]-admissible[None,:]
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=100*float(w@ok)
    out={"n":len(t),"base":base,"scenarios":{}}
    for hours in (6,24,168,720):
        clauses=(0<=age)&(age<hours*3600)
        row={}
        for k,m in (("all21",clauses),("only2020",clauses[:,y2020]),("ex2020",clauses[:,~y2020])):
            sel=m.any(1); err=sel&~ok
            ceiling=100*float(w@(ok|sel))
            row[k]=dict(hours=int(sel.sum()),overlap_removed=int(m.sum()-sel.sum()),
                 class_errors=[int((err&(y==c)).sum()) for c in (0,1)],
                 ceiling=ceiling,gain=ceiling-base)
        row["shared_hours"]=int((clauses[:,y2020].any(1)&clauses[:,~y2020].any(1)).sum())
        out["scenarios"][hours]=row
    print(json.dumps(out,indent=2))
if __name__=="__main__":report(sys.argv[1])
