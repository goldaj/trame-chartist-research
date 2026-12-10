"""Only audit coverage and matching without labels or fitting."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.latticedaily_d1_869 import make,tr,read
from research.token_grammar.venueglyph_h1 import tape
def main():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t=dt["t"];end=t-2*tr.DAY
    ht,hx=read("H1",f,tr.H1);b,pins,bad=tape(root/"crossvenue02")
    bt=np.array(sorted(b));bx=np.c_[np.array([b[k] for k in bt]),np.ones(len(bt))]
    a,g,_=make(ht-tr.H1,hx,end);c,l,_=make(bt-tr.H1,bx,end)
    gate=int(np.datetime64("2020-01-01","s").astype(int))
    ok=g&l;ev=(t>=gate)&ok
    raw=(t>=gate)&g
    u,v=a["lattice"][ev],c["lattice"][ev]
    both=(u[:,0]>0)&(v[:,0]>0)
    print(json.dumps(dict(n_requested=int(raw.sum()),n_train=int((ok&(t<gate-20*tr.DAY)).sum()),
        n_eval=int(ev.sum()),guard_aborted=True,exact_boundary_when_both=int((both&(u[:,0]==v[:,0])).sum()),
        exact_token_when_both=int((both&(u==v).all(1)).sum()),both=int(both.sum()),
        stamp=int((u[:,0]>0).sum()),binance=int((v[:,0]>0).sum()),binance_pins=pins,
        by_year={str(y):[int((raw&(t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970==y)).sum()),
         int((ev&(t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970==y)).sum())] for y in (2020,2021)}),
        sort_keys=True,indent=2))
if __name__=="__main__":main()
