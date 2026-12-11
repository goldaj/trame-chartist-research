"""Audit of frozen D1-1217 probabilities. No new model."""
import sys,json
import numpy as np
def run(path):
    d=np.load(path); t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool)
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(t)==1826 and list(np.unique(years))==list(range(2017,2022))
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    a=d["cross"]>p; vals={}
    for k in ("one_word_long","fixed_long","base"):
        b=d[k]>p
        z=(a==y).astype(int)-(b==y).astype(int)
        vals[k]=dict(switched=int((a!=b).sum()),better=int((z==1).sum()),worse=int((z==-1).sum()),by_year_pp={str(int(yr)):round(float(100*(w*z)[years==yr].sum()),6) for yr in np.unique(years)})
        assert np.array_equal(a!=b,z!=0)
    print(json.dumps(vals,sort_keys=True))
if __name__=="__main__":run(sys.argv[1])
