"""Matched changes from LZ parser initialization, no fit."""
import json,sys,numpy as np
from pathlib import Path
from research.token_grammar.m1_joint_split_lexical_h1_1324 import decide_batch,tr,read
def run(path):
    d=np.load(path); t=d["t"];mon=d["valid"];root=Path(".");f=root/"input"
    assert len(t)==43800 and t.max()<tr.END
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    mt,mx=read("M1",f,60);collector={k:[] for k in ("now0","lag0","now_true","lag_true","keep")}
    for j in range(0,len(t),512):
        want=(t[j:j+512]-3*tr.H1)[:,None]-60*np.arange(208,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        closes=mx[ix[:,16:],3];vol=mx[ix[:,1:],4]
        keep=mon[j:j+512]&(mt[ix]==want).all(1)&np.isfinite(vol).all(1)&(vol>=0).all(1)
        v=np.where(np.isfinite(vol),vol,0).reshape(-1,26,8).sum(2)
        keep&=(v[:,:2]>0).all(1)
        assert np.isfinite(closes[keep]).all() and (closes[keep]>0).all()
        r=np.diff(np.log(np.where(keep[:,None],closes,1)),axis=1).reshape(-1,24,8).sum(2)
        s=(r>0).astype(int);q=(v[:,1:]>v[:,:-1]).astype(int)
        x=q[:,1:];Now=x.copy();Now[:,0]=0
        Late=np.c_[np.zeros(len(s),int),Now[:,:-1]]
        for k,b in (("now0",Now),("lag0",Late),("now_true",x),("lag_true",q[:,:-1])):
            collector[k].append(decide_batch(s,b))
        collector["keep"].append(keep)
    o={k:np.concatenate(v) for k,v in collector.items()};m=o.pop("keep")
    o={k:v[m] for k,v in o.items()}
    for k in o:assert len(o[k])==m.sum()
    def comp(a,b):
        x,y=o[a],o[b]
        return dict(changed_existence=int((x[:,0]!=y[:,0]).sum()),changed_word=int((x!=y).any(1).sum()),
            common_closed=int(((x[:,0]>0)&(y[:,0]>0)).sum()))
    return dict(n=len(t),old_supported=int(mon.sum()),new_common=int(m.sum()),minute_pins=pins,
        closed={k:int(v[:,0].sum()) for k,v in o.items()},
        comparisons={a+"__"+b:comp(a,b) for a,b in (("now0","now_true"),("lag0","lag_true"),("now0","lag0"),("now_true","lag_true"))})
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
