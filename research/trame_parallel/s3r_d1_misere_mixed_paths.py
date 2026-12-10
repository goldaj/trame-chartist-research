"""D1-987: audit support and bit isometries of the misere cut."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-987-misere-mixed-paths-pre"
W=10
C=24
from research.trame_parallel.s3r_exotic_misere_mixed_paths_v2 import cuts

def audit():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(root,38);t=dt["t"]; assert len(t)==1826 and t.max()<tr.END
    ht,rows=read("H1",f,tr.H1)
    days=ht[ht%tr.DAY==0]; j=np.searchsorted(ht,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(ht[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; days=days[keep]
    rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=t[:,None]-2*tr.DAY-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(days,grid),len(days)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    ok=(days[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    ok&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[ok]>0,np.log(c[ok]/o[ok]),0.)
    x=(v[ok,C:]>np.median(v[ok,:C],axis=1)[:,None]).astype(np.int8)
    y=(r[:,C:]>np.median(r[:,:C],axis=1)[:,None]).astype(np.int8)
    a,m=cuts(2*x+y)
    steps={}
    for name,z in (("swap",2*y+x),("complement_body",2*x+(1-y)),("complement_volume",2*(1-x)+y)):
        b,n=cuts(z);steps[name]=int(((a!=b)|(m!=n)).sum())
    assert (a>0).sum()==215
    out=dict(protocol=PROTOCOL,monitor_origins=len(t),monitor_valid=int(ok.sum()),old_closes=int((a>0).sum()),mixed_closes=int((m>0).sum()),different_boundaries_after_isometry=steps,source_sha256=tr.SOURCE)
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    audit()
