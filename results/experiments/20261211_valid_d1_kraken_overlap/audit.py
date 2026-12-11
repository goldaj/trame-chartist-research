import sys,runpy,contextlib,io,json,itertools
import numpy as np
p=sys.argv.pop(1)
with contextlib.redirect_stdout(io.StringIO()):
    z=runpy.run_path(p)
t=z["test"]; y=z["yy"][t]; base=z["b0"][t]; thr=z["pp"][t]
arms={k:v[t]>thr for k,v in z["arms"].items() if k in ("delta","lag","level")}
results={}
for keys in itertools.chain(itertools.combinations(arms,2),[tuple(arms)]):
    c=np.vstack([(arms[k]==y)&(base!=y) for k in keys])
    fixes=c.any(axis=0)
    errors=base!=y
    oracle=np.where(fixes,y,base)
    results[",".join(keys)]={"union":int(fixes.sum()),"all":int(c.all(axis=0).sum()),"base_errors":int(errors.sum()),
      "max_num": float(z["ba"](oracle,y)),"uniques":[int((c[i]&(c.sum(axis=0)==1)).sum()) for i in range(len(keys))]}
print(json.dumps(results))
for keys in (("delta","level"),tuple(arms)):
    mask=np.logical_and.reduce([arms[k]!=base for k in keys]); pred=np.logical_xor(base,mask)
    print(json.dumps({"consensus":keys,"n":int(mask.sum()),"fixes":int((mask&(pred==y)).sum()),"harms":int((mask&(pred!=y)).sum()),"ba":z["ba"](pred,y)}))
