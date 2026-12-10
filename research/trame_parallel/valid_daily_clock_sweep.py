"""Chronological diagnosis of close-as-open grouping; no labels or refit."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.ranktear_d1_864 import make_days as a
from research.token_grammar.twoparse_d1_865 import make_days as b
from research.token_grammar.twoparseopen_d1_866 import make_days as c
from research.token_grammar.hullgate_d1_867 import make as d,score
from research.token_grammar.hullalias_d1_868 import windows,poly_times
from research.token_grammar.latticedaily_d1_869 import make as e

def main():
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(Path("."),38)
    end=dt["t"]-2*tr.DAY
    assert len(end)==1826 and dt["t"].max()<tr.END
    ht,hx=read("H1",folder,tr.H1);out={}
    for name,k,fn in [("864","tear",a),("865","dual",b),("866","front",c),("867","hull",d),("869","lattice",e)]:
        before,old=fn(ht,hx,end)[:2]
        after,new=fn(ht-tr.H1,hx,end)[:2]
        u,v=before[k],after[k]; both=old&new
        out[name]=dict(matched=int(both.sum()),different_payload=int((both&(u!=v).any(1)).sum()),
             different_first_field=int((both&(u[:,0]!=v[:,0])).sum()),
             previous=int((old&(u[:,0]>0)).sum()),corrected=int((new&(v[:,0]>0)).sum()))
    q=windows(ht-tr.H1,hx,end)
    out["868"]={}
    for bp in (1,5,10):
        w=np.rint(q*10000/bp).astype(int).cumsum(1)
        u,_,_=score(w);v=poly_times(w)
        out["868"][bp]={"triangle":int((u>0).sum()),"polygon":int((v>0).sum()),
            "distinct_boundaries":int((u!=v).sum())}
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":main()
