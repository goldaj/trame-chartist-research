import contextlib, hashlib, io, itertools, json, runpy, sys
from pathlib import Path
import numpy as np

def main():
    pilot=Path(sys.argv[1])
    assert hashlib.sha256(pilot.read_bytes()).hexdigest()=="bd167f3e20d90152fa711956f2999de1a26e5a5026d981968959cbe64145bee9"
    original=sys.argv[:]
    try:
        sys.argv=[str(pilot),original[2]]
        with contextlib.redirect_stdout(io.StringIO()):
            q=runpy.run_path(str(pilot))
    finally: sys.argv=original
    tr=q["T"]<q["time"]("2020")
    m=(q["T"]>=q["time"]("2021"))&(q["T"]<q["time"]("2022"))
    V=q["V"];A=q["A"];y=q["Y"][m]
    W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    F=np.array([q["word"](v)[0] for v in W.tolist()])
    b=(q["fit"](A,tr)[m]>.5)==y
    h=(q["fit"](np.c_[A,F],tr)[m]>.5)==y
    v=h.astype(int)-b.astype(int)
    assert (sum(tr),len(y),sum(v>0),sum(v<0))==(274,365,5,0)
    z=np.where(y,v*sum(~y),v*sum(y))  # Integer numerator of balanced accuracy difference
    output={}
    for name,offset in [("unix_origin",0),("monday_origin",3)]:
        keys=(q["o"][m]//86400+offset)//7
        _,g=np.unique(keys,return_inverse=True)
        a=np.array([z[g==i].sum() for i in np.unique(g[v!=0])])
        w=list(itertools.product([-1,1],repeat=len(a)))
        output[name]=dict(active_blocks=len(a),p_two_sided=float(np.mean(np.abs(np.array(w)@a)>=abs(a.sum()))))
    print(json.dumps(dict(n=len(y),train=int(sum(tr)),repairs=int(sum(v>0)),harms=int(sum(v<0)),blocks=output),indent=2))
if __name__=="__main__":main()
