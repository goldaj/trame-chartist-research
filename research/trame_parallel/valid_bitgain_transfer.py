"""Cross-fitted source robustness on the same D1 labels."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.bitgain_d1_857 import forms,fit,tr,summary,read,check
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
    a,good=forms(ht,hx,end);c,live=forms(bt,bx,end)
    mat={"stamp":a["full"],"binance":c["full"]}
    gate=int(np.datetime64("2020-01-01","s").astype(int))
    ok=good&live
    train=(t<gate-20*tr.DAY)&ok;ev=(t>=gate)&ok
    assert train.sum()>700 and ev.sum()>700
    pp={"base":q.copy()};counts={}
    for s,x in mat.items():
        trn=train&(x[:,0]>0);counts[s]=int(trn.sum())
        assert trn.sum()>=40
        for d,z in mat.items():
            k="cross" if s=="stamp" and d=="binance" else f"{s}_{d}"
            v=ev&(z[:,0]>0);ii=np.flatnonzero(v)
            vals=np.r_[x,z[ii]]
            idx=np.r_[trn,np.zeros(len(ii),bool)]
            w=fit(vals,np.r_[y,np.zeros(len(ii),bool)],idx,np.arange(len(y),len(vals)))
            pp[k]=q.copy();pp[k][v]=np.clip(q[v]+.5*w,0,1)
    mm,nn=(x[ev] for x in mat.values());both=(mm[:,0]>0)&(nn[:,0]>0)
    out={"n_train":int(train.sum()),"n_eval":int(ev.sum()),"train_emissions":counts,"binance_pins":pins,"invalid":bad,
         "stamp_emissions":int((mm[:,0]>0).sum()),"binance_emissions":int((nn[:,0]>0).sum()),
         "both_emission":int(both.sum()),"identical_boundary_when_both":int((both&(mm[:,1]==nn[:,1])).sum()),
         "reference_sha256":base,"h1_sha256":tr.SOURCE,
         "scores":summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()})}
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":run()
