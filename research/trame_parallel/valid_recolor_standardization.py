import json,sys,numpy as np
from pathlib import Path
from research.token_grammar import online_coloring_repairs_h1_1103 as h, online_coloring_repairs_d1_1003 as d
from research.token_grammar.wickchoir import summary
SCALES=[]
def bounded(x,y,train,ev):
    a=x[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0));raw=a[:,-3].std()
    if raw>0:
        sd[-3]=max(.01,raw)
        SCALES.append(float(sd[-3]))
    u=(a-mu)/sd;v=(x[ev]-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-y[train].mean())/len(u))
    return v@f
def one(m,dest,old):
    SCALES.clear();m.fit=bounded;m.run(dest)
    with np.load(dest/"private_predictions.npz",allow_pickle=False) as fresh, np.load(old,allow_pickle=False) as prior:
        for key in ("t","y","prior","base","nofix_long","nofix_short","nofix_early"):
            np.testing.assert_array_equal(fresh[key],prior[key])
        t,y,p=(fresh[x] for x in ("t","y","prior"))
        out={}
        for w in ("long","short","early"):
            k="cross" if w=="long" else "front_"+w
            v,oldv,control=fresh[k],prior[k],fresh["nofix_"+w]
            out[w]=summary(t,y,p,{"cross":v,"base":fresh["base"],"legacy":oldv,"nofix":control})
            out[w]["changes_vs_legacy"]=int(((v>p)!=(oldv>p)).sum())
        return dict(scales=sorted(set(SCALES)),paired=out)
if __name__=="__main__":
    root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
    stats=dict(H1=one(h,root/"H1",sys.argv[2]),D1=one(d,root/"D1",sys.argv[3]))
    (root/"summary.json").write_text(json.dumps(stats,sort_keys=True,indent=2)+"\n")
