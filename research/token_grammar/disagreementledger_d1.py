"""D1-594: matured-disagreement routing on a fixed pair of forecasts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="4ae35946282a96b3a07fcaeac9a8abce3d18466a"
ARCHIVE="242ee9e4eee22b36d8c8d0ead0dd562c02c4ff7553f93511f8bdaeae9fe5de07"
def choose(t,g,ok,dis,won,mode):
    sel=np.zeros(len(t),bool);eligible=np.zeros(len(t),bool)
    for i in np.flatnonzero(dis&ok):
        o=t[i]-tr.DAY
        h=ok&dis&(t<o-20*tr.DAY)&(t>=o-365*tr.DAY)
        if mode=="match":h&=g==g[i]
        if mode=="opp":h&=g!=g[i]
        n=int(h.sum())
        if n>=8:
            eligible[i]=True
            sel[i]=int(won[h].sum())*5>=3*n
    return sel,eligible
def check():
    t=np.arange(80)*tr.DAY
    ok=np.ones(len(t),bool);g=np.zeros(len(t),bool);dis=ok.copy();won=ok.copy()
    dis[8:]=False;dis[29:31]=True
    g[30]=True
    z,e=choose(t,g,ok,dis,won,"match")
    assert not e[28] and e[29] and z[29] and not z[30]
    assert choose(t,g,ok,dis,won,"opp")[0][30]
    won[35:]=False;np.testing.assert_equal(choose(t,g,ok,dis,won,"match")[0][:36],z[:36])
def run(out):
    check();f=Path("daily593/a/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()==ARCHIVE
    with np.load(f,allow_pickle=False) as ff:t,y,p,q,a=(ff[k] for k in ("t","y","prior","base","smallquick"))
    assert len(t)==1826 and t.max()<tr.END and np.all(np.diff(t)==tr.DAY)
    y=y.astype(bool);folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);x,valid=source(ht,hx,t-tr.DAY-2*tr.H1)
    v=np.round(np.median(x[:,:,1]-x[:,:,2],axis=1),12)
    med=np.r_[np.zeros(30),np.median(np.lib.stride_tricks.sliding_window_view(v,30)[:-1],axis=1)]
    ok=valid&(np.arange(len(t))>=30);g=v>med
    d=(a>p)!=(q>p);w=(a>p)==y
    pred=dict(base=q,fixed=a,mean=.5*(q+a))
    diag={}
    for name,mode in [("cross","match"),("global","all"),("opp","opp")]:
        s,e=choose(t,g,ok,d,w,mode)
        pred[name]=np.where(s,a,q)
        diag[name]=dict(support=int(e.sum()),takes=int(s.sum()),repairs=int((s&w).sum()),degrades=int((s&~w).sum()))
    oracle=np.where(d&w,a,q)
    def score(q):
        h=q>p
        return float(.5*((h&y).sum()/y.sum()+((~h)&(~y)).sum()/(~y).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,archive_sha256=ARCHIVE,coverage=int(valid.sum()),
      disagreements=int(d.sum()),repairs_fixed=int((d&w).sum()),degrades_fixed=int((d&~w).sum()),
      support_and_repairs=diag,retrospective_oracle=score(oracle),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
