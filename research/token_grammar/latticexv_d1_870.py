"""Cross-feed transfer for D1 LATTICEGATE on matched origins."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.latticedaily_d1_869 import make,fit,tr,summary,read,check
from research.token_grammar.venueglyph_h1 import tape

def run():
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38)
    t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);end=t-2*tr.DAY
    b,pins,bad=tape(root/"crossvenue02")
    bt=np.array(sorted(b));bx=np.c_[np.array([b[k] for k in bt]),np.ones(len(bt))]
    assert bt.max()<=tr.END and (np.diff(bt)>0).all()
    a,good,_=make(ht,hx,end);c,live,_=make(bt-tr.H1,bx,end)
    mat={"stamp":a["lattice"],"binance":c["lattice"]}
    gate=int(np.datetime64("2020-01-01","s").astype(int))
    ok=good&live
    train=(t<gate-20*tr.DAY)&ok;ev=(t>=gate)&ok
    assert train.sum()>700 and ev.sum()>700
    pp={"base":q.copy()};counts={};repair={}
    for s,x in mat.items():
        trn=train&(x[:,0]>0);counts[s]=int(trn.sum())
        assert trn.sum()>=40
        trainidx=np.flatnonzero(trn)
        for d,z in mat.items():
            k="cross" if s=="stamp" and d=="binance" else f"{s}_{d}"
            v=ev&(z[:,0]>0);ii=np.flatnonzero(v)
            vals=np.r_[x[trainidx],z[ii]]
            idx=np.arange(len(vals))<len(trainidx)
            w=fit(vals,np.r_[y[trainidx],np.zeros(len(ii),bool)],idx,np.arange(len(trainidx),len(vals)))
            pp[k]=q.copy();pp[k][v]=np.clip(q[v]+.5*w,0,1)
            y0=(q>p)==y;y1=(pp[k]>p)==y
            repair[k]=[int((y1&~y0).sum()),int((~y1&y0).sum())]
    mm,nn=(x[ev] for x in mat.values());both=(mm[:,0]>0)&(nn[:,0]>0)
    out={"n_train":int(train.sum()),"n_eval":int(ev.sum()),"train_emissions":counts,"binance_pins":pins,"invalid":bad,
         "stamp_emissions":int((mm[:,0]>0).sum()),"binance_emissions":int((nn[:,0]>0).sum()),
         "both_emission":int(both.sum()),"identical_boundary_when_both":int((both&(mm[:,0]==nn[:,0])).sum()),
         "identical_token_when_both":int((both&(mm==nn).all(1)).sum()),"repair_harm":repair,
         "reference_sha256":base,"h1_sha256":tr.SOURCE,
         "scores":summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()})}
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":run()
