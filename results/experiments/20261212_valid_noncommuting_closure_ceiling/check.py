import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from closure_input import letters, tokenize, read
from research.token_grammar import triscope as tr

def masks(times,events):
    stamps=np.array([t for t,e in events])
    ok=np.array([e[0]=='closed' for t,e in events])
    zero=np.array([e[0]=='closed' and e[1]==0 and e[3]>0 for t,e in events])
    i=np.searchsorted(stamps,times,side='right')-1
    k=np.maximum(i,0)
    return {(r,a):(i>=0)&q[k]&(times-stamps[k]<=a*3600)
            for r,q in [('all',ok),('zero',zero)] for a in [0,1,4]}

if __name__=='__main__':
    fake=masks(np.arange(6)*3600,[(3600,('closed',0,(1,1,1,1),2)),(10800,('expired',)),(14400,('closed',0,(1,1,1,1),0))])
    assert fake['zero',4].tolist()==[False,True,True,False,False,False]
    assert fake['all',1].tolist()==[False,True,True,False,True,True]
    t,a=read("H1",Path("input"),3600)
    i,j=np.searchsorted(t,[1483228800,1640995200])
    assert sha256(t[:j].astype('<i8').tobytes()+a[:j].astype('<f8').tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    ev=[(t[i+k],e) for k,e in tokenize(letters(t,a)[i:j])]
    base,pin=tr.hourly(Path("."),54)
    assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
    end,y,prior,pred=(base[k] for k in ("t","y","prior","cut"))
    assert len(y)==43800 and y.dtype==bool and end.max()<1640995200
    hit=(pred>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    out=dict(reference=float(w@hit),n=len(y),results={})
    for (r,age),active in masks(end-3600,ev).items():
        fixed=active&~hit
        out['results'][str((r,age))]=dict(origins=int(active.sum()),errors=int(fixed.sum()),upper=float(w@(hit|active)))
    print(json.dumps(out))
