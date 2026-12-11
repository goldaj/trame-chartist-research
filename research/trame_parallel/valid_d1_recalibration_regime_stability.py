"""Read D1-1231 predictions already produced; do not fit."""
import json,sys,numpy as np
def run(path):
    d=np.load(path);r=d;t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool);base=d["base"]>p;call=d["cross"]>p
    year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(t)==1826 and list(np.unique(year))==list(range(2017,2022))
    w=np.where(y,.5/y.sum(),.5/(~y).sum());flip=base!=call;wrong=base!=y
    z=(call==y).astype(int)-(base==y).astype(int)
    assert np.array_equal(flip,z!=0) and flip.sum()==705
    d={"all":np.ones(len(t),bool),"base_up":base,"base_down":~base}
    d.update({str(j):year==j for j in np.unique(year)})
    return {k:dict(n=int(m.sum()),before_wrong=int((m&wrong).sum()),flips=int((m&flip).sum()),
            fixed=int((m&(z==1)).sum()),broken=int((m&(z==-1)).sum()),delta_pp=float(100*(w[m]*z[m]).sum()),
            delta_brier=float((((r["cross"]-y)**2-(r["base"]-y)**2)[m]).mean())) for k,m in d.items()}
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
