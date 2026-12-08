"""D1-585: shallow residual CART on a fixed four-symbol token."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1d24628cb53426592ada21490ec4f5c3919e2018"
def word(x):return np.sign(np.round(x[:,:,3]-x[:,:,0],12).reshape(-1,4,4).sum(2)).astype(int)
def predict(s,y,v,order=None):
    roots=[];leaves=[]
    out=np.zeros(len(v))
    def node(a,b,d):
        n=len(a)
        tot=y[a].sum()
        best=None;gain=1e-12
        if d<2:
            axes=range(4) if order is None else [order[d]]
            for j in axes:
                for cut in (-.5,.5):
                    m=s[a,j]<cut;n0=int(m.sum());n1=n-n0
                    if min(n0,n1)<12:continue
                    t0=y[a[m]].sum()
                    g=t0*t0/n0+(tot-t0)**2/n1-tot*tot/n
                    if g>gain:
                        best=(j,cut,m);gain=g
        if best is None:
            out[b]=.5*tot/(1+n);leaves.append(n);return
        j,cut,m=best
        if d==0:roots.append(j)
        mask=v[b,j]<cut
        node(a[m],b[mask],d+1);node(a[~m],b[~mask],d+1)
    node(np.arange(len(s)),np.arange(len(v)),0)
    return out,roots[0] if roots else 4,len(leaves)
def check():
    s=np.repeat(np.array([[-1,-1,1,1],[-1,1,1,1],[1,-1,1,1],[1,1,1,1]]),12,axis=0)
    y=np.repeat(np.array([-.8,-.4,.4,.8]),12)
    z,r,n=predict(s,y,s)
    assert (r,n)==(0,4)
    np.testing.assert_allclose(z,y*6/13)
    assert predict(s,y,s,(3,2))[1:]==(4,1)
    assert predict(s[:23],y[:23],s)[1:]==(4,1)
    st=s.copy();st[:,2]=s[:,0];assert predict(st,y,st)[1]==0
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);s=word(x)
    names=dict(cross=None,recent=(3,2),early=(0,1))
    pred={k:q.copy() for k in ("base","ridge",*names)};adj=np.zeros(len(t),bool)
    mo=tr.month(t);roots={k:[0]*5 for k in names};leaves={k:[0]*4 for k in names}
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,order in names.items():
            correction,j,n=predict(s[train],(y-q)[train],s[ev],order)
            pred[kn][ev]=np.clip(q[ev]+correction,0,1);roots[kn][j]+=1;leaves[kn][n-1]+=1
        pred["ridge"][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def change(a,b):
        aa=(pred[a]>p)==y;bb=(pred[b]>p)==y
        return dict(repairs=int((aa&~bb).sum()),degrades=int((bb&~aa).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      roots=roots,leaves=leaves,changes={k:change("cross",k) for k in pred if k!="cross"},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
