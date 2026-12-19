from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
older,rank,*args=sys.argv[1:]
def run(name):
 sys.argv=[name,*args]
 with contextlib.redirect_stdout(io.StringIO()):
  return runpy.run_path(name)
e=run(older); r=run(rank)
assert np.array_equal(e["t"],r["t"]) and np.array_equal(e["y"],r["y"]) and np.array_equal(e["tr"],r["tr"])
assert abs(e["out"]["events"]["ba"]-55.035680641689524)<1e-10
assert abs(r["out"]["native"]["ba"]-55.55275005599349)<1e-10
pred={"quantiles":r["a"]["native"],"rhythm":r["fit"](np.c_[r["W"],e["E"]]),"fixed_clock":r["fit"](np.c_[r["W"],e["F"]]),"permuted":r["fit"](np.c_[r["W"],e["P"]])}
q=r["q"];b=pred["quantiles"]; a=pred["rhythm"]
out={k:{"ba":r["ba"](v),"repairs":int(((v==q)&(b!=q)).sum()),"harms":int(((v!=q)&(b==q)).sum()),"lower95_vs_quantiles_pp":r["bound"](v,b)} for k,v in pred.items()}
print(json.dumps({"train":int(r["tr"].sum()),"test":int(r["de"].sum()),"rows":out,"lower_rhythm_pp":{k:r["bound"](a,v) for k,v in pred.items() if k!="rhythm"},
 "parents_sha256":[hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (older,rank)]},indent=2))
