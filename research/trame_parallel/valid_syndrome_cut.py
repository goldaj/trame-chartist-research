"""Pair observed changes of boundaries with changes of existing predictions."""
from pathlib import Path
from hashlib import sha256
import json,sys
import numpy as np
from research.token_grammar import syndrome_h1_983 as h,syndrome_d1_895 as d

def score(model,ht,hx,ts,expected,path):
    x,ok,active=model.make(ht,hx,ts)
    p=np.load(path,allow_pickle=False);y=p['y'];prior=p['prior']
    assert ok.all() and len(ts)==len(y)
    assert np.array_equal(p['t'],ts+expected)
    a=x['front'][:,-4];b=x['perm'][:,-4]
    groups={"none":(a==0)&(b==0),"same_close":(a==b)&(a>0),"different_close":(a!=b)&(a>0)&(b>0),"one_closes":(a==0)^(b==0)}
    assert np.all(sum(groups.values())==1)
    result={}
    for age,k in (("long","cross"),("short","front_short")):
        u=p[k]>prior;v=p['perm_'+age]>prior
        result[age]={key:{"n":int(g.sum()),"decisions_changed":int((g&(u!=v)).sum()),
            "gain_permuted":int((g&(v==y)&(u!=y)).sum()),"gain_natural":int((g&(u==y)&(v!=y)).sum())}
            for key,g in groups.items()}
        assert sum(z["decisions_changed"] for z in result[age].values())==int((u!=v).sum())
    return {"by_support":result,"sha256":sha256(Path(path).read_bytes()).hexdigest(),"base_closes":int(active.sum())}
def run(x,y):
    root=Path(".");f=root/"input";d.check()
    tr=h.tr;assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert a["t"].max()<tr.END and b["t"].max()<tr.END
    j=score(h,ht,hx,a["t"]-3*tr.H1,3*tr.H1,x)
    k=score(d,ht,hx,b["t"]-2*tr.DAY,2*tr.DAY,y)
    assert (j["base_closes"],k["base_closes"])==(29602,1506)
    return dict(h1=j,d1=k)
if __name__=="__main__": print(json.dumps(run(*sys.argv[1:]),sort_keys=True,indent=2))
