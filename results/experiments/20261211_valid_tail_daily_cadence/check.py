import sys,json,numpy as np
from pathlib import Path
from importlib.machinery import SourceFileLoader
p=Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=True)
SourceFileLoader("matched_d1",sys.argv[2]).load_module().run(p)
z=np.load(p/"private_predictions.npz")
date=z["t"].astype("datetime64[s]");assert date.max()<np.datetime64("2022-01-01")
y=z["y"].astype(bool)[28:];month=date.astype("datetime64[M]")[28:];prior=z["prior"][28:];base=z["base"][28:];rng=np.random.default_rng(59)
def test(p,q):
 aa=(p>prior)==y;bb=(q>prior)==y;d=aa.astype(int)-bb
 _,g=np.unique(month,return_inverse=True)
 p0=np.bincount(g,weights=(~y)*d);p1=np.bincount(g,weights=y*d)
 n0=np.bincount(g,weights=~y);n1=np.bincount(g,weights=y)
 b=rng.integers(0,len(n0),size=(12000,len(n0)))
 draw=(p0[b].sum(1)/n0[b].sum(1)+p1[b].sum(1)/n1[b].sum(1))/2
 return dict(delta=float((p0.sum()/n0.sum()+p1.sum()/n1.sum())/2),ci95=np.quantile(draw,[.025,.975]).tolist(),fixes=int((d==1).sum()),spoils=int((d==-1).sum()))
arms=tuple("cadence_"+str(k) for k in (0,7,14,21,28))
a={k:dict(vs_base=test(z[k][28:],base),vs_current=test(z[k][28:],z["cadence_0"][28:])) for k in arms}
a["support"]=int(len(y));a["mask_n_full_monitor_train"]=json.loads((p/"metrics.json").read_text())["cadence_masks"]
(p/"audit.json").write_text(json.dumps(a,sort_keys=True,indent=2))
